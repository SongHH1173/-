# -*- coding: utf-8 -*-
"""v49 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=49 · 푸터 v49 · 651장 · 신규 12종 카드/로컬 포스터 800×800 ·
2종 비교 모달 100g당 칼로리·나트륨 행(우세 표시·합계·기준 안내) · 6개 언어 한글 누출 0 ·
깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup",
           "nissin-isekai-seafood-gohandesuyo", "nissin-isekai-curry-karamucho",
           "acecook-jut-wonton-malatang", "myojo-ippei-stamina-kimchi", "acecook-mengaumai-miso-oomori",
           "nissin-bold-tokyo-dan-dan-us", "nissin-bold-tokyo-tonkotsu-us", "nissin-bold-tokyo-spicy-miso-us",
           "nissin-sg-yokohama-tonkotsu", "nissin-th-hot-chili-carbonara"]
CMP_LBL = {
    "en": ("Calories per 100 g", "Sodium per 100 g", "the per-100 g rows adjust for weight"),
    "zh": ("每100克热量", "每100克钠", "每100克指标已按重量换算"),
    "ja": ("100gあたりカロリー", "100gあたりナトリウム", "100gあたり指標は重量をそろえた値"),
    "th": ("แคลอรีต่อ 100 กรัม", "โซเดียมต่อ 100 กรัม", "ต่อ 100 กรัมปรับตามน้ำหนักแล้ว"),
    "vi": ("Calo mỗi 100 g", "Natri mỗi 100 g", "trên 100 g đã quy về cùng khối lượng"),
    "es": ("Calorías por 100 g", "Sodio por 100 g", "las filas por 100 g ajustan por peso"),
}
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


def clear_compare(page):
    page.evaluate("""() => { const t = document.querySelector('.cmp-tray'); const c = t && t.querySelector('[data-cmpclear]'); if (c) c.click(); }""")
    page.wait_for_timeout(150)


def add_compare(page, ids):
    clear_compare(page)
    for rid in ids:
        page.evaluate("""(id) => { const b = document.querySelector('#grid [data-cmp="' + id + '"]'); if (b && !b.classList.contains('on')) b.click(); }""", rid)
        page.wait_for_timeout(150)


def open_compare_modal(page):
    page.click(".cmp-tray [data-cmpopen]")
    page.wait_for_timeout(400)
    return page.inner_text("#cmpModal")


def close_compare_modal(page):
    page.evaluate("""() => { const c = document.querySelector('#cmpModal [data-cmpclose]'); if (c) c.click(); }""")
    page.wait_for_timeout(150)


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    resp = page.goto(BASE + "/?lang=ko&v=49live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=49 (4곳)", html.count("?v=49") >= 4, html.count("?v=49"))
    check("푸터 v49", "v49" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 651장", n == 651, n)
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
    for code, cnt in [("JP", 73), ("US", 11), ("TH", 10), ("SG", 4)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("ottogi-sesame-christmas-bowl", "1,580원"), ("ottogi-sesame-christmas-cup", "1,280원"),
                        ("nissin-isekai-seafood-gohandesuyo", "259엔"), ("nissin-isekai-curry-karamucho", "259엔"),
                        ("acecook-jut-wonton-malatang", "255엔"), ("myojo-ippei-stamina-kimchi", "252엔"),
                        ("acecook-mengaumai-miso-oomori", "271엔"),
                        ("nissin-bold-tokyo-dan-dan-us", "$1.6"), ("nissin-bold-tokyo-tonkotsu-us", "$1.6"),
                        ("nissin-bold-tokyo-spicy-miso-us", "$1.6"), ("nissin-sg-yokohama-tonkotsu", "S$1.49"),
                        ("nissin-th-hot-chili-carbonara", "฿10")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "398" in f and "1,543" in f and "457종" in t and "평균보다 34% 높음" in t)
    check("상세 100g당 지표(평균 398/1,543·457종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)
    # v49 기능: 2종 비교 모달 100g당 지표 행
    add_compare(page, ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"])
    mt = open_compare_modal(page)
    mf = mt.replace(" ", "")
    rows = page.locator("#cmpModal .cmp-p100-row").count()
    check("비교 모달 100g당 행 2개(cmp-p100-row)", rows == 2, rows)
    check("비교 모달 100g당 행 라벨", "100g당 칼로리" in mt and "100g당 나트륨" in mt, mt[:200].replace("\n", " "))
    check("비교 모달 100g당 값(468/438·1,436/2,015)",
          "468kcal/100g" in mf and "438kcal/100g" in mf and "1,436mg/100g" in mf and "2,015mg/100g" in mf, "")
    better = page.evaluate("""() => {
        const out = {};
        document.querySelectorAll('#cmpModal .cmp-p100-row').forEach(tr => {
            const th = tr.querySelector('th').innerText;
            out[th] = Array.from(tr.querySelectorAll('td')).map(td => td.className.indexOf('cmp-better') >= 0);
        });
        return out;
    }""")
    check("100g당 칼로리 행: 컵 우세", better.get("100g당 칼로리") == [False, True], better.get("100g당 칼로리"))
    check("100g당 나트륨 행: 용기 우세", better.get("100g당 나트륨") == [True, False], better.get("100g당 나트륨"))
    check("우세 합계 반영(A 2 · B 4)", "우세 항목 A 2 · B 4" in mt, [l for l in mt.split("\n") if "우세 항목" in l][:1])
    check("기준 안내 100g당 문구", "100g당 지표는 중량을 맞춘 값이에요" in mt, "")
    page.screenshot(path="/workspace/browser/v49_live_compare.png")
    close_compare_modal(page)
    clear_compare(page)
    # 6개 언어: 비교 모달 라벨·안내 + 신규 상세 + 정렬 라벨, 한글 누출 0
    for code, (l1, l2, hint) in CMP_LBL.items():
        set_lang(page, code)
        add_compare(page, ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"])
        mt = open_compare_modal(page)
        leak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#cmpModal');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 비교 모달 라벨·안내·한글 누출 0" % code, l1 in mt and l2 in mt and hint in mt and len(leak) == 0, (leak, mt[:100].replace("\n", " ")))
        if code in ("ja", "es"):
            page.screenshot(path="/workspace/browser/v49_live_compare_%s.png" % code)
        close_compare_modal(page)
        clear_compare(page)
        o = page.eval_on_selector_all("#sortSel option", "e => e.map(x => x.textContent)")
        check("%s 정렬 라벨 번역" % code, SORT_LANG[code][0] in o and SORT_LANG[code][1] in o)
        t = open_detail(page, "nissin-bold-tokyo-dan-dan-us")
        dleak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner #per100'); add('#sheetInner .points'); add('#sortSel');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 신규 상세·정렬 한글 누출 0" % code, len(dleak) == 0 and "560" in t, dleak)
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
