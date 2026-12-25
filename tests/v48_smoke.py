#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v48 로컬 실렌더 스모크 — 639종(신규 12종: 국내 2 + 일본 5 + 해외 5) ·
100g당 지표 정렬(100g당 칼로리 낮은 순 / 100g당 나트륨 낮은 순, 7개국어) ·
신규 12종 800×800 로컬 포스터 · 100g당 지표 445종(평균 396kcal·1,532mg) ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v48_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["nobrand-oldestaco-birria-ramen", "samyang-bigcup-jjajjaroni"]
NEW_JP = ["myojo-charumera-shotens-taidashi-shoyu", "nissin-donbei-kitsune-soba",
          "acecook-hachiya-asahikawa-shoyu-oomori", "nissin-u-f-o-black-garimayo-ikasu",
          "nissin-black-donbei-seabura-shoyu-udon"]
NEW_OV = ["maruchan-instant-lunch-flamin-hot-chicken-us", "nissin-cupnoodles-kansas-city-bbq-us",
          "maruchan-saucy-noods-spicy-creamy-chicken-us", "mama-ok-rose-high-protein-th",
          "mama-dried-squid-soup-th"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
SORT_LBL = {
    "ko": ("100g당 칼로리 낮은 순", "100g당 나트륨 낮은 순"),
    "en": ("Fewest kcal per 100 g", "Least sodium per 100 g"),
    "zh": ("每100克热量从低到高", "每100克钠含量从低到高"),
    "ja": ("100gあたりカロリーが低い順", "100gあたりナトリウムが少ない順"),
    "th": ("แคลอรีต่อ 100 กรัมต่ำสุด", "โซเดียมต่อ 100 กรัมต่ำสุด"),
    "vi": ("Ít calo nhất trên 100 g", "Ít natri nhất trên 100 g"),
    "es": ("Menos kcal por 100 g", "Menos sodio por 100 g"),
}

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


def open_detail(page, rid):
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]') || document.querySelector('[data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(200)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(120)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(100)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(450)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def set_sort(page, val):
    page.select_option("#sortSel", val)
    page.wait_for_timeout(350)


def main():
    httpd, url = serve()
    errors, failed, bad_status = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = grid_count(page)
        check("도감 639장", n == 639, n)
        check("푸터 v48", "v48" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=48 (4곳)", page.content().count("?v=48") >= 4, page.content().count("?v=48"))

        # 신규 12종 카드·로컬 포스터·800×800
        grid_html = page.inner_html("#grid")
        for rid in NEW_IDS:
            ok_card = page.locator('#grid [data-open="%s"]' % rid).count() == 1
            ok_src = ('src="images/%s.jpg"' % rid) in grid_html
            check("신규 카드·로컬 포스터 %s" % rid, ok_card and ok_src)
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)
        dims = page.evaluate("""async (ids) => {
            const out = [];
            for (const id of ids) {
                const im = new Image();
                await new Promise(r => { im.onload = r; im.onerror = r; im.src = 'images/' + id + '.jpg'; });
                out.push([id, im.naturalWidth, im.naturalHeight]);
            }
            return out;
        }""", NEW_IDS)
        bad_dim = [d for d in dims if d[1] != 800 or d[2] != 800]
        check("신규 12종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가·원산 필터
        for code, cnt in [("JP", 68), ("US", 8), ("TH", 9), ("ID", 10), ("IN", 4), ("TW", 4), ("PH", 4)]:
            page.click('#countryChips [data-country="%s"]' % code)
            page.wait_for_timeout(280)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(200)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 127종", imp == 127, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 신규 국내 2종
        for rid, kcal, na, won, dt in [
            ("nobrand-oldestaco-birria-ramen", "425", "2,450", "2,980원", "2026.06"),
            ("samyang-bigcup-jjajjaroni", "455", "1,030", "1,400원", None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇰🇷 한국" in t and kcal + "kcal" in f and na in f and won in t and "편의점 기준가" in t
            if dt:
                ok = ok and dt in f
            check("%s 상세(%s·%s·%s)" % (rid, kcal, na, won), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen in [
            ("myojo-charumera-shotens-taidashi-shoyu", "291", "1,493", "252엔"),
            ("nissin-donbei-kitsune-soba", "367", "2,044", "248엔"),
            ("acecook-hachiya-asahikawa-shoyu-oomori", "461", "2,987", "266엔"),
            ("nissin-u-f-o-black-garimayo-ikasu", "445", "1,493", "248엔"),
            ("nissin-black-donbei-seabura-shoyu-udon", "377", "1,847", "248엔"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal + "kcal" in f and na in f and yen in t and "현지 통화 기준" in t
            check("%s %skcal·%s·%s" % (rid, kcal, na, yen), ok, t[:160].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, kcal, na, price in [
            ("maruchan-instant-lunch-flamin-hot-chicken-us", "🇺🇸 미국", "280", "1,330", "$0.78"),
            ("nissin-cupnoodles-kansas-city-bbq-us", "🇺🇸 미국", "380", "1,280", "$1.18"),
            ("maruchan-saucy-noods-spicy-creamy-chicken-us", "🇺🇸 미국", "410", "1,290", "$1.29"),
            ("mama-ok-rose-high-protein-th", "🇹🇭 태국", None, None, "฿25"),
            ("mama-dried-squid-soup-th", "🇹🇭 태국", None, None, "฿7"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and price in f and "현지 통화 기준" in t
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f
            check("%s %s·%s%s" % (rid, badge, price, ("·" + kcal + "kcal") if kcal else ""), ok, t[:160].replace("\n", " "))
            close_detail(page)

        # 100g당 지표: 신규 항목 반영 (평균 396kcal·1,532mg·445종)
        t = open_detail(page, "nobrand-oldestaco-birria-ramen")
        f = t.replace(" ", "")
        check("100g당 지표 — 비리아라면(188kcal·1,084mg)", "188" in f and "1,084" in f and "100g당 비교" in t, t[-160:].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "1,532" in f and "445종" in t and "평균보다 35% 높음" in t)
        check("100g당 지표 평균 갱신(396·1,532·445종)", ok, t[-200:].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "mama-ok-rose-high-protein-th")
        check("마마 OK 로제: 열량·나트륨 미공개라 100g당 지표 없음", "100g당 비교" not in t, "")
        close_detail(page)

        # ---- v48 신규 기능: 100g당 지표 정렬 ----
        opts = page.eval_on_selector_all("#sortSel option", "e => e.map(x => x.textContent)")
        check("정렬 옵션 10개", len(opts) == 10, opts)
        check("정렬 옵션 100g당 2종 라벨", SORT_LBL["ko"][0] in opts and SORT_LBL["ko"][1] in opts, opts)
        set_sort(page, "p100kcal")
        first = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
        flags = page.locator("#grid .p100-flag").count()
        check("100g당 칼로리 낮은 순: 첫 카드 칡냉면", first == "ottogi-chik-naengmyeon", first)
        check("100g당 칼로리 정렬: 카드 칩 445개", flags == 445, flags)
        first_flag = page.inner_text("#grid [data-open=\"ottogi-chik-naengmyeon\"] .p100-flag")
        check("첫 카드 100g당 칩 106 kcal / 100 g", first_flag == "106 kcal / 100 g", first_flag)
        last = page.eval_on_selector_all("#grid [data-open]", "e => e[e.length - 1].dataset.open")
        last_flag = page.locator('#grid [data-open="%s"] .p100-flag' % last).count()
        check("100g당 미확인 항목은 뒤로(마지막 카드 칩 없음)", last_flag == 0, last)
        page.screenshot(path=os.path.join(SHOTS, "v48_sort_p100kcal.png"))
        set_sort(page, "p100na")
        first2 = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
        flags2 = page.locator("#grid .p100-flag").count()
        check("100g당 나트륨 낮은 순: 첫 카드 코코이찌방야 카레우동", first2 == "koko-curry-udon", first2)
        check("100g당 나트륨 정렬: 카드 칩 402개(나트륨 미확인 43종 제외)", flags2 == 402, flags2)
        f2 = page.inner_text("#grid [data-open=\"koko-curry-udon\"] .p100-flag")
        check("첫 카드 100g당 칩 412 mg / 100 g", f2 == "412 mg / 100 g", f2)
        set_sort(page, "default")
        first3 = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
        check("기본순 복귀: 첫 카드 신라면·칩 사라짐", first3 == "shin" and page.locator("#grid .p100-flag").count() == 0, first3)

        # ---- 6개 언어: 정렬 라벨·신규 상세 한글 누출 0 ----
        for code, (l1, l2) in SORT_LBL.items():
            if code == "ko":
                continue
            set_lang(page, code)
            o = page.eval_on_selector_all("#sortSel option", "e => e.map(x => x.textContent)")
            check("%s 정렬 라벨 번역" % code, l1 in o and l2 in o, o[:4])
            t = open_detail(page, "nobrand-oldestaco-birria-ramen")
            leak = page.evaluate("""() => {
                const out = [];
                const n = document.querySelector('#sheetInner #dTitle'); if (n) { const m = String(n.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const d = document.querySelector('#sheetInner .d-desc'); if (d) { const m = String(d.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const s = document.querySelector('#sheetInner #per100'); if (s) { const m = String(s.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const p = document.querySelector('#sortSel'); if (p) { const m = String(p.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 신규 상세·정렬 한글 누출 0" % code, len(leak) == 0 and "100" in t, leak)
            close_detail(page)
        set_lang(page, "ko")
        page.wait_for_timeout(200)

        # 미보강 항목 재확인(2026-12-25): 여전히 미공개
        for rid, needle, label in [
            ("cu-miseong-haejang-pollock", "1,800", "CU 미성 해장한컵 북어맛 영양 미공개 유지"),
            ("cu-cheatkey-fried-udon", "2,200", "CU 치트키 튀김폭탄 튀김우동 영양 미공개 유지"),
            ("cu-deulkkae-nurungji-sujebi", "523", "CU 들깨누룽지수제비 나트륨 미공개 유지"),
            ("shin-heritage", "40주년", "신라면 문화유산 한정판 가격 미공개 유지"),
        ]:
            t = open_detail(page, rid)
            check(label, needle in t, t[:100].replace("\n", " "))
            close_detail(page)

        broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 0", len(bad_status) == 0, bad_status[:3])
        browser.close()

    print("\nSMOKE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
