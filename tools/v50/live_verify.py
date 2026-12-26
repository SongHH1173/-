# -*- coding: utf-8 -*-
"""v50 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=50 · 푸터 v50 · 663장 · 신규 12종 카드/로컬 포스터 800×800 ·
‘오늘 뭐 먹지?’ 100g당 저칼로리(79종)·저나트륨(129종) 토글(함께 43종, 카드 100g당 수치) ·
650종 돌파 배지 · 6개 외언어 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-cupnoodle-tomyum-rice-noodle", "cu-heyroo-ramyeon-deuktem",
           "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "myojo-wakashachiya-koku-uma-curry-udon",
           "acecook-konshin-ippin-tokusei-wantan-miso-oomori", "maruchan-qtta-kankoku-rose-cream",
           "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka",
           "nongshim-kpdh-shin-ramyun-zoey-us", "nongshim-kpdh-zoey-burger-hero-us",
           "cj-ohya-mi-goreng-creamy-pedas-id", "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id",
           "taiwan-ttl-guai-five-spice-teppan-dry-noodle"]
PK_LBL = {
    "en": ("Low kcal per 100 g", "Low sodium per 100 g", "Past 650"),
    "zh": ("每100克低热量", "每100克低钠", "突破650种"),
    "ja": ("100gあたり低カロリー", "100gあたり低ナトリウム", "650種突破"),
    "th": ("แคลอรีต่ำต่อ 100 กรัม", "โซเดียมต่ำต่อ 100 กรัม", "เกิน 650 ชนิด"),
    "vi": ("Ít calo trên 100 g", "Ít natri trên 100 g", "Vượt 650 loại"),
    "es": ("Bajo en calorías por 100 g", "Bajo en sodio por 100 g", "Más de 650"),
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
    resp = page.goto(BASE + "/?lang=ko&v=50live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=50 (4곳)", html.count("?v=50") >= 4, html.count("?v=50"))
    check("푸터 v50", "v50" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 663장", n == 663, n)
    check("분포 배지 650종 돌파", page.inner_text("#distBadge").strip() == "650종 돌파", page.inner_text("#distBadge"))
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
    for code, cnt in [("KR", 516), ("JP", 78), ("US", 13), ("ID", 12), ("TW", 5), ("TH", 10)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("ottogi-cupnoodle-tomyum-rice-noodle", "1,580원"), ("cu-heyroo-ramyeon-deuktem", "480원"),
                        ("nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "348엔"), ("myojo-wakashachiya-koku-uma-curry-udon", "358엔"),
                        ("acecook-konshin-ippin-tokusei-wantan-miso-oomori", "308엔"), ("maruchan-qtta-kankoku-rose-cream", "236엔"),
                        ("maruchan-shinjun-ya-honjo-kinjiki-tori-chuka", "298엔"),
                        ("nongshim-kpdh-shin-ramyun-zoey-us", "$1.68"), ("nongshim-kpdh-zoey-burger-hero-us", "$3.49"),
                        ("cj-ohya-mi-goreng-creamy-pedas-id", "Rp5,700"), ("cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id", "Rp4,800"),
                        ("taiwan-ttl-guai-five-spice-teppan-dry-noodle", "NT$49")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "398" in f and "1,544" in f and "461종" in t and "평균보다 34% 높음" in t)
    check("상세 100g당 지표(평균 398/1,544·461종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)
    # v50 기능: 100g당 저칼로리·저나트륨 뽑기 토글
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)
    base_pool = page.inner_text("#picker .pk-pool")
    check("뽑기 풀 663종", "663" in base_pool, base_pool)
    page.locator('[data-pktoggle="p100kcal"]').click()
    page.wait_for_timeout(250)
    k_pool = page.inner_text("#picker .pk-pool")
    check("100g당 저칼로리 풀 79종", "79" in k_pool, k_pool)
    check("저칼로리 토글 aria-pressed", page.get_attribute('[data-pktoggle="p100kcal"]', "aria-pressed") == "true")
    page.locator('[data-pktoggle="p100na"]').click()
    page.wait_for_timeout(250)
    both_pool = page.inner_text("#picker .pk-pool")
    check("두 토글 함께 43종", "43" in both_pool, both_pool)
    page.click("#pkRoll")
    page.wait_for_timeout(300)
    pk_txt = page.inner_text("#picker")
    check("뽑힌 카드 100g당 수치 표시", "kcal / 100 g" in pk_txt and "mg / 100 g" in pk_txt, pk_txt[:120].replace("\n", " "))
    page.screenshot(path="/workspace/browser/v50_live_picker.png")
    page.locator('[data-pktoggle="p100kcal"]').click()
    page.wait_for_timeout(200)
    check("저나트륨만 풀 129종", "129" in page.inner_text("#picker .pk-pool"), page.inner_text("#picker .pk-pool"))
    page.locator('[data-pktoggle="p100na"]').click()
    page.wait_for_timeout(200)
    check("토글 해제 풀 복귀", page.inner_text("#picker .pk-pool") == base_pool, page.inner_text("#picker .pk-pool"))
    # 6개 외언어: 토글 라벨·650 배지·신규 상세 한글 누출 0
    for code, (l1, l2, badge) in PK_LBL.items():
        set_lang(page, code)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(300)
        pt = page.inner_text("#picker")
        leak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#picker'); add('#distBadge');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        ok = l1 in pt and l2 in pt and page.inner_text("#distBadge").strip() == badge and len(leak) == 0
        check("%s 토글 라벨·650 배지·한글 누출 0" % code, ok, (leak, page.inner_text("#distBadge")))
        if code in ("ja", "es"):
            page.screenshot(path="/workspace/browser/v50_live_picker_%s.png" % code)
        t = open_detail(page, "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu")
        dleak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner #per100'); add('#sheetInner .points');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 신규 상세 한글 누출 0" % code, len(dleak) == 0 and "735" in t, dleak)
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
