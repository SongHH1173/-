-- =============================================================
-- 라면도감 · Ramen Dex — Supabase 스키마 (PostgreSQL + RLS)
-- -------------------------------------------------------------
-- Supabase 대시보드 → SQL Editor 에 이 파일 전체를 붙여넣고 Run.
-- 이어서 같은 방식으로 supabase/seed.sql 을 실행하면 기본 90종이 들어간다.
--
-- 설계 요약
--   * 공개 읽기: 라면 목록, 리뷰, TOP5 가중치, 단종 청원 공감 수
--   * 로그인 사용자: 자기 리뷰 / TOP5 / 공감 / 한마디 / 올림픽 기록만 쓰기
--   * 제보: 누구나 INSERT(status='pending'), 승인·반려는 관리자 RPC만
--   * 라면 수정: 관리자 RPC(approve_submission, update_ramen_item)만
--   * 개발자에게 한마디: 누구나 INSERT, 관리자(is_admin)만 SELECT
--   * 관리자: admin_users(이메일 또는 UID)에 등록된 계정
-- =============================================================

begin;

create extension if not exists pgcrypto;

-- -------------------------------------------------------------
-- 0. 관리자 명단
-- -------------------------------------------------------------
create table if not exists public.admin_users (
  id         uuid primary key default gen_random_uuid(),
  email      text unique,
  user_id    uuid unique references auth.users(id) on delete cascade,
  note       text,
  created_at timestamptz not null default now(),
  constraint admin_users_ident_chk check (email is not null or user_id is not null)
);

alter table public.admin_users enable row level security;

drop policy if exists admin_users_read_self on public.admin_users;
create policy admin_users_read_self on public.admin_users
  for select to authenticated
  using (user_id = auth.uid() or lower(coalesce(email,'')) = lower(coalesce(auth.jwt() ->> 'email','')));

-- 관리자 여부: SECURITY DEFINER 라 RLS를 우회해 명단을 확인한다.
create or replace function public.is_admin()
returns boolean
language sql
stable
security definer
set search_path = public, auth, pg_temp
as $$
  select exists (
    select 1 from public.admin_users a
    where a.user_id = auth.uid()
       or (a.email is not null and lower(a.email) = lower(coalesce(auth.jwt() ->> 'email', '')))
  );
$$;

-- 처음 로그인한 계정의 이메일이 명단에 있으면 UID를 자동으로 연결
create or replace function public.link_admin_user()
returns trigger
language plpgsql
security definer
set search_path = public, auth, pg_temp
as $$
begin
  update public.admin_users
     set user_id = new.id
   where user_id is null
     and email is not null
     and lower(email) = lower(coalesce(new.email, ''));
  return new;
end;
$$;

-- auth.users 트리거 권한이 없는 프로젝트에서도 스키마 전체가 실패하지 않도록 감싼다.
-- (연결이 안 되어도 is_admin() 은 이메일로 계속 판별한다)
do $$
begin
  begin
    drop trigger if exists on_auth_user_created_link_admin on auth.users;
    create trigger on_auth_user_created_link_admin
      after insert on auth.users
      for each row execute function public.link_admin_user();
  exception when insufficient_privilege then
    raise notice 'skip auth.users trigger: insufficient privilege (is_admin works by email)';
  end;
end $$;

-- -------------------------------------------------------------
-- 1. 라면 목록 (기본 90종 + 관리자 승인 제보)
-- -------------------------------------------------------------
create table if not exists public.ramen_items (
  id           text primary key,
  name_ko      text not null,
  name_en      text not null default '',
  brand_ko     text not null default '',
  brand_en     text not null default '',
  cat          text not null default 'soup' check (cat in ('soup','stir','mix','jjajang')),
  formats      text[] not null default '{bag}'
                 check (coalesce(array_length(formats, 1), 0) >= 1
                        and array_length(formats, 1) <= 2
                        and formats <@ '{bag,cup}'::text[]),
  poster_url   text not null default '',
  poster_from  text not null default '',
  poster_fit   text check (poster_fit is null or poster_fit in ('cover','contain')),
  tone         text not null default '#222226',
  taste        jsonb not null default '{}'::jsonb,
  price        jsonb not null default '{}'::jsonb,
  desc_ko      text not null default '',
  desc_en      text not null default '',
  points       jsonb not null default '{"ko":[],"en":[]}'::jsonb,
  reviews_seed jsonb not null default '[]'::jsonb,
  released_at  text check (released_at is null or released_at ~ '^\d{4}-\d{2}(-\d{2})?$'),
  source       text not null default 'seed' check (source in ('seed','submission')),
  sort_no      int  not null default 900,
  created_at   timestamptz not null default now()
);

create index if not exists ramen_items_sort_idx on public.ramen_items (sort_no, created_at);

alter table public.ramen_items enable row level security;

drop policy if exists ramen_items_read on public.ramen_items;
create policy ramen_items_read on public.ramen_items
  for select to anon, authenticated using (true);
-- 쓰기 정책은 없다: 관리자 RPC(approve_submission)만 SECURITY DEFINER 로 넣는다.

grant select on public.ramen_items to anon, authenticated;

-- -------------------------------------------------------------
-- 2. 리뷰 (로그인 사용자별)
-- -------------------------------------------------------------
create table if not exists public.ramen_reviews (
  id          text primary key,
  item_id     text not null references public.ramen_items(id) on delete cascade,
  user_id     uuid not null references auth.users(id) on delete cascade,
  author_name text not null default '',
  stars       smallint not null check (stars between 1 and 5),
  heat        smallint not null default 1 check (heat between 0 and 5),
  body        text not null default '' check (char_length(body) <= 200),
  taste       jsonb,
  -- 평가를 남긴 이용자의 국가 (나라별 인기 순위 집계용)
  country     text not null default 'KR' check (country ~ '^[A-Z]{2}$'),
  created_at  timestamptz not null default now()
);

create index if not exists ramen_reviews_item_idx on public.ramen_reviews (item_id, created_at desc);
create index if not exists ramen_reviews_user_idx on public.ramen_reviews (user_id);

alter table public.ramen_reviews enable row level security;

drop policy if exists ramen_reviews_read on public.ramen_reviews;
create policy ramen_reviews_read on public.ramen_reviews
  for select to anon, authenticated using (true);

drop policy if exists ramen_reviews_insert_own on public.ramen_reviews;
create policy ramen_reviews_insert_own on public.ramen_reviews
  for insert to authenticated with check (auth.uid() = user_id);

drop policy if exists ramen_reviews_update_own on public.ramen_reviews;
create policy ramen_reviews_update_own on public.ramen_reviews
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists ramen_reviews_delete_own on public.ramen_reviews;
create policy ramen_reviews_delete_own on public.ramen_reviews
  for delete to authenticated using (auth.uid() = user_id);

grant select on public.ramen_reviews to anon, authenticated;
grant insert, update, delete on public.ramen_reviews to authenticated;

-- -------------------------------------------------------------
-- 3. 내 TOP5 (순위 1~5, 가중치 5·4·3·2·1)
-- -------------------------------------------------------------
create table if not exists public.user_top5 (
  user_id    uuid not null references auth.users(id) on delete cascade,
  item_id    text not null references public.ramen_items(id) on delete cascade,
  rank       smallint not null check (rank between 1 and 5),
  weight     smallint not null default 0 check (weight between 0 and 5),
  -- TOP5 를 만든 이용자의 국가
  country    text not null default 'KR' check (country ~ '^[A-Z]{2}$'),
  updated_at timestamptz not null default now(),
  primary key (user_id, rank),
  unique (user_id, item_id)
);

alter table public.user_top5 enable row level security;

drop policy if exists user_top5_read on public.user_top5;
create policy user_top5_read on public.user_top5
  for select to anon, authenticated using (true);

drop policy if exists user_top5_insert_own on public.user_top5;
create policy user_top5_insert_own on public.user_top5
  for insert to authenticated with check (auth.uid() = user_id);

drop policy if exists user_top5_update_own on public.user_top5;
create policy user_top5_update_own on public.user_top5
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists user_top5_delete_own on public.user_top5;
create policy user_top5_delete_own on public.user_top5
  for delete to authenticated using (auth.uid() = user_id);

grant select on public.user_top5 to anon, authenticated;
grant insert, update, delete on public.user_top5 to authenticated;

-- -------------------------------------------------------------
-- 4. 라면 제보 대기열
-- -------------------------------------------------------------
create table if not exists public.ramen_submissions (
  id            uuid primary key default gen_random_uuid(),
  name          text not null check (char_length(btrim(name)) between 1 and 24),
  brand         text not null default '' check (char_length(brand) <= 12),
  formats       text[] not null default '{bag}'
                  check (coalesce(array_length(formats, 1), 0) >= 1
                         and array_length(formats, 1) <= 2
                         and formats <@ '{bag,cup}'::text[]),
  cat           text not null default 'soup' check (cat in ('soup','stir','mix','jjajang')),
  released_at   text check (released_at is null or released_at ~ '^\d{4}-\d{2}(-\d{2})?$'),
  "desc"        text not null default '' check (char_length("desc") <= 200),
  poster_url    text not null default '',
  -- v11 간편 제보: 한 줄 메모와 첨부 사진(리사이즈된 data URL)
  memo          text not null default '' check (char_length(memo) <= 140),
  photo_data    text not null default '',
  user_id       uuid references auth.users(id) on delete set null,
  reporter_name text not null default '',
  status        text not null default 'pending' check (status in ('pending','approved','rejected')),
  item_id       text references public.ramen_items(id) on delete set null,
  reviewed_by   uuid references auth.users(id) on delete set null,
  reviewed_at   timestamptz,
  created_at    timestamptz not null default now()
);

-- 이미 만들어진 테이블에도 v11 열을 더한다 (재실행해도 안전)
alter table public.ramen_submissions add column if not exists memo       text not null default '';
alter table public.ramen_submissions add column if not exists photo_data text not null default '';
do $$
begin
  begin
    alter table public.ramen_submissions add constraint ramen_submissions_memo_len check (char_length(memo) <= 140);
  exception when duplicate_object then null; when others then null;
  end;
end $$;

create index if not exists ramen_submissions_status_idx on public.ramen_submissions (status, created_at desc);

alter table public.ramen_submissions enable row level security;

-- 제보는 누구나(익명 포함) pending 으로만 넣을 수 있다.
drop policy if exists ramen_submissions_insert_any on public.ramen_submissions;
create policy ramen_submissions_insert_any on public.ramen_submissions
  for insert to anon, authenticated
  with check (status = 'pending' and (user_id is null or auth.uid() = user_id));

-- 본인 제보 또는 관리자만 조회. (승인·반려는 아래 RPC 전용)
drop policy if exists ramen_submissions_read on public.ramen_submissions;
create policy ramen_submissions_read on public.ramen_submissions
  for select to authenticated
  using (auth.uid() = user_id or public.is_admin());

grant insert on public.ramen_submissions to anon, authenticated;
grant select on public.ramen_submissions to authenticated;

-- 승인: 대기열 행을 ramen_items 로 옮기고 approved 로 표시 (관리자만)
create or replace function public.default_taste(p_cat text)
returns jsonb
language sql
immutable
as $$
  select case coalesce(p_cat, 'soup')
    when 'stir'    then '{"heat":4,"salt":3,"savor":3,"nutty":2,"sweet":3,"body":4,"noodle":4,"arom":3}'::jsonb
    when 'mix'     then '{"heat":3,"salt":4,"savor":3,"nutty":2,"sweet":3,"body":3,"noodle":4,"arom":3}'::jsonb
    when 'jjajang' then '{"heat":1,"salt":4,"savor":4,"nutty":3,"sweet":3,"body":4,"noodle":4,"arom":2}'::jsonb
    else                '{"heat":3,"salt":4,"savor":4,"nutty":2,"sweet":1,"body":3,"noodle":3,"arom":3}'::jsonb
  end;
$$;

-- 승인: 대기열 행을 ramen_items 로 옮기고 approved 로 표시 (관리자만).
--   p_patch 로 관리자가 고친 값(이름·제조사·카테고리·가격·설명·포스터·맛 지표)을 넘기면
--   그 값으로 등록한다. 넘기지 않으면 예전처럼 제보 내용 그대로.
--   인자를 늘리므로 예전 1인자 함수는 지운다 (이름이 겹치면 호출이 모호해진다).
drop function if exists public.approve_submission(uuid);

create or replace function public.approve_submission(p_id uuid, p_patch jsonb default '{}'::jsonb)
returns text
language plpgsql
security definer
set search_path = public, auth, pg_temp
as $$
declare
  s public.ramen_submissions%rowtype;
  new_id text;
  brand_ko text;
  brand_en text;
  patch jsonb := coalesce(p_patch, '{}'::jsonb);
  v_poster text;
  v_formats text[];
  v_cat text;
begin
  if not public.is_admin() then
    raise exception 'admin only' using errcode = '42501';
  end if;

  select * into s from public.ramen_submissions
   where id = p_id and status = 'pending'
   for update;
  if not found then
    raise exception 'submission not pending' using errcode = 'P0002';
  end if;

  new_id := 'user-' || substr(replace(s.id::text, '-', ''), 1, 10);

  -- 관리자가 남긴 값이 있으면 그것을, 없으면 제보 내용을 쓴다.
  brand_ko := coalesce(nullif(btrim(coalesce(patch->>'brand_ko', '')), ''), nullif(btrim(s.brand), ''), '기타');
  brand_en := coalesce(nullif(btrim(coalesce(patch->>'brand_en', '')), ''), nullif(btrim(s.brand), ''), 'Other');
  v_poster := coalesce(nullif(coalesce(patch->>'poster_url', ''), ''), nullif(s.poster_url, ''), nullif(s.photo_data, ''), '');
  v_cat    := case when coalesce(patch->>'cat', '') in ('soup','stir','mix','jjajang') then patch->>'cat' else s.cat end;

  if patch ? 'formats' then
    select coalesce(array_agg(distinct t.f), array['bag']::text[]) into v_formats
      from jsonb_array_elements_text(patch->'formats') as t(f)
     where t.f in ('bag', 'cup');
  else
    v_formats := s.formats;
  end if;

  insert into public.ramen_items (
    id, name_ko, name_en, brand_ko, brand_en, cat, formats, poster_url, poster_from,
    poster_fit, tone, taste, price, desc_ko, desc_en, points, reviews_seed,
    released_at, source, sort_no
  ) values (
    new_id,
    coalesce(nullif(btrim(coalesce(patch->>'name_ko', '')), ''), s.name),
    coalesce(nullif(btrim(coalesce(patch->>'name_en', '')), ''), nullif(btrim(coalesce(patch->>'name_ko', '')), ''), s.name),
    brand_ko, brand_en, v_cat, v_formats, v_poster,
    case when v_poster <> '' then '이용자 제보 이미지' else '' end,
    null, '#4A4E57',
    case when jsonb_typeof(patch->'taste') = 'object' then patch->'taste' else public.default_taste(v_cat) end,
    case when jsonb_typeof(patch->'price') = 'object' then patch->'price' else '{}'::jsonb end,
    coalesce(nullif(btrim(coalesce(patch->>'desc_ko', '')), ''),
             case when s."desc" <> '' then s."desc" else '이용자가 제보하고 관리자가 승인한 라면입니다.' end),
    coalesce(nullif(btrim(coalesce(patch->>'desc_en', '')), ''),
             case when s."desc" <> '' then s."desc" else 'A ramyun reported by a user and approved by the admin.' end),
    jsonb_build_object(
      'ko', jsonb_build_array('이용자 제보 · 관리자 승인으로 등록', '맛 지표와 가격은 기본값이니 리뷰로 채워 주세요'),
      'en', jsonb_build_array('Added by user report · approved by admin', 'Taste and price start at defaults — fill them with reviews')
    ),
    '[]'::jsonb,
    coalesce(nullif(patch->>'released_at', ''), s.released_at),
    'submission', 900
  )
  on conflict (id) do nothing;

  update public.ramen_submissions
     set status = 'approved', item_id = new_id,
         reviewed_by = auth.uid(), reviewed_at = now()
   where id = p_id;

  return new_id;
end;
$$;

create or replace function public.reject_submission(p_id uuid)
returns void
language plpgsql
security definer
set search_path = public, auth, pg_temp
as $$
begin
  if not public.is_admin() then
    raise exception 'admin only' using errcode = '42501';
  end if;
  update public.ramen_submissions
     set status = 'rejected', reviewed_by = auth.uid(), reviewed_at = now()
   where id = p_id and status = 'pending';
  if not found then
    raise exception 'submission not pending' using errcode = 'P0002';
  end if;
end;
$$;

-- 이미 도감에 올라간 라면 수정 (관리자만) — 사진 추가·교체, 이름·가격·맛 지표 수정
create or replace function public.update_ramen_item(p_id text, p_patch jsonb)
returns boolean
language plpgsql
security definer
set search_path = public, auth, pg_temp
as $$
declare
  patch jsonb := coalesce(p_patch, '{}'::jsonb);
  v_formats text[];
begin
  if not public.is_admin() then
    raise exception 'admin only' using errcode = '42501';
  end if;
  if not exists (select 1 from public.ramen_items where id = p_id) then
    raise exception 'item not found' using errcode = 'P0002';
  end if;

  if patch ? 'formats' then
    select coalesce(array_agg(distinct t.f), array['bag']::text[]) into v_formats
      from jsonb_array_elements_text(patch->'formats') as t(f)
     where t.f in ('bag', 'cup');
  end if;

  update public.ramen_items set
    name_ko     = coalesce(nullif(btrim(coalesce(patch->>'name_ko', '')), ''), name_ko),
    name_en     = case when patch ? 'name_en'
                       then coalesce(nullif(btrim(coalesce(patch->>'name_en', '')), ''),
                                     nullif(btrim(coalesce(patch->>'name_ko', '')), ''), name_en)
                       else name_en end,
    brand_ko    = coalesce(nullif(btrim(coalesce(patch->>'brand_ko', '')), ''), brand_ko),
    brand_en    = case when patch ? 'brand_en'
                       then coalesce(nullif(btrim(coalesce(patch->>'brand_en', '')), ''),
                                     nullif(btrim(coalesce(patch->>'brand_ko', '')), ''), brand_en)
                       else brand_en end,
    cat         = case when coalesce(patch->>'cat', '') in ('soup','stir','mix','jjajang')
                       then patch->>'cat' else cat end,
    formats     = coalesce(v_formats, formats),
    poster_url  = case when patch ? 'poster_url' then coalesce(patch->>'poster_url', '') else poster_url end,
    poster_from = case when patch ? 'poster_url' and coalesce(patch->>'poster_url', '') <> ''
                       then '관리자 등록 이미지' else poster_from end,
    price       = case when jsonb_typeof(patch->'price') = 'object' and patch->'price' <> '{}'::jsonb
                       then patch->'price' else price end,
    taste       = case when jsonb_typeof(patch->'taste') = 'object' then patch->'taste' else taste end,
    desc_ko     = coalesce(nullif(btrim(coalesce(patch->>'desc_ko', '')), ''), desc_ko),
    desc_en     = case when patch ? 'desc_en'
                       then coalesce(nullif(btrim(coalesce(patch->>'desc_en', '')), ''),
                                     nullif(btrim(coalesce(patch->>'desc_ko', '')), ''), desc_en)
                       else desc_en end,
    released_at = case when coalesce(patch->>'released_at', '') ~ '^\d{4}-\d{2}(-\d{2})?$'
                       then patch->>'released_at' else released_at end
  where id = p_id;

  return true;
end;
$$;

grant execute on function public.is_admin() to anon, authenticated;
grant execute on function public.approve_submission(uuid, jsonb) to authenticated;
grant execute on function public.reject_submission(uuid) to authenticated;
grant execute on function public.update_ramen_item(text, jsonb) to authenticated;

-- -------------------------------------------------------------
-- 4-b. 개발자에게 한마디 (앱 피드백)
--   누구나(익명 포함) INSERT, 읽기는 관리자(is_admin)만.
-- -------------------------------------------------------------
create table if not exists public.app_feedback (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid references auth.users(id) on delete set null,
  author_name text not null default '' check (char_length(author_name) <= 60),
  contact     text not null default '' check (char_length(contact) <= 80),
  body        text not null check (char_length(btrim(body)) between 1 and 1000),
  lang        text not null default 'ko' check (char_length(lang) <= 5),
  country     text not null default 'KR' check (country ~ '^[A-Z]{2}$'),
  status      text not null default 'new' check (status in ('new','read','archived')),
  created_at  timestamptz not null default now()
);

create index if not exists app_feedback_created_idx on public.app_feedback (created_at desc);

alter table public.app_feedback enable row level security;

-- 보내는 사람: 누구나. 로그인했다면 자기 UID로만.
drop policy if exists app_feedback_insert_any on public.app_feedback;
create policy app_feedback_insert_any on public.app_feedback
  for insert to anon, authenticated
  with check (user_id is null or auth.uid() = user_id);

-- 읽기·상태 변경: 관리자만
drop policy if exists app_feedback_read_admin on public.app_feedback;
create policy app_feedback_read_admin on public.app_feedback
  for select to authenticated using (public.is_admin());

drop policy if exists app_feedback_update_admin on public.app_feedback;
create policy app_feedback_update_admin on public.app_feedback
  for update to authenticated using (public.is_admin()) with check (public.is_admin());

grant insert on public.app_feedback to anon, authenticated;
grant select, update on public.app_feedback to authenticated;

-- -------------------------------------------------------------
-- 5. 단종 라면 청원 — 공감 · 추억 한마디
-- -------------------------------------------------------------
create table if not exists public.discontinued_votes (
  disc_id    text not null check (disc_id in (
               'ibaeknyang','giseumyeon','uyu','donramyeon',
               'maeunkong','ppalgaenmyeon','walsunma')),
  user_id    uuid not null references auth.users(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (disc_id, user_id)
);

alter table public.discontinued_votes enable row level security;

drop policy if exists discontinued_votes_read on public.discontinued_votes;
create policy discontinued_votes_read on public.discontinued_votes
  for select to anon, authenticated using (true);

drop policy if exists discontinued_votes_insert_own on public.discontinued_votes;
create policy discontinued_votes_insert_own on public.discontinued_votes
  for insert to authenticated with check (auth.uid() = user_id);

drop policy if exists discontinued_votes_delete_own on public.discontinued_votes;
create policy discontinued_votes_delete_own on public.discontinued_votes
  for delete to authenticated using (auth.uid() = user_id);

grant select on public.discontinued_votes to anon, authenticated;
grant insert, delete on public.discontinued_votes to authenticated;

create table if not exists public.discontinued_memos (
  id          uuid primary key default gen_random_uuid(),
  disc_id     text not null check (disc_id in (
                'ibaeknyang','giseumyeon','uyu','donramyeon',
                'maeunkong','ppalgaenmyeon','walsunma')),
  user_id     uuid not null references auth.users(id) on delete cascade,
  author_name text not null default '',
  body        text not null check (char_length(btrim(body)) between 1 and 60),
  created_at  timestamptz not null default now()
);

create index if not exists discontinued_memos_disc_idx on public.discontinued_memos (disc_id, created_at);

alter table public.discontinued_memos enable row level security;

drop policy if exists discontinued_memos_read on public.discontinued_memos;
create policy discontinued_memos_read on public.discontinued_memos
  for select to anon, authenticated using (true);

drop policy if exists discontinued_memos_insert_own on public.discontinued_memos;
create policy discontinued_memos_insert_own on public.discontinued_memos
  for insert to authenticated with check (auth.uid() = user_id);

drop policy if exists discontinued_memos_delete_own on public.discontinued_memos;
create policy discontinued_memos_delete_own on public.discontinued_memos
  for delete to authenticated using (auth.uid() = user_id);

grant select on public.discontinued_memos to anon, authenticated;
grant insert, delete on public.discontinued_memos to authenticated;

-- -------------------------------------------------------------
-- 6. 라면 올림픽 우승 기록 (본인 것만 조회)
-- -------------------------------------------------------------
create table if not exists public.olympics_history (
  id              uuid primary key default gen_random_uuid(),
  user_id         uuid not null references auth.users(id) on delete cascade,
  winner_id       text not null references public.ramen_items(id) on delete cascade,
  winner_name_ko  text not null default '',
  winner_name_en  text not null default '',
  runner_id       text references public.ramen_items(id) on delete set null,
  cat             text not null default 'all' check (cat in ('all','soup','stir','bag','cup','named')),
  size            int  not null check (size in (2,4,8,16,32)),
  created_at      timestamptz not null default now()
);

-- v38: 봉지(bag)·컵(cup)·네임드(named) 종목 추가 — 이미 만들어진 표에도 적용되게 제약을 다시 건다
alter table public.olympics_history drop constraint if exists olympics_history_cat_check;
alter table public.olympics_history add constraint olympics_history_cat_check
  check (cat in ('all','soup','stir','bag','cup','named'));

create index if not exists olympics_history_user_idx on public.olympics_history (user_id, created_at desc);

alter table public.olympics_history enable row level security;

drop policy if exists olympics_history_read_own on public.olympics_history;
create policy olympics_history_read_own on public.olympics_history
  for select to authenticated using (auth.uid() = user_id);

drop policy if exists olympics_history_insert_own on public.olympics_history;
create policy olympics_history_insert_own on public.olympics_history
  for insert to authenticated with check (auth.uid() = user_id);

drop policy if exists olympics_history_delete_own on public.olympics_history;
create policy olympics_history_delete_own on public.olympics_history
  for delete to authenticated using (auth.uid() = user_id);

grant select, insert, delete on public.olympics_history to authenticated;

-- -------------------------------------------------------------
-- 7. 집계 뷰 (공개 읽기용)
--    security_invoker: 뷰를 읽는 사람의 RLS를 그대로 따른다 (PG 15+)
-- -------------------------------------------------------------
create or replace view public.ramen_item_stats as
select i.id as item_id,
       count(r.id)::int as review_count,
       coalesce(round(avg(r.stars)::numeric, 2), 0)::float8 as avg_stars
  from public.ramen_items i
  left join public.ramen_reviews r on r.item_id = i.id
 group by i.id;

create or replace view public.user_top5_weights as
select item_id,
       sum(weight)::int as total_weight,
       count(*)::int as voters
  from public.user_top5
 group by item_id;

create or replace view public.discontinued_vote_counts as
select disc_id, count(*)::int as votes
  from public.discontinued_votes
 group by disc_id;

do $$
declare v text;
begin
  foreach v in array array['ramen_item_stats','user_top5_weights','discontinued_vote_counts'] loop
    begin
      execute format('alter view public.%I set (security_invoker = true)', v);
    exception when others then null;  -- PG 15 미만이면 무시
    end;
  end loop;
end $$;

grant select on public.ramen_item_stats to anon, authenticated;
grant select on public.user_top5_weights to anon, authenticated;
grant select on public.discontinued_vote_counts to anon, authenticated;

-- -------------------------------------------------------------
-- 6-b. 나라별 인기 순위 (기존 배포 DB용 마이그레이션)
--   이미 만들어진 테이블에도 country 열을 더한다. 기본값은 'KR'.
-- -------------------------------------------------------------
alter table public.ramen_reviews add column if not exists country text not null default 'KR';
alter table public.user_top5    add column if not exists country text not null default 'KR';

do $$
begin
  begin
    alter table public.ramen_reviews add constraint ramen_reviews_country_ok check (country ~ '^[A-Z]{2}$');
  exception when duplicate_object then null; when others then null;
  end;
  begin
    alter table public.user_top5 add constraint user_top5_country_ok check (country ~ '^[A-Z]{2}$');
  exception when duplicate_object then null; when others then null;
  end;
end $$;

create index if not exists ramen_reviews_country_idx on public.ramen_reviews (country, item_id);
create index if not exists user_top5_country_idx on public.user_top5 (country, item_id);

-- 국가별 집계 뷰 (공개 읽기용)
--   * user_top5_country_weights : 나라별 TOP5 가중치 합계
--   * ramen_review_country_stats: 나라별 리뷰 수·평균 별점
--   * ramen_country_rank_input  : 앱 점수식(리뷰 가중치 + TOP5)을 그대로 계산한 재료
create or replace view public.user_top5_country_weights as
select item_id,
       country,
       sum(weight)::int as total_weight,
       count(*)::int    as voters
  from public.user_top5
 group by item_id, country;

create or replace view public.ramen_review_country_stats as
select r.item_id,
       r.country,
       count(*)::int                                     as review_count,
       coalesce(round(avg(r.stars)::numeric, 2), 0)::float8 as avg_stars
  from public.ramen_reviews r
 group by r.item_id, r.country;

create or replace view public.ramen_country_rank_input as
select coalesce(t.item_id, s.item_id) as item_id,
       coalesce(t.country, s.country) as country,
       coalesce(t.total_weight, 0)    as top5_weight,
       coalesce(s.review_count, 0)    as review_count,
       coalesce(s.avg_stars, 0)       as avg_stars,
       -- 앱과 같은 가중치: TOP5 포인트 + 리뷰(0.8 + (별점-3)*0.5) 합
       (coalesce(t.total_weight, 0)
        + coalesce(s.review_count, 0) * 0.8
        + (coalesce(s.avg_stars, 0) - 3) * 0.5 * coalesce(s.review_count, 0))::float8 as country_score
  from public.user_top5_country_weights t
  full join public.ramen_review_country_stats s
    on s.item_id = t.item_id and s.country = t.country;

do $$
declare v text;
begin
  foreach v in array array['user_top5_country_weights','ramen_review_country_stats','ramen_country_rank_input'] loop
    begin
      execute format('alter view public.%I set (security_invoker = true)', v);
    exception when others then null;  -- PG 15 미만이면 무시
    end;
  end loop;
end $$;

grant select on public.user_top5_country_weights to anon, authenticated;
grant select on public.ramen_review_country_stats to anon, authenticated;
grant select on public.ramen_country_rank_input to anon, authenticated;

commit;

-- =============================================================
-- 관리자 등록 (본인 이메일로 한 줄 실행)
--   insert into public.admin_users (email) values ('you@example.com')
--   on conflict (email) do nothing;
-- 이미 로그인한 적이 있으면 UID가 자동 연결되고,
-- 이후 로그인부터 검수 대기열이 열린다.
-- =============================================================
