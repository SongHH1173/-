# -*- coding: utf-8 -*-
"""v47 라이브 실측 — https://ten-gilt-86.vercel.app"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["nongshim-kaguri-bag", "ottogi-snackmyeon-bigcup", "acecook-wakame-ramen-goma-shoyu",
           "sanyo-cupstar-miso", "nissin-donbei-tempura-soba-east", "sanyo-cupstar-curry-udon",
           "nissin-cupnoodles-protein-hot-spicy-chicken-us", "nissin-cupnoodles-vampire-noodles-us",
           "indomie-goreng-cabe-ijo", "maggi-korean-bbq-chicken-in",
           "mama-cup-creamy-tom-yum-kung", "unipresident-laiyike-shrimp-fishcake"]
P100_LANG = {
    "en": ("Per 100 g", "Dex average"), "zh": ("每100克对比", "图鉴平均"), "ja": ("100gあたり比較", "図鑑平均"),
    "th": ("เปรียบเทียบต่อ 100 กรัม", "ค่าเฉลี่ยในสารบัญ"),
    "vi": ("So sánh mỗi 100 g", "Trung bình trong danh mục"), "es": ("Por 100 g", "Media del catálogo"),
}
CUR_LANG = {
    "en": "In local currency", "zh": "按当地货币标示", "ja": "現地通貨表示",
    "th": "แสดงเป็นสกุลเงินท้องถิ่น", "vi": "Hiển thị theo tiền tệ địa phương", "es": "En moneda local",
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


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    resp = page.goto(BASE + "/?lang=ko&v=47live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=47 (4곳)", html.count("?v=47") >= 4, html.count("?v=47"))
    check("푸터 v47", "v47" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 627장", n == 627, n)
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
    # v47 통화 표시
    t = open_detail(page, "sanyo-kuzefuku-wafu-curry-udon")
    check("기존 일본 엔화 항목 248엔 표시(248원 아님)·현지 통화 기준", "248엔" in t and "248원" not in t and "현지 통화 기준" in t, t[:120].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    t = open_detail(page, "indomie-migoreng")
    check("한국에서 파는 인도미 미고랭 696원 유지", "696원" in t and "Rp" not in t, t[:100].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    t = open_detail(page, "nissin-cupnoodles-protein-hot-spicy-chicken-us")
    f = t.replace(" ", "")
    check("신규 미국 프로틴 컵: $1.33·320kcal·1,520mg", "🇺🇸 미국" in t and "320kcal" in f and "1,520" in f and "$1.33" in f and "현지 통화 기준" in t, t[:140].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    t = open_detail(page, "indomie-goreng-cabe-ijo")
    f = t.replace(" ", "")
    check("신규 인도미 카베 이조: Rp 3,560·410kcal·830mg", "🇮🇩 인도네시아" in t and "410kcal" in f and "830" in f and "Rp3,560" in f, t[:140].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    # 가격대 필터: 엔화 항목 제외
    page.click('#priceBandChips [data-pband="low"]')
    page.wait_for_timeout(350)
    low_n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    low_html = page.inner_html("#grid")
    check("가격대 저가 86종·엔화 항목 제외·인도미 포함",
          low_n == 86 and 'data-open="sanyo-kuzefuku-wafu-curry-udon"' not in low_html and 'data-open="indomie-migoreng"' in low_html,
          low_n)
    page.click('#priceBandChips [data-pband="all"]')
    page.wait_for_timeout(250)
    # 100g당 지표 동작
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "평균보다 10% 낮음" in t and "평균보다 35% 높음" in t and "396" in f and "1,526" in f and "435종" in t)
    check("상세 100g당 비교 지표 동작(355kcal·2,063mg·평균 396/1,526·435종)", ok, t[-220:].replace("\n", " "))
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)
    # 6개 언어 한글 누출 0 + 통화 라벨
    for code, (lab1, lab2) in P100_LANG.items():
        set_lang(page, code)
        t = open_detail(page, "nissin-mao-daimaou-miso")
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
        open_detail(page, "sanyo-kuzefuku-wafu-curry-udon")
        cur_seg = page.inner_text("#sheetInner .price-card")
        check("%s 통화 표시 라벨·¥248" % code, CUR_LANG[code] in cur_seg and "¥248" in cur_seg and "248원" not in cur_seg, cur_seg.replace("\n", " ")[:80])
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
