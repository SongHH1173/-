# 라면도감 · Ramen Dex (Vercel + Supabase)

`ramen-app/index.html` v8(90종 도감 · 8각 맛 비교 · 순위 · 내 TOP5 · 라면 올림픽 · 단종 청원 · 제보/관리자 검수)을 빌드 없는 정적 사이트로 옮기고, Supabase 계정·DB를 붙인 배포용 프로젝트입니다. **v10에서 7개 언어(ko/en/zh/ja/th/vi/es)와 나라별 인기 순위(9개 국가 필터)를 더했습니다.**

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
| `i18n.js` | zh·ja·th·vi·es 번역 사전(UI 304키 + 라면 이름 48종 현지 표기). 없으면 영어로 fallback |
| `supabase/schema.sql` | 테이블 7개 + RLS + 집계 뷰 6개(국가별 3개 포함) + 관리자 RPC |
| `supabase/seed.sql` | 기본 124종 (2026-12 확장) |
| `tests/` | 검증 스크립트 (배포에는 쓰이지 않음) |

## 검증

```bash
python3 tests/quickjs_parity.py   # v8과 로컬 모드 100% 동일한지 (해시 비교)
python3 tests/browser_test.py     # 헤드리스 Chromium: 로컬 + 클라우드(가짜 SDK) 81개 검사
```

## 다국어 · 나라별 순위

- **언어**: 우상단 `KO` 버튼 → 7개 언어. `?lang=ja`처럼 주소로도 시작할 수 있고, 고른 언어는 주소(`?lang=`)와 기기에 저장됩니다.
- **나라별 순위**: 순위 탭의 국가 칩(ALL·KR·US·CN·JP·TH·VN·MX·EU). 각 시장의 실제 K-라면 인기 경향을 `CSW` 시드 가중치로 깔고, 그 나라 이용자의 TOP5 가중치·리뷰 점수를 더해 계산합니다. 각 줄의 `🇰🇷 #n` 배지가 한국 순위입니다.
- **내 국가**: 리뷰 폼과 TOP5 화면에서 고르며, 접속 언어·타임존으로 기본값이 잡힙니다. 저장되는 리뷰·TOP5 행에 `country`가 함께 들어가 Supabase 집계 뷰(`user_top5_country_weights`, `ramen_review_country_stats`, `ramen_country_rank_input`)로 모입니다.
- **구매처**: 한국어 모드는 쿠팡·네이버쇼핑·G마켓·11번가, 그 외 언어는 Amazon·Yamibuy·YesStyle 검색 링크를 씁니다.
- 기존 배포 DB는 `supabase/schema.sql`을 다시 실행하면 `alter table ... add column if not exists country`로 열과 뷰만 추가됩니다(데이터 보존).

`tests/browser_test.py`는 Playwright(Chromium)가 필요합니다: `pip install playwright && playwright install chromium`.
