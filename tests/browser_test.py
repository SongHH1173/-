#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""헤드리스 Chromium으로 ramen-web을 실제 렌더링해 검증한다.

  1) 로컬 모드(config 비어 있음): v8과 같은 UI/동작 + 콘솔 오류 없음
  2) 클라우드 모드(config 채움 + 가짜 Supabase SDK): 로그인·조회·CRUD·관리자 승인

  python3 tests/browser_test.py
결과 PNG는 기본으로 <workspace>/browser/ 에 저장한다.
"""
import http.server, json, os, re, socket, socketserver, sys, threading, time, functools

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)


# 이번 확장(90 → 124종)에서 새로 넣은 항목. 포스터가 실제로 로드되는지 검증한다.
def new_items_from_app():
    src = open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    out = []
    for rid in NEW_ITEM_IDS:
        m = re.search(r'id:"%s"' % re.escape(rid), src)
        if not m:
            continue
        p = re.search(r'posterUrl:"([^"]+)"', src[m.end():m.end() + 600])
        if p:
            out.append({"id": rid, "poster": p.group(1)})
    return out


NEW_ITEM_IDS = ["shin-geonmyeon", "shin-geonmyeon-cup", "soon-veggie", "baehongdong-makguksu",
                "neoguri-mayobokkeum", "rappokguri", "olive-jjapagetti", "noodlefit-saewootang",
                "noodlefitw-maratang", "noodlefitw-jjamppong", "shin-toomba", "shin-tomyum",
                "buldak-cheese", "buldak-extreme", "buldak-curry", "buldak-mala", "buldak-corn",
                "buldak-yakisoba", "snackmyeon", "bodeul-cheese", "mayeol", "jjasullang",
                "sunhuchu-sagol", "ari-bongole", "ari-truffle-bulgogi", "ari-gochujang-butter",
                "ari-huchu-rabokki", "ari-gim-original", "ari-gim-spicy", "paldo-dosirak",
                "volcano-kkokko", "mishi-eolkeun-cup", "mishi-dambak-cup", "mishi-ojingeo-cup"]

from playwright.sync_api import sync_playwright

FAILS = []
CHECKS = [0]


def check(name, cond, detail=""):
    CHECKS[0] += 1
    if not cond:
        FAILS.append("%s %s" % (name, ("- " + str(detail)) if detail else ""))
        print("  FAIL", name, detail)
    else:
        print("  ok  ", name)


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB)
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def new_page(browser, cloud=False):
    ctx = browser.new_context(viewport={"width": 430, "height": 932}, device_scale_factor=2,
                              locale="ko-KR", timezone_id="Asia/Seoul")
    if cloud:
        ctx.add_init_script(path=os.path.join(HERE, "fake_supabase.js"))
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append("pageerror: %s" % e))
    page.on("console", lambda m: errors.append("console.%s: %s" % (m.type, m.text)) if m.type == "error" else None)
    return ctx, page, errors


CONFIG_CLOUD = """window.RAMEN_CONFIG = {
  SUPABASE_URL: "https://fake-project.supabase.co",
  SUPABASE_ANON_KEY: "fake-anon-key-0123456789abcdefghij",
  SITE_URL: ""
};
"""


def run_local(browser, base):
    print("\n[1] 로컬 모드 (config 비어 있음)")
    ctx, page, errors = new_page(browser, cloud=False)
    page.add_init_script("window.RAMEN_TODAY = '2026-12-01';")  # 신제품 배지 검사 고정 날짜
    page.goto(base + "/index.html", wait_until="load")
    page.wait_for_selector("#grid [data-open]", timeout=15000)
    check("124종 렌더", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 124,
          page.eval_on_selector_all("#grid [data-open]", "els => els.length"))
    check("hero 표시", len(page.inner_text("#heroName")) > 1, page.inner_text("#heroName"))
    check("순위 행", page.eval_on_selector_all("#rankList .rank-row", "e => e.length") == 124)
    check("청원 7종", page.eval_on_selector_all("#petList .pet-card", "e => e.length") == 7)
    check("가격 행", page.eval_on_selector_all("#priceList .pr-row", "e => e.length") > 20)
    check("계정 버튼 = 로컬 모드", "로컬" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))

    # 신규 34종 포스터가 브라우저에서 실제로 로드되는지 (앱과 같은 referrerpolicy로)
    posters = {it["id"]: it["poster"] for it in new_items_from_app() if it["id"] in NEW_ITEM_IDS}
    check("신규 항목 포스터 URL 수집", len(posters) == len(NEW_ITEM_IDS), len(posters))
    loaded = page.evaluate("""async (urls) => {
        const out = [];
        for (const u of urls) {
          out.push(await new Promise((res) => {
            const im = new Image();
            im.referrerPolicy = 'no-referrer';
            im.onload = () => res({ u, ok: im.naturalWidth > 0, w: im.naturalWidth });
            im.onerror = () => res({ u, ok: false, w: 0 });
            im.src = u;
            setTimeout(() => res({ u, ok: false, w: -1 }), 15000);
          }));
        }
        return out;
    }""", list(posters.values()))
    bad = [r for r in loaded if not r["ok"]]
    check("신규 포스터 이미지 로드(34종)", len(bad) == 0, bad[:4])

    # 출시 90일 이내 신제품 배지 (RAMEN_TODAY 고정)
    check("신제품 배지", page.eval_on_selector_all('#grid [data-open="neoguri-mayobokkeum"] .p-new',
                                               "e => e.length") == 1)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-dex.png"))

    # 리뷰 작성
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    page.click('.star-btn[data-star="4"]')
    page.fill("#rvText", "국물이 진하고 면이 쫄깃해요")
    page.click("#submitReview")
    page.wait_for_timeout(300)
    ls = page.evaluate("localStorage.getItem('ramenDex:v3')")
    data = json.loads(ls)
    check("로컬 리뷰 저장", data["reviews"].get("shin") and data["reviews"]["shin"][0]["s"] == 4, str(data["reviews"])[:120])
    check("리뷰 화면 반영", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 1)
    axes = page.inner_text("#tasteWrap")
    check("8축 지표명", all(k in axes for k in ["매운맛", "감칠맛", "향신"]), axes[:80])
    check("8축 지표 undefined 없음", "undefined" not in page.inner_html("#sheetInner"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-detail.png"))
    page.click(".d-close")

    # TOP5
    page.click('[data-tab="top5"]')
    page.click("#t5Add")
    page.wait_for_selector('[data-t5pick="shin"]')
    page.click('[data-t5pick="shin"]')
    page.click("#t5Save")
    page.wait_for_timeout(200)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    check("로컬 TOP5 저장", data["top5"] == ["shin"], data["top5"])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-top5.png"))

    # 청원 공감
    page.click('[data-tab="petition"]')
    before = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt')
    page.click('[data-cheer="ibaeknyang"]')
    page.wait_for_timeout(200)
    after = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt')
    check("공감 수 +1", before != after, "%s -> %s" % (before, after))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-petition.png"))

    # 올림픽
    page.click('[data-tab="olympics"]')
    page.click('[data-olycat="stir"]')
    page.click('[data-olysize="8"]')
    page.click("#olyStart")
    for _ in range(7):
        page.click("#olyPlay [data-oly]")
    page.wait_for_selector("#olyWin:not([hidden])", timeout=5000)
    check("올림픽 우승 화면", "우승" in page.inner_text("#olyWin") or len(page.inner_text("#olyWin")) > 10)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-olympics.png"))

    # 계정 시트(로컬 안내)
    page.click("#acctBtn")
    page.wait_for_selector("#authSheet.open")
    page.wait_for_timeout(450)
    body = page.inner_text("#authInner")
    check("로컬 안내 문구", "Supabase" in body, body[:80])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-account.png"))
    page.click("[data-authclose]")

    # 영어 전환 (K-라면 해외 별칭으로 이름이 바뀐다)
    page.click("#langCur")
    page.click('.lang-opt[data-lang="en"]')
    page.wait_for_timeout(200)
    check("영어 전환", "Shin" in page.inner_html("#grid") or "Ramyun" in page.inner_html("#grid"))
    check("언어 메뉴 닫힘", not page.is_visible("#langMenu"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-en.png"))

    # 영어 모드 구매처: 해외 몰 링크
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(150)
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    offers = page.eval_on_selector_all("#sheetInner .offer", "els => els.map(e => e.getAttribute('href'))")
    check("영어 모드 해외 구매 링크", all(("amazon.com" in h or "yamibuy.com" in h or "yesstyle.com" in h) for h in offers) and len(offers) > 0, offers)
    page.click(".d-close")

    # 7개 언어 전환 (탭 라벨과 라면 이름이 그 언어로 바뀌는지)
    for code, tab_label, probe in [("zh", "图鉴", "辛拉面"), ("ja", "図鑑", "辛ラーメン"),
                                   ("th", "สารานุกรม", "ซินรามยอน"), ("vi", "Sổ tay", "Sổ tay"), ("es", "Guía", "Guía")]:
        page.click("#langCur")
        page.click('.lang-opt[data-lang="%s"]' % code)
        page.wait_for_timeout(160)
        lang_attr = page.get_attribute("html", "lang")
        check("언어 전환 %s · html lang" % code, lang_attr == code, lang_attr)
        check("언어 전환 %s · 탭 라벨" % code, tab_label in page.inner_text("#tabDex"), page.inner_text("#tabDex"))
        if code in ("zh", "ja", "th"):
            check("언어 전환 %s · 라면 이름" % code, probe in page.inner_text("#grid"), probe)
        check("언어 전환 %s · 메뉴 닫힘" % code, not page.is_visible("#langMenu"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-es.png"))

    # ?lang= 링크로 시작
    ctx2, page2, errors2 = new_page(browser, cloud=False)
    page2.goto(base + "/index.html?lang=ja", wait_until="load")
    page2.wait_for_selector("#grid [data-open]", timeout=15000)
    check("?lang=ja 자동 시작", page2.get_attribute("html", "lang") == "ja", page2.get_attribute("html", "lang"))
    check("?lang=ja 탭 라벨", "図鑑" in page2.inner_text("#tabDex"), page2.inner_text("#tabDex"))
    check("?lang=ja URL 유지", "lang=ja" in page2.url, page2.url)
    check("?lang=ja 콘솔 오류 없음", not errors2, errors2[:3])
    page2.screenshot(path=os.path.join(SHOTS, "ramen-local-ja.png"))
    ctx2.close()

    # 나라별 순위: 내 기록이 없는 새 방문 상태에서 시드 순위를 확인한다
    ctx3, page3, errors3 = new_page(browser, cloud=False)
    page3.add_init_script("window.RAMEN_TODAY = '2026-12-01';")
    page3.goto(base + "/index.html", wait_until="load")
    page3.wait_for_selector("#grid [data-open]", timeout=15000)
    page3.click('[data-tab="rank"]')
    page3.wait_for_timeout(250)
    check("국가 칩 9개", page3.eval_on_selector_all("#ctryChips [data-ctry]", "e => e.length") == 9,
          page3.eval_on_selector_all("#ctryChips [data-ctry]", "e => e.length"))

    def top3():
        return page3.eval_on_selector_all("#rankList .rank-row .rank-name", "els => els.slice(0,3).map(e => e.textContent)")

    kr_top = top3()
    page3.click('[data-ctry="US"]')
    page3.wait_for_timeout(250)
    us_top = top3()
    check("미국 순위가 한국과 다름", kr_top != us_top, "%s / %s" % (kr_top, us_top))
    check("미국 1위 = 까르보불닭", "까르보불닭" in us_top[0], us_top)
    check("한국 순위 배지 124개", page3.eval_on_selector_all("#rankList .ctry-badge", "e => e.length") == 124,
          page3.eval_on_selector_all("#rankList .ctry-badge", "e => e.length"))
    check("국가 헤드라인 표시", page3.is_visible("#ctryHead") and "까르보불닭" in page3.inner_text("#ctryHead"),
          page3.inner_text("#ctryHead"))
    page3.screenshot(path=os.path.join(SHOTS, "ramen-local-rank-us.png"))

    page3.click('[data-ctry="JP"]')
    page3.wait_for_timeout(200)
    jp_top = top3()
    check("일본 1위 = 야키소바 불닭", "야키소바" in jp_top[0], jp_top)
    page3.click('[data-ctry="TH"]')
    page3.wait_for_timeout(200)
    th_top = top3()
    check("태국 1위 = 신라면 똠얌", "똠얌" in th_top[0], th_top)
    page3.screenshot(path=os.path.join(SHOTS, "ramen-local-rank-th.png"))
    page3.click('[data-ctry="CN"]')
    page3.wait_for_timeout(200)
    cn_top = top3()
    check("중국 1위 = 마라 불닭", "마라" in cn_top[0], cn_top)
    page3.click('[data-ctry="MX"]')
    page3.wait_for_timeout(200)
    mx_top = top3()
    check("멕시코 1위 = 불닭볶음면", "불닭볶음면" in mx_top[0], mx_top)
    page3.click('[data-ctry="EU"]')
    page3.wait_for_timeout(200)
    eu_top = top3()
    check("유럽 1위 = 까르보불닭", "까르보불닭" in eu_top[0], eu_top)
    check("국가별 순위 콘솔 오류 없음", not errors3, errors3[:3])
    ctx3.close()

    # 한국어로 돌아와 내 국가·리뷰 국가 확인
    page.click("#langCur")
    page.click('.lang-opt[data-lang="ko"]')
    page.wait_for_timeout(200)

    # 내 국가 선택 → 저장
    page.click('[data-tab="top5"]')
    page.wait_for_selector("#t5Country")
    page.select_option("#t5Country", "TH")
    page.wait_for_timeout(250)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    check("내 국가 저장", data.get("country") == "TH", data.get("country"))

    # 리뷰에 국가 값
    page.click('[data-tab="dex"]')
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    check("리뷰 폼 국가 선택기", page.is_visible("#rvCountry"), page.inner_text("#rvCountry"))
    page.select_option("#rvCountry", "VN")
    page.click('.star-btn[data-star="5"]')
    page.click("#submitReview")
    page.wait_for_timeout(300)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    recs = [r for r in data["reviews"].get("shin", []) if r.get("country")]
    check("리뷰에 국가 저장", bool(recs) and recs[0]["country"] == "VN", data["reviews"].get("shin"))

    check("로컬 콘솔 오류 없음", not errors, errors[:3])
    ctx.close()


def run_cloud(browser, base):
    print("\n[2] 클라우드 모드 (가짜 Supabase SDK)")
    ctx, page, errors = new_page(browser, cloud=True)
    page.route("**/config.js", lambda route: route.fulfill(
        status=200, content_type="application/javascript", body=CONFIG_CLOUD))
    page.goto(base + "/index.html", wait_until="load")
    page.wait_for_function("document.querySelector('#acctTxt') && document.querySelector('#acctTxt').textContent.indexOf('테스터') >= 0",
                           timeout=20000)
    check("로그인 상태 표시", "테스터" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))
    n = page.eval_on_selector_all("#grid [data-open]", "els => els.length")
    check("서버 라면 목록(10종)으로 교체", n == 10, n)
    check("클라우드 문구(푸터)", "Supabase" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-dex.png"))

    # 이웃 리뷰 보임
    page.click('#grid [data-open="a"]')
    page.wait_for_selector("#sheet.open")
    sheet = page.inner_text("#sheetInner")
    check("다른 이용자 리뷰 표시", "다른사람" in sheet and "이웃이 남긴 리뷰" in sheet)
    check("내 리뷰와 구분", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 0)

    # 리뷰 작성 → DB
    page.click('.star-btn[data-star="5"]')
    page.fill("#rvText", "클라우드 리뷰")
    page.click("#submitReview")
    page.wait_for_timeout(500)
    rows = page.evaluate("window.__FAKE.db.ramen_reviews.filter(r => r.user_id === 'u1')")
    check("리뷰가 DB에 저장", len(rows) == 1 and rows[0]["item_id"] == "a" and rows[0]["stars"] == 5, rows)
    check("리뷰에 country 저장", bool(rows) and rows[0].get("country") in ("KR", "US", "CN", "JP", "TH", "VN", "MX", "EU"),
          rows[0].get("country") if rows else None)
    check("내 리뷰 표시", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 1)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-detail.png"))
    page.click(".d-close")

    # TOP5 저장 → 전체 가중치 합산
    page.click('[data-tab="rank"]')
    page.wait_for_timeout(200)
    before = page.inner_text('.rank-row[data-open="c"] .sc')
    page.click('[data-tab="top5"]')
    page.click("#t5Add")
    page.wait_for_selector('[data-t5pick="c"]')
    page.click('[data-t5pick="c"]')
    page.click("#t5Save")
    page.wait_for_timeout(800)
    t5 = page.evaluate("window.__FAKE.db.user_top5.filter(r => r.user_id === 'u1')")
    check("TOP5가 DB에 저장", len(t5) == 1 and t5[0]["item_id"] == "c" and t5[0]["weight"] == 5, t5)
    check("TOP5에 country 저장", bool(t5) and t5[0].get("country") in ("KR", "US", "CN", "JP", "TH", "VN", "MX", "EU"),
          t5[0].get("country") if t5 else None)
    page.click('[data-tab="rank"]')
    page.wait_for_timeout(300)
    after = page.inner_text('.rank-row[data-open="c"] .sc')
    check("전체 TOP5 가중치가 점수에 합산", float(before) + 5 == float(after), "%s -> %s" % (before, after))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-rank.png"))

    # 공감
    page.click('[data-tab="petition"]')
    before = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt').replace(",", "")
    page.click('[data-cheer="ibaeknyang"]')
    page.wait_for_timeout(600)
    after = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt').replace(",", "")
    votes = page.evaluate("window.__FAKE.db.discontinued_votes.filter(r => r.disc_id === 'ibaeknyang').length")
    check("공감 저장(DB)", votes == 3, votes)
    check("공감 수 반영", int(after) == int(before) + 1, "%s -> %s" % (before, after))

    # 한마디
    page.click('[data-memo="giseumyeon"]')
    page.fill("#petInput", "그 시절 그 맛")
    page.click('[data-petsend="giseumyeon"]')
    page.wait_for_timeout(600)
    memos = page.evaluate("window.__FAKE.db.discontinued_memos.filter(r => r.disc_id === 'giseumyeon')")
    check("추억 한마디 저장", len(memos) == 1 and memos[0]["body"] == "그 시절 그 맛", memos)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-petition.png"))

    # 제보
    page.click('[data-tab="dex"]')
    page.click("#addReport")
    page.wait_for_selector("#reportSheet.open")
    page.fill("#rpName", "제보라면")
    page.fill("#rpBrand", "제보식품")
    page.fill("#rpDesc", "제보 테스트")
    page.click("#rpSubmit")
    page.wait_for_timeout(600)
    subs = page.evaluate("window.__FAKE.db.ramen_submissions")
    check("제보가 pending으로 저장", len(subs) == 1 and subs[0]["status"] == "pending", subs)
    check("일반 계정은 검수 대기열 없음", page.evaluate("window.__FAKE.db.ramen_submissions.length") == 1
          and "0" == page.inner_text("#adminBadge") if page.is_visible("#adminBadge") else True)

    # 관리자로 전환 → 승인
    page.evaluate("window.__FAKE.setUser('admin')")
    page.wait_for_function("document.querySelector('#acctTxt').textContent.indexOf('관리자') >= 0", timeout=20000)
    page.wait_for_timeout(500)
    page.click("#openAdmin")
    page.wait_for_selector("[data-approve]", timeout=10000)
    page.wait_for_timeout(450)
    check("관리자 대기열 1건", page.eval_on_selector_all("#adminInner .ad-card", "e => e.length") == 1)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-admin.png"))
    page.click("[data-approve]")
    page.wait_for_timeout(1200)
    approved = page.evaluate("window.__FAKE.db.ramen_submissions[0].status")
    items = page.evaluate("window.__FAKE.db.ramen_items.length")
    check("승인 처리", approved == "approved", approved)
    check("도감에 승격", items == 11, items)
    page.click("[data-aclose]")
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)
    check("화면 도감 11종", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 11,
          page.eval_on_selector_all("#grid [data-open]", "els => els.length"))
    check("승인 라면 노출", "제보라면" in page.inner_html("#grid"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-dex-4.png"))

    # 올림픽 우승 기록 → DB
    page.click('[data-tab="olympics"]')
    page.click('[data-olycat="all"]')
    page.click('[data-olysize="8"]')
    page.click("#olyStart")
    for _ in range(10):
        if page.is_visible("#olyWin"):
            break
        page.click("#olyPlay [data-oly]")
    page.wait_for_timeout(800)
    oly = page.evaluate("window.__FAKE.db.olympics_history")
    check("올림픽 기록이 DB에 저장", len(oly) == 1 and oly[0]["user_id"] == "admin1" and oly[0]["size"] == 8, oly)
    check("올림픽 기록 화면 유지", len(page.inner_text("#olyHist")) > 5)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-olympics.png"))

    # 로그아웃
    page.click("#acctBtn")
    page.wait_for_selector("#authSheet.open")
    page.wait_for_timeout(450)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-account.png"))
    page.click('[data-auth="signout"]')
    page.wait_for_function("document.querySelector('#acctTxt').textContent.indexOf('로그인') >= 0", timeout=15000)
    page.wait_for_timeout(500)
    check("로그아웃 후 계정 표시", "로그인" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))
    check("로그아웃 시 로컬 캐시 삭제", page.evaluate("localStorage.getItem('ramenDex:v3')") is None)
    check("클라우드 콘솔 오류 없음", not errors, errors[:5])
    ctx.close()


def main():
    httpd, port = serve()
    base = "http://127.0.0.1:%d" % port
    print("serving", WEB, "at", base)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            run_local(browser, base)
            run_cloud(browser, base)
        finally:
            browser.close()
    httpd.shutdown()
    print("\n검사 %d개 · 실패 %d개" % (CHECKS[0], len(FAILS)))
    if FAILS:
        for f in FAILS:
            print(" -", f)
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
