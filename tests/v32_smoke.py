#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v32 로컬 실렌더 스모크 — 421종 · 원산(수입) 필터 · 신규 9종 포스터.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v32_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["indomie-migoreng", "nissin-cupnoodle-seafood", "mama-cup-shrimp-tomyum",
           "gs25-myeonwang", "theborn-baek-jjajang-cup", "cu-chocobi-jjajang",
           "cu-heundungi-white-soup", "samlip-myeongin-udon", "cj-gome-jungwha-jjamppong"]

fails = []


def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        fails.append(name)


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, "http://127.0.0.1:%d/index.html" % httpd.server_address[1]


def main():
    httpd, url = serve()
    errors, failed = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1360, "height": 1000})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 421장", n == 421, n)
        check("푸터 v32", "v32" in page.inner_text("#footNote"), page.inner_text("#footNote"))

        chips = page.inner_text("#originChips")
        check("원산 칩 수입 8", "수입" in chips and "8" in chips, chips.replace("\n", " "))
        all_n = n
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(250)
        rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입 필터 8종", rows == 8, rows)
        grid = page.inner_html("#grid")
        check("수입 필터에 인도미", 'data-open="indomie-migoreng"' in grid)
        check("수입 필터에 신라면 없음", 'data-open="shin"' not in grid)
        check("필터 초기화 표시", "1" in page.inner_text("#filterReset"), page.inner_text("#filterReset"))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("초기화 복귀 421", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == all_n)

        for rid in NEW_IDS:
            page.evaluate("document.querySelector('#grid').scrollTop = 0")
            cnt = page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length")
            check("신규 항목 " + rid, cnt >= 1, cnt)

        page.click('[data-open="indomie-migoreng"]')
        page.wait_for_timeout(600)
        sheet = page.inner_text("#sheetInner")
        check("인도미 423kcal", "423" in sheet)
        check("인도미 나트륨 808", "808" in sheet)
        check("인도미 696원", "696" in sheet)
        w = page.eval_on_selector("#sheetInner .p-img", "e => e.naturalWidth")
        check("인도미 포스터 800px", w >= 800, w)
        page.click(".d-close")
        page.wait_for_timeout(300)

        page.select_option("#langSel", "ja") if page.query_selector("#langSel") else None
        page.wait_for_timeout(500)
        if page.query_selector("#langSel"):
            check("일본어 원산 라벨", "原産" in page.inner_text("#originLbl"), page.inner_text("#originLbl"))
            check("일본어 수입 라벨", "輸入" in page.inner_text("#originChips"), page.inner_text("#originChips").replace("\n", " "))
            check("일본어 분포 수입", "輸入ラーメン" in page.inner_text("#distBody"), page.inner_text("#distBody").replace("\n", " ")[:80])

        for rid in NEW_IDS[:4]:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')") if page.query_selector('[data-open="%s"] img' % rid) else None
            check("포스터 경로 " + rid, bool(src and src.startswith("images/")), src)

        page.screenshot(path=os.path.join(SHOTS, "v32_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v32_local.png"))
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
