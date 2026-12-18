#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v33 로컬 실렌더 스모크 — 431종 · 저나트륨 필터 · 신규 10종 포스터/영양.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v33_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["busan-dwae-guk-cup", "gs25-yongsa-ramyeon", "samyang-ppp-buldak-cup",
           "ottogi-ramyeon-maptsodi", "fromtoday-konjac-naengmyeon", "nongshim-shin-toomba-bag",
           "kidari-beef-rice-noodle", "kidari-jungwha-jjamppong", "kidari-janchi-rice-noodle",
           "nongshim-kimchi-jjaguri"]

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
        check("도감 431장", n == 431, n)
        check("푸터 v33", "v33" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=33", "?v=33" in page.content())

        chips = page.inner_text("#naChips")
        check("나트륨 칩 라벨", "나트륨" in page.inner_text("#naLbl"), page.inner_text("#naLbl"))
        check("저나트륨 칩 표시", "1,500mg 이하" in chips, chips.replace("\n", " "))
        low_n = int(page.inner_text('#naChips [data-na="low"] .chip-n'))
        check("저나트륨 100종 이상", low_n >= 100, low_n)
        all_n = n
        page.click('#naChips [data-na="low"]')
        page.wait_for_timeout(250)
        rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("저나트륨 필터 개수 일치", rows == low_n, (rows, low_n))
        grid = page.inner_html("#grid")
        check("저나트륨 목록에 부산 돼국", 'data-open="busan-dwae-guk-cup"' in grid)
        check("저나트륨 목록에 푸팟퐁 불닭", 'data-open="samyang-ppp-buldak-cup"' in grid)
        check("저나트륨 목록에 신라면 없음", 'data-open="shin"' not in grid)
        check("필터 초기화 표시", "1" in page.inner_text("#filterReset"), page.inner_text("#filterReset"))
        dist = page.inner_text("#distBody")
        check("분포 카드 저나트륨 칩", "저나트륨" in dist and str(low_n) in dist, dist.replace("\n", " ")[:100])
        page.screenshot(path=os.path.join(SHOTS, "v33_low_na.png"))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("초기화 복귀 431", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == all_n)

        before_pool = page.inner_text("#picker .pk-pool")
        page.click('#picker [data-pktoggle="lowNa"]')
        page.wait_for_timeout(200)
        after_pool = page.inner_text("#picker .pk-pool")
        check("오늘 뭐 먹지 저나트륨 토글", before_pool != after_pool and str(low_n) in after_pool, (before_pool, after_pool))
        page.click('#picker [data-pktoggle="lowNa"]')
        page.wait_for_timeout(200)

        for rid in NEW_IDS:
            page.evaluate("document.querySelector('#grid').scrollTop = 0")
            cnt = page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length")
            check("신규 항목 " + rid, cnt >= 1, cnt)

        page.click('[data-open="busan-dwae-guk-cup"]')
        page.wait_for_timeout(600)
        sheet = page.inner_text("#sheetInner")
        check("부산 돼국 430kcal", "430" in sheet)
        check("부산 돼국 나트륨 1,480", "1,480" in sheet)
        check("부산 돼국 2,000원", "2,000" in sheet)
        check("부산 돼국 저나트륨 배지", "저나트륨" in page.inner_text("#sheetInner .d-badges"))
        w = page.eval_on_selector("#sheetInner .p-img", "e => e.naturalWidth")
        check("부산 돼국 포스터 800px", w >= 800, w)
        page.click(".d-close")
        page.wait_for_timeout(300)

        page.click('[data-open="fromtoday-konjac-naengmyeon"]')
        page.wait_for_timeout(500)
        sheet = page.inner_text("#sheetInner")
        check("곤약냉면 48kcal", "48" in sheet)
        check("곤약냉면 나트륨 1,590", "1,590" in sheet)
        check("곤약냉면 4,500원", "4,500" in sheet)
        page.click(".d-close")
        page.wait_for_timeout(300)

        # 신규 10종 포스터 경로가 전부 로컬 images/ 인지 확인
        for rid in NEW_IDS:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')") if page.query_selector('[data-open="%s"] img' % rid) else None
            check("포스터 경로 " + rid, bool(src and src.startswith("images/")), src)

        lang_expect = {
            "en": ("Sodium", "≤ 1,500 mg", "Low-sodium"),
            "zh": ("钠", "1,500mg以下", "低钠拉面"),
            "ja": ("ナトリウム", "1,500mg以下", "低塩分ラーメン"),
            "th": ("โซเดียม", "≤1,500 มก.", "บะหมี่โซเดียมต่ำ"),
            "vi": ("Natri", "≤1.500 mg", "Mì ít natri"),
            "es": ("Sodio", "≤1.500 mg", "Ramen bajo en sodio"),
        }
        for code, (lbl, chip, dist) in lang_expect.items():
            if not page.query_selector("#langCur"):
                break
            page.click("#langCur")
            page.wait_for_timeout(150)
            page.click('#langMenu [data-lang="%s"]' % code)
            page.wait_for_timeout(350)
            got_lbl = page.inner_text("#naLbl")
            got_chip = page.inner_text("#naChips").replace("\n", " ")
            got_dist = page.inner_text("#distBody").replace("\n", " ")
            check(code + " 나트륨 라벨", lbl in got_lbl, got_lbl)
            check(code + " 저나트륨 칩", chip in got_chip, got_chip)
            check(code + " 분포 저나트륨", dist in got_dist, got_dist[:80])
        page.click("#langCur")
        page.wait_for_timeout(150)
        page.click('#langMenu [data-lang="ko"]')
        page.wait_for_timeout(300)

        page.screenshot(path=os.path.join(SHOTS, "v33_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v33_local.png"))
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
