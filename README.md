# 라면도감 · Ramen Dex (Vercel + Supabase)

`ramen-app/index.html` v8(90종 도감 · 8각 맛 비교 · 순위 · 내 TOP5 · 라면 올림픽 · 단종 청원 · 제보/관리자 검수)을 빌드 없는 정적 사이트로 옮기고, Supabase 계정·DB를 붙인 배포용 프로젝트입니다. v10에서 7개 언어(ko/en/zh/ja/th/vi/es)와 나라별 인기 순위(9개 국가 필터)를, **v11에서 간편 제보(사진·한 줄) · 관리자 검수/편집 · 개발자에게 한마디 · 관리자 보안 강화**를, **v12에서 조건 뽑기(‘오늘 뭐 먹지?’) · 비슷한 맛 라면 추천 · 137종 도감**을 더했습니다.

## 바로 보기

```bash
cd ramen-web
python3 -m http.server 3000      # http://localhost:3000
```

`config.js`가 비어 있으면 **로컬 모드**로 동작합니다(브라우저 localStorage). 카탈로그는 2026년 12월 기준 137종입니다.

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
| `i18n.js` | zh·ja·th·vi·es 번역 사전(UI 396키 + 라면 이름 61종 현지 표기). 없으면 영어로 fallback |
| `supabase/schema.sql` | 테이블 8개 + RLS + 집계 뷰 6개(국가별 3개 포함) + 관리자 RPC 4개 |
| `supabase/seed.sql` | 기본 137종 (2026-12 v12 확장) |
| `tests/` | 검증 스크립트 (배포에는 쓰이지 않음) |

## 검증

```bash
python3 tests/quickjs_parity.py   # v8과 로컬 모드 동일성(해시) + v11 신규 기능(cases_web.js)
python3 tests/browser_test.py     # 헤드리스 Chromium: 로컬 + 클라우드(가짜 SDK) 127개 검사
```

## 다국어 · 나라별 순위

- **언어**: 우상단 `KO` 버튼 → 7개 언어. `?lang=ja`처럼 주소로도 시작할 수 있고, 고른 언어는 주소(`?lang=`)와 기기에 저장됩니다.
- **나라별 순위**: 순위 탭의 국가 칩(ALL·KR·US·CN·JP·TH·VN·MX·EU). 각 시장의 실제 K-라면 인기 경향을 `CSW` 시드 가중치로 깔고, 그 나라 이용자의 TOP5 가중치·리뷰 점수를 더해 계산합니다. 각 줄의 `🇰🇷 #n` 배지가 한국 순위입니다.
- **내 국가**: 리뷰 폼과 TOP5 화면에서 고르며, 접속 언어·타임존으로 기본값이 잡힙니다. 저장되는 리뷰·TOP5 행에 `country`가 함께 들어가 Supabase 집계 뷰(`user_top5_country_weights`, `ramen_review_country_stats`, `ramen_country_rank_input`)로 모입니다.
- **구매처**: 한국어 모드는 쿠팡·네이버쇼핑·G마켓·11번가, 그 외 언어는 Amazon·Yamibuy·YesStyle 검색 링크를 씁니다.
- 기존 배포 DB는 `supabase/schema.sql`을 다시 실행하면 `alter table ... add column if not exists country`로 열과 뷰만 추가됩니다(데이터 보존).

## v11 · 간편 제보 · 관리자 편집 · 피드백

- **간편 제보**: `+ 라면 추가 제보` → 사진 한 장(브라우저에서 900px·JPEG 0.72로 줄여 data URL 저장) 또는 한 줄 메모 하나면 접수됩니다. 이름·제조사·가격 같은 자세한 항목은 "상세 정보 직접 입력하기(선택)"로 접혀 있습니다.
- **관리자 검수·편집**: 검수 대기 탭에서 이용자가 올린 사진·메모를 보며 이름(한/영)·제조사·카테고리·봉지/컵·가격·설명·포스터·8축 맛 지표를 고친 뒤 승인합니다. 도감 편집 탭에서는 이미 승인된 라면(포스터가 없거나 틀린 항목)을 열어 사진 추가·교체와 내용 수정을 저장합니다.
- **개발자에게 한마디**: 앱 하단 버튼 → 닉네임/이메일(선택) + 내용. `app_feedback` 테이블(누구나 INSERT, 관리자만 SELECT)에 쌓이고 관리자 화면의 "유저 피드백" 탭에서 봅니다. 로컬 모드는 `localStorage`(`ramenDex:feedback:v1`).
- **보안**: `config.js`에 Supabase 값이 들어간 배포 모드에서는 PIN `0000` 로그인을 없애고, `admin_users`에 등록된 계정(`is_admin()`)으로 로그인했을 때만 관리자 버튼·탭이 보입니다. 로컬 미리보기에서는 기존처럼 PIN `0000`으로 체험합니다.

`tests/browser_test.py`는 Playwright(Chromium)가 필요합니다: `pip install playwright && playwright install chromium`.

## v12 · 조건 뽑기 · 비슷한 라면 · 137종

- **오늘 뭐 먹지? (조건 뽑기)**: 도감 상단 히어로 아래 패널에서 형태(봉지/컵)·종류(국물/볶음/비빔/짜장)·맵기(순한/보통/매운)를 고르거나 “아직 평가 안 한 것만”을 켜고 `한 봉지 뽑기`를 누르면, 조건에 맞는 라면 중 한 종을 무작위로 골라 결과 카드로 보여 줍니다. 조건에 맞는 풀이 몇 종인지 함께 표시하고, 결과 카드를 누르면 상세로 이어집니다. “늘 먹던 것만 고르는 습관”을 깨는 것이 목적입니다.
- **비슷한 맛, 다른 브랜드**: 상세 시트의 가격 아래에 8축 맛 지표가 가까운 라면 3종을 추천합니다. 같은 브랜드 안에서만 맴돌지 않도록 다른 제조사를 먼저 채웁니다.
- **도감 137종**: 124종에 실존 제품 13종을 더했습니다 — 오뚜기 컵누들 매콤한맛·우동맛·로제맛, 농심 짜파게티 범벅·둥지 비빔냉면·사천짜파게티·우육탕/새우탕/짜파게티 큰사발면, 오뚜기 콕콕콕 라면볶이·열광라볶이, 팔도 마라왕 비빔면·킹뚜껑. 제품명·제조사·형태·중량·열량·가격은 2026-12-08 기준 제조사·판매처 공개 정보로 확인했고, 8축 맛 지표와 예시 리뷰는 이 도감의 편집 기준값입니다.
- **번역**: zh/ja/th/vi/es에 새 UI 문구(뽑기·추천)와 새 라면 이름 13종의 zh/ja 표기를 추가했습니다(나머지 언어는 영어 이름으로 대체).
