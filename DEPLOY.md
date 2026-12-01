# 라면도감 배포 가이드 (Vercel + Supabase)

`ramen-web/`은 빌드가 필요 없는 정적 사이트입니다. Supabase를 붙이면 계정·리뷰·TOP5·청원·제보가 서버에 저장되고, 붙이지 않으면 v8처럼 브라우저 저장소만 쓰는 로컬 미리보기로 동작합니다.

```
ramen-web/
├─ index.html          화면 마크업 + 계정 시트
├─ styles.css          v8 스타일 + 계정 UI
├─ app.js              v8 로직 + Supabase 연동
├─ config.js           ← SUPABASE_URL / SUPABASE_ANON_KEY 를 여기에 넣는다
├─ vercel.json         정적 배포 + 보안 헤더 + SQL 경로 차단
├─ supabase/
│  ├─ schema.sql       테이블·RLS·집계 뷰·관리자 RPC
│  └─ seed.sql         기본 124종
└─ tests/              검증 스크립트(배포에는 필요 없음, vercel.json이 /tests를 404로 막음)
```

---

## 0. 로컬에서 먼저 보기 (Supabase 없이)

```bash
cd ramen-web
python3 -m http.server 3000
# http://localhost:3000
```

- config.js가 비어 있으면 **로컬 모드**: 리뷰·TOP5·청원·제보·올림픽 기록이 `localStorage`(`ramenDex:v3`)에만 저장됩니다.
- 이 상태에서도 도감 124종, 8각 맛 비교, 순위, 최저가, 올림픽, 단종 청원, 제보/관리자 검수(PIN `0000`)가 v8과 똑같이 동작합니다.
- 상단 계정 버튼은 "로컬 모드"로 표시되고, 누르면 설정 안내가 나옵니다.

---

## 1. Supabase 프로젝트 만들기

1. <https://supabase.com/dashboard> → **New project**
2. 이름: `ramen-dex` 등, **Region은 `Northeast Asia (Seoul)`** 권장
3. 데이터베이스 비밀번호를 보관하고 생성 완료까지 대기

## 2. 스키마와 시드 넣기

1. 좌측 **SQL Editor** → **New query**
2. `supabase/schema.sql` 전체를 붙여넣고 **Run** (테이블 7개 + RLS + 집계 뷰 6개·국가별 3개 포함 + 함수 4개). v9로 이미 배포했다면 같은 파일을 다시 Run — `country` 열과 국가별 뷰만 추가되고 데이터는 그대로 남습니다.
3. 이어서 `supabase/seed.sql` 전체를 붙여넣고 **Run** → 기본 124종
4. 확인:

```sql
select count(*) from public.ramen_items;      -- 90
select count(*) from public.ramen_reviews;    -- 0 (리뷰는 로그인 후 쌓인다)
```

> 두 파일 모두 `begin; … commit;`으로 묶여 있어 중간에 실패하면 아무것도 반영되지 않습니다. 오류가 나면 메시지를 그대로 확인하세요.

## 3. 로그인 방식 켜기 (Auth)

**Authentication → Providers**

- **Email**: 기본 활성. `Confirm email`은 켜 두는 편을 권장합니다(= 매직링크).
  - 무료 기본 메일 발송은 횟수 제한이 있습니다. 실제 운영 시 **Authentication → Emails → SMTP Settings**에 본인 SMTP(예: Gmail 앱 비밀번호, Resend)를 넣으세요.
- **Google**: Google Cloud Console → OAuth 클라이언트(ID/Secret) 발급 후 입력.
  - 승인된 리디렉션 URI: `https://<프로젝트ref>.supabase.co/auth/v1/callback`
- **Kakao**: <https://developers.kakao.com> → 애플리케이션 → **Kakao Login** 활성 → REST API 키를 Client ID로, **Client Secret** 발급 후 입력.
  - Redirect URI: `https://<프로젝트ref>.supabase.co/auth/v1/callback`
  - 동의항목에서 **account_email**(선택)을 켜면 관리자 이메일 매칭이 쉬워집니다.

**Authentication → URL Configuration**

| 항목 | 값 |
|---|---|
| Site URL | `https://<배포도메인>` |
| Redirect URLs | `https://<배포도메인>/**`, `http://localhost:3000/**` |

> 이 앱은 Supabase JS v2의 **implicit flow**로 로그인합니다(`flowType: "implicit"`). 매직링크를 다른 브라우저·다른 기기에서 열어도 로그인되도록 하기 위한 선택입니다.

## 4. config.js 채우기

**Project Settings → API**에서 복사:

```js
window.RAMEN_CONFIG = {
  SUPABASE_URL: "https://abcdefghijklmno.supabase.co",
  SUPABASE_ANON_KEY: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9....",
  SITE_URL: "https://ramen-dex.vercel.app"   // 또는 비워 두면 현재 주소 사용
};
```

- `anon`(publishable) 키는 브라우저에 노출되는 공개 키입니다. **`service_role` 키는 절대 넣지 마세요.**
- `SITE_URL`을 넣으면 로그인 후 그 주소로 돌아옵니다. Supabase Redirect URLs에 같은 주소가 있어야 합니다.

새로고침하면 상단 계정 버튼이 **"로그인"**으로 바뀌고, 계정 시트에 Google / 카카오 / 이메일 매직링크가 나타납니다.

## 5. 관리자 등록

검수 대기열은 `admin_users`에 있는 계정에만 열립니다.

```sql
-- ① 이메일만 미리 등록 (가장 간단)
insert into public.admin_users (email) values ('you@example.com')
on conflict (email) do nothing;
```

- 그 이메일로 **처음 로그인하는 순간** UID가 자동 연결되고(트리거), 이후 `is_admin()`이 true가 됩니다.
- 이미 로그인한 적이 있다면 UID를 직접 넣어도 됩니다:

```sql
update public.admin_users set user_id = '<auth.users.id>'
 where email = 'you@example.com';
```

확인:

```sql
select public.is_admin();   -- 관리자 계정으로 로그인한 세션에서 true
```

관리자로 로그인하면 헤더의 **관리자 검수** 버튼에 대기 건수가 뜨고, 승인 시 `ramen_items`로 승격 + `status='approved'`, 반려 시 `status='rejected'`가 됩니다.

## 6. Vercel 배포

**방법 A — CLI**

```bash
npm i -g vercel
cd ramen-web
vercel            # preview
vercel --prod     # production
```

**방법 B — GitHub 연동**

1. `ramen-web/`을 저장소 루트에 두고 push (또는 모노레포면 Root Directory를 `ramen-web`으로 지정)
2. Vercel → **Add New → Project → Import**
3. Framework Preset: **Other**, Build Command: 비움, Output Directory: 비움(루트 그대로 서빙)
4. Deploy → 발급된 도메인을 Supabase **Site URL / Redirect URLs**에 다시 등록

배포 후 체크리스트:

- [ ] `https://<도메인>/config.js`가 no-store로 내려오고 안에 URL/키가 보인다
- [ ] `https://<도메인>/supabase/schema.sql` → 404 (vercel.json rewrite)
- [ ] 계정 시트에서 Google/카카오/매직링크 로그인 성공, 새로고침 후에도 유지
- [ ] 리뷰 작성 → Supabase `ramen_reviews`에 행 생성, 다른 브라우저에서도 보임
- [ ] 내 TOP5 저장 → `user_top5` 5행, 순위 점수가 전체 가중치 합으로 올라감
- [ ] 청원 공감/한마디 → `discontinued_votes` / `discontinued_memos`
- [ ] 올림픽 우승 → `olympics_history`(본인 것만 조회)
- [ ] 제보 → `ramen_submissions` `pending`, 관리자 계정에서 승인 → 도감에 등장

---

## 데이터 구조

| 테이블 | 역할 | 쓰기 권한 |
|---|---|---|
| `ramen_items` | 기본 124종 + 승인된 제보 | 관리자 RPC만 |
| `ramen_reviews` | 이용자 리뷰(별점·맵기·한줄평·8각) | 본인 행만 |
| `user_top5` | 이용자별 TOP5(순위·가중치 5·4·3·2·1) | 본인 행만 |
| `ramen_submissions` | 제보 대기열 `pending/approved/rejected` | INSERT는 누구나(pending), 승인·반려는 관리자 RPC |
| `discontinued_votes` | 단종 청원 공감 | 본인 행만 |
| `discontinued_memos` | 단종 라면 추억 한마디(60자) | 본인 행만 |
| `olympics_history` | 라면 올림픽 우승 기록 | 본인 행 읽기/쓰기 |
| `admin_users` | 관리자 이메일·UID | 본인 행 읽기만 |

집계 뷰: `ramen_item_stats`(리뷰 수·평균), `user_top5_weights`(전체 TOP5 가중치 합), `discontinued_vote_counts`(공감 수).

### 순위 점수 공식

```
점수 = 평균별점 × 10 + min(리뷰수, 30) × 0.3 + 기간가중치 × 노이즈 + Σ(모든 이용자의 TOP5 가중치)
```

클라우드 모드에서는 `user_top5_weights`의 합계가 더해져 **모든 이용자의 TOP5가 전체 순위표에 반영**됩니다. 로컬 모드에서는 내 TOP5 가중치만 더해집니다.

## RLS 요약

- 읽기: 라면·리뷰·TOP5·공감·한마디 공개 / 올림픽 기록·제보는 본인(관리자는 전체)
- 쓰기: 모든 개인 데이터는 `auth.uid() = user_id`
- 제보: `status='pending'`으로만 INSERT, `UPDATE` 정책 없음 → 승인/반려는 `SECURITY DEFINER` 함수(`approve_submission`, `reject_submission`)에서만, 그 안에서 `is_admin()` 확인

## 보안 메모

- CSP에 `'unsafe-inline'`이 들어 있습니다. v8의 포스터 대체 이미지 처리(`onerror="…"`)와 JS가 만드는 인라인 스타일 때문입니다. 나중에 그 핸들러를 `addEventListener`로 바꾸면 `script-src`에서 `'unsafe-inline'`을 뺄 수 있습니다.
- 사용자 입력은 모두 `esc()`로 이스케이프한 뒤 HTML에 넣습니다.
- 리뷰·한마디 길이 제한은 클라이언트(`slice`)와 DB(`check`) 양쪽에 있습니다.
- 스팸이 문제가 되면 Supabase **Auth → Rate Limits**와 프로젝트 요금제를 조정하고, 필요하면 리뷰 INSERT에 Edge Function + Turnstile을 붙이세요.

## 문제 해결

| 증상 | 확인 |
|---|---|
| 계정 버튼이 "로컬 모드" | `config.js`의 두 값이 비었거나 20자 미만, 또는 URL이 `https://`로 시작하지 않음 |
| 로그인 후 화면 그대로 | Supabase Redirect URLs에 현재 도메인 등록 여부, 콘솔의 `[ramen] supabase:` 경고 확인 |
| 매직링크 메일이 안 옴 | 스팸함, SMTP 미설정(무료 발송 제한), 이메일 오타 |
| 카카오 로그인 `KOE205` | 카카오 앱의 Redirect URI가 `https://<ref>.supabase.co/auth/v1/callback`인지 |
| 관리자 검수에 "권한이 없어요" | `admin_users`에 이메일이 있는지, `select public.is_admin();` 결과 |
| 저장이 안 됨(토스트 "서버 저장 실패") | RLS 정책/로그인 상태, 브라우저 콘솔과 Supabase **Logs → API** |
| 124종이 안 보임 | `seed.sql` 실행 여부 |
