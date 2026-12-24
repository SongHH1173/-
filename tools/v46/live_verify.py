# -*- coding: utf-8 -*-
"""v46 라이브 실측 — https://ten-gilt-86.vercel.app"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["cu-miseong-haejang-pollock", "cu-miseong-haejang-eomuk", "seven-premium-hakata-motsunabe-ramen",
           "nissin-mao-daimaou-miso", "myojo-megami-sapporo-black-shoyu", "sanyo-goma-mania-tantanmen",
           "nissin-cupnoodles-spicy-birria-beef-us", "nissin-cupnoodles-spicy-jalapeno-chicken-us",
           "nissin-geki-kimcheese-in", "nissin-geki-truffcarbo-in",
           "luckyme-pancit-canton-original-barbecue", "luckyme-pancit-canton-extra-hot-chili-cheese"]
P100_LANG = {
    "en": ("Per 100 g", "Dex average"), "zh": ("每100克对比", "图鉴平均"), "ja": ("100gあたり比較", "図鑑平均"),
    "th": ("เปรียบเทียบต่อ 100 กรัม", "ค่าเฉลี่ยในสารบัญ"),
    "vi": ("So sánh mỗi 100 g", "Trung bình trong danh mục"), "es": ("Por 100 g", "Media del catálogo"),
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


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    resp = page.goto(BASE + "/?lang=ko&v=46live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=46 (4곳)", html.count("?v=46") >= 4, html.count("?v=46"))
    check("푸터 v46", "v46" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 615장", n == 615, n)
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
    # 100g당 지표 동작
    page.evaluate("""() => { document.querySelector('#grid [data-open="nissin-mao-daimaou-miso"]').click(); }""")
    page.wait_for_timeout(350)
    t = page.inner_text("#sheetInner")
    f = t.replace(" ", "")
    ok = page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f and "평균보다 10% 낮음" in t and "423종" in t
    check("상세 100g당 비교 지표 동작(355kcal·2,063mg·평균 395/1,514)", ok, t[-220:].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    page.evaluate("""() => { document.querySelector('#grid [data-open="cu-miseong-haejang-pollock"]').click(); }""")
    page.wait_for_timeout(300)
    check("미공개 항목(국내 해장한컵) 100g 지표 없음", page.locator("#sheetInner #per100").count() == 0)
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    # 6개 언어 한글 누출 0
    for code, (lab1, lab2) in P100_LANG.items():
        set_lang(page, code)
        page.evaluate("""() => { document.querySelector('#grid [data-open="nissin-mao-daimaou-miso"]').click(); }""")
        page.wait_for_timeout(300)
        seg = page.inner_text("#sheetInner #per100") if page.locator("#sheetInner #per100").count() else ""
        leak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#sheetInner #per100'); add('#sheetInner .d-flag');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 100g 지표 라벨·한글 누출 0" % code, lab1 in seg and lab2 in seg and len(leak) == 0, "%s | %s" % (seg.replace("\n", " ")[:80], leak))
        page.click("#sheetInner .d-close")
        page.wait_for_timeout(120)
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
