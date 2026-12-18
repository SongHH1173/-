#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34 로컬 실렌더 스모크 — 441종 · 제조사 도장깨기 · 뽑기 가성비/저칼로리 토글 · 신규 10종 포스터/영양.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \\
  python3 tests/v34_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["nongshim-shin-burger-cup", "nongshim-shin-spicyqueen-cup",
           "samyang-maptaeng-cheongyang-small", "harim-dokushima-ramen", "maruchan-mochi-udon",
           "doll-chomyeonwang-chili", "doll-chomyeonwang-oyster", "mijungdang-vietnam-rice-noodle",
           "samlip-haimyeon-chongqing-malatang", "bobae-banjeom-jjamppong-eomuk-cup"]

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
    errors, failed, bad_status = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1360, "height": 1000})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 441장", n == 441, n)
        check("푸터 v34", "v34" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=34", "?v=34" in page.content())
        check("분포 배지 440종", "440" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

        for rid in NEW_IDS:
            cnt = page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length")
            check("신규 항목 " + rid, cnt >= 1, cnt)

        # 신규 10종 포스터: 로컬 images/ 경로 + 실제 800×800 로드
        for rid in NEW_IDS:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')")
            check("포스터 경로 " + rid, bool(src and src.startswith("images/") and src.endswith(".jpg")), src)
        for rid in ["nongshim-shin-burger-cup", "harim-dokushima-ramen", "doll-chomyeonwang-chili",
                    "mijungdang-vietnam-rice-noodle", "bobae-banjeom-jjamppong-eomuk-cup"]:
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(450)
            dims = page.eval_on_selector("#sheetInner .p-img", "e => [e.naturalWidth, e.naturalHeight]")
            check(rid + " 포스터 800×800", dims == [800, 800], dims)
            page.click(".d-close")
            page.wait_for_timeout(200)

        # 보강 항목 확인
        page.click('[data-open="haemul-eomuk"]')
        page.wait_for_timeout(450)
        sheet = page.inner_text("#sheetInner")
        check("신라면 해물&어묵 550kcal", "550" in sheet)
        check("신라면 해물&어묵 나트륨 1,780", "1,780" in sheet)
        check("신라면 해물&어묵 1,900원", "1,900" in sheet)
        page.click(".d-close")
        page.wait_for_timeout(200)

        # 제조사 도장깨기: 초기 상태
        c0 = page.inner_text("#collect")
        check("도장깨기 제목", "도장깨기" in c0, c0[:60])
        check("도장깨기 요약 0/32", "0/32곳 완주" in c0, c0[:80])
        check("도장깨기 안내", "먹어봤어요" in c0)
        # 돌 2종 먹어봄 표시 → 2/2 완주
        for rid in ["doll-chomyeonwang-chili", "doll-chomyeonwang-oyster"]:
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(350)
            page.click('[data-eat="%s"]' % rid)
            page.wait_for_timeout(150)
            page.click(".d-close")
            page.wait_for_timeout(200)
        c1 = page.inner_text("#collect")
        check("도장깨기 1/32곳 완주", "1/32곳 완주" in c1, c1[:120])
        chip = page.query_selector('#collect .bstamp-chip[data-brand="돌"]')
        check("돌 도장 칩 표시", chip is not None)
        if chip:
            check("돌 도장 완주 클래스", "done" in (chip.get_attribute("class") or ""), chip.get_attribute("class"))
            check("돌 도장 2/2 ✓", "2/2 ✓" in chip.inner_text(), chip.inner_text())
            chip.click()
            page.wait_for_timeout(300)
            rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
            check("도장 칩 클릭 → 돌 2종", rows == 2, rows)
            page.click("#filterReset")
            page.wait_for_timeout(300)
        check("초기화 복귀 441", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 441)
        page.screenshot(path=os.path.join(SHOTS, "v34_brand_stamp.png"))

        # 오늘 뭐 먹지: 가성비·저칼로리 토글
        before_pool = page.inner_text("#picker .pk-pool")
        page.click('#picker [data-pktoggle="value"]')
        page.wait_for_timeout(200)
        value_pool = page.inner_text("#picker .pk-pool")
        check("가성비 토글 풀 변화", before_pool != value_pool and "441" not in value_pool, (before_pool, value_pool))
        check("가성비 토글 aria-pressed", page.get_attribute('#picker [data-pktoggle="value"]', "aria-pressed") == "true")
        page.click('#picker [data-pktoggle="light"]')
        page.wait_for_timeout(200)
        both_pool = page.inner_text("#picker .pk-pool")
        check("저칼로리 토글 풀 축소", both_pool != value_pool, (value_pool, both_pool))
        check("저칼로리 토글 aria-pressed", page.get_attribute('#picker [data-pktoggle="light"]', "aria-pressed") == "true")
        page.click('#picker [data-pktoggle="value"]')
        page.click('#picker [data-pktoggle="light"]')
        page.wait_for_timeout(200)
        check("토글 해제 후 풀 복귀", page.inner_text("#picker .pk-pool") == before_pool)
        page.screenshot(path=os.path.join(SHOTS, "v34_picker.png"))

        # 7개국어 확인 (ko 포함)
        lang_expect = {
            "ko": ("가성비 (1,500원 이하)", "저칼로리 (400kcal 이하)", "제조사 도장깨기"),
            "en": ("Best value", "Low-calorie", "Maker stamps"),
            "zh": ("性价比", "低卡", "制造商集章"),
            "ja": ("コスパ", "低カロリー", "メーカー制覇スタンプ"),
            "th": ("คุ้มค่า", "แคลอรีต่ำ", "สะสมตราผู้ผลิต"),
            "vi": ("Đáng tiền", "Ít calo", "Bộ tem hãng sản xuất"),
            "es": ("Buena relación", "Baja en calorías", "Sellos por fabricante"),
        }
        for code, (pv, pl, st) in lang_expect.items():
            if code != "ko":
                page.click("#langCur")
                page.wait_for_timeout(150)
                page.click('#langMenu [data-lang="%s"]' % code)
                page.wait_for_timeout(350)
            got_pool = page.inner_text("#picker")
            got_col = page.inner_text("#collect")
            check(code + " 가성비 토글 라벨", pv in got_pool, pv)
            check(code + " 저칼로리 토글 라벨", pl in got_pool, pl)
            check(code + " 도장깨기 라벨", st in got_col, got_col[:50])
        page.click("#langCur")
        page.wait_for_timeout(150)
        page.click('#langMenu [data-lang="ko"]')
        page.wait_for_timeout(300)

        # 깨진 이미지 0 (현재 DOM의 모든 img)
        broken = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) out.push(im.getAttribute('src')); });
            return out;
        }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        page.screenshot(path=os.path.join(SHOTS, "v34_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v34_local.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
