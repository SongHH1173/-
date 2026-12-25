# -*- coding: utf-8 -*-
"""v48 라이브 실측 — https://ten-gilt-86.vercel.app"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["nobrand-oldestaco-birria-ramen", "samyang-bigcup-jjajjaroni",
           "myojo-charumera-shotens-taidashi-shoyu", "nissin-donbei-kitsune-soba",
           "acecook-hachiya-asahikawa-shoyu-oomori", "nissin-u-f-o-black-garimayo-ikasu",
           "nissin-black-donbei-seabura-shoyu-udon",
           "maruchan-instant-lunch-flamin-hot-chicken-us", "nissin-cupnoodles-kansas-city-bbq-us",
           "maruchan-saucy-noods-spicy-creamy-chicken-us", "mama-ok-rose-high-protein-th", "mama-dried-squid-soup-th"]
SORT_LANG = {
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


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(120)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(500)


def open_detail(page, rid):
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(320)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    resp = page.goto(BASE + "/?lang=ko&v=48live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=48 (4곳)", html.count("?v=48") >= 4, html.count("?v=48"))
    check("푸터 v48", "v48" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 639장", n == 639, n)
    grid = page.inner_html("#grid")
    for rid in NEW_IDS:
        ok = page.locator('#grid [data-open="%s"]' % rid).count() == 1 and ('src="images/%s.jpg"' % rid) in grid
        check("신규 카드·로컬 포스터 %s" % rid, ok)
    dims = page.evaluate("""async (ids) => {
        const out = [];
        for (const id of ids) {
            const im = new Image();
            await new Promise(r => { im.onload = r; im.onerror = r; im.src = 'images/' + id + '.jpg'; });
            out.push([id, im.naturalWidth, im.naturalHeight]);
        }
        return out;
    }""", NEW_IDS)
    check("신규 12종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])
    # 국가 필터
    for code, cnt in [("JP", 68), ("US", 8), ("TH", 9)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("nobrand-oldestaco-birria-ramen", "2,980원"), ("samyang-bigcup-jjajjaroni", "1,400원"),
                        ("myojo-charumera-shotens-taidashi-shoyu", "252엔"),
                        ("nissin-donbei-kitsune-soba", "248엔"),
                        ("acecook-hachiya-asahikawa-shoyu-oomori", "266엔"),
                        ("nissin-u-f-o-black-garimayo-ikasu", "1,493"),
                        ("nissin-black-donbei-seabura-shoyu-udon", "1,847"),
                        ("maruchan-instant-lunch-flamin-hot-chicken-us", "$0.78"),
                        ("nissin-cupnoodles-kansas-city-bbq-us", "$1.18"),
                        ("maruchan-saucy-noods-spicy-creamy-chicken-us", "$1.29"),
                        ("mama-ok-rose-high-protein-th", "฿25"),
                        ("mama-dried-squid-soup-th", "฿7")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "396" in f and "1,532" in f and "445종" in t and "평균보다 35% 높음" in t)
    check("상세 100g당 지표(평균 396/1,532·445종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)
    # v48 기능: 100g당 정렬
    opts = page.eval_on_selector_all("#sortSel option", "e => e.map(x => x.textContent)")
    check("정렬 옵션 10개·100g당 2종", len(opts) == 10 and "100g당 칼로리 낮은 순" in opts and "100g당 나트륨 낮은 순" in opts, opts)
    page.select_option("#sortSel", "p100kcal")
    page.wait_for_timeout(400)
    first = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
    flags = page.locator("#grid .p100-flag").count()
    flag1 = page.inner_text('#grid [data-open="ottogi-chik-naengmyeon"] .p100-flag')
    check("100g당 칼로리 정렬: 첫 카드 칡냉면·칩 445·106 kcal / 100 g", first == "ottogi-chik-naengmyeon" and flags == 445 and flag1 == "106 kcal / 100 g", (first, flags, flag1))
    page.screenshot(path="/workspace/browser/v48_live_sort.png")
    page.select_option("#sortSel", "p100na")
    page.wait_for_timeout(400)
    first2 = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
    flags2 = page.locator("#grid .p100-flag").count()
    flag2 = page.inner_text('#grid [data-open="koko-curry-udon"] .p100-flag')
    check("100g당 나트륨 정렬: 첫 카드 코코이찌방야·칩 402·412 mg / 100 g", first2 == "koko-curry-udon" and flags2 == 402 and flag2 == "412 mg / 100 g", (first2, flags2, flag2))
    page.select_option("#sortSel", "default")
    page.wait_for_timeout(350)
    first3 = page.eval_on_selector("#grid [data-open]", "e => e.dataset.open")
    check("기본순 복귀 신라면·칩 0", first3 == "shin" and page.locator("#grid .p100-flag").count() == 0, first3)
    # 6개 언어: 정렬 라벨·신규 상세 한글 누출 0
    for code, (l1, l2) in SORT_LANG.items():
        set_lang(page, code)
        o = page.eval_on_selector_all("#sortSel option", "e => e.map(x => x.textContent)")
        check("%s 정렬 라벨 번역" % code, l1 in o and l2 in o)
        t = open_detail(page, "nobrand-oldestaco-birria-ramen")
        leak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner #per100'); add('#sheetInner .points'); add('#sortSel');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 신규 상세·정렬 한글 누출 0" % code, len(leak) == 0, leak)
        close_detail(page)
    set_lang(page, "ko")
    page.wait_for_timeout(200)
    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
