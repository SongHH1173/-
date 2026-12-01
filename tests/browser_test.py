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

    # 영어 전환
    page.click('.lang-btn[data-lang="en"]')
    page.wait_for_timeout(200)
    check("영어 전환", "Shin" in page.inner_html("#grid") or "Ramyun" in page.inner_html("#grid"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-en.png"))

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
