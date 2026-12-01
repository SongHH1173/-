# 라면도감 · Ramen Dex (Vercel + Supabase)

`ramen-app/index.html` v8(90종 도감 · 8각 맛 비교 · 순위 · 내 TOP5 · 라면 올림픽 · 단종 청원 · 제보/관리자 검수 · KR/EN)을 빌드 없는 정적 사이트로 옮기고, Supabase 계정·DB를 붙인 배포용 프로젝트입니다.

## 바로 보기

```bash
cd ramen-web
python3 -m http.server 3000      # http://localhost:3000
```

`config.js`가 비어 있으면 **로컬 모드**로 동작합니다(브라우저 localStorage). 카탈로그는 2026년 12월 기준 124종입니다.

## 배포

1. Supabase 프로젝트 생성 → SQL Editor에서 `supabase/schema.sql` → `supabase/seed.sql` 실행
2. Auth에서 Google / Kakao / Email(매직링크) 켜고 URL Configuration 등록
3. `config.js`에 `SUPABASE_URL`, `SUPABASE_ANON_KEY` 입력
4. 관리자 등록: `insert into public.admin_users (email) values ('you@example.com');`
5. Vercel에 `ramen-web/`를 올린다 (Framework: Other, Build Command 없음)

자세한 단계·체크리스트·문제 해결: **[DEPLOY.md](DEPLOY.md)**

## 파일

| 파일 | 역할 |
|---|---|
| `index.html` | 화면 마크업 + 계정 시트. 스타일/스크립트는 외부 파일 |
| `styles.css` | v8 스타일 + 계정 UI |
| `app.js` | v8 로직 + Supabase 연동(로컬 폴백 포함) |
| `config.js` | `SUPABASE_URL` / `SUPABASE_ANON_KEY` (비우면 로컬 모드) |
| `vercel.json` | 정적 배포, 보안 헤더(CSP 등), `/supabase`·`/tests` 차단 |
| `supabase/schema.sql` | 테이블 7개 + RLS + 집계 뷰 3개 + 관리자 RPC |
| `supabase/seed.sql` | 기본 124종 (2026-12 확장) |
| `tests/` | 검증 스크립트 (배포에는 쓰이지 않음) |

## 검증

```bash
python3 tests/quickjs_parity.py   # v8과 로컬 모드 100% 동일한지 (해시 비교)
python3 tests/browser_test.py     # 헤드리스 Chromium: 로컬 + 클라우드(가짜 SDK) 36개 검사
```

`tests/browser_test.py`는 Playwright(Chromium)가 필요합니다: `pip install playwright && playwright install chromium`.
