# -*- coding: utf-8 -*-
"""v56 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=56 · 푸터 v56 · 740장 · 신규 12종 카드/로컬 포스터 800×800 · 700종 돌파 배지 ·
‘나만의 TOP 5’ 100g당 평균 지표 요약 줄(#t5P100: 복합 418kcal(+5%)·1,256mg(-20%) / 칼로리만 335kcal(-16%) / 0종 숨김 / 6개 외언어) ·
v55 뽑기 배지 · v54 도감 요약 줄 · v53 국가 평균 줄 · v52 국가별 100g당 평균 패널 회귀 · 한글 누출 0 ·
깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["cu-cheatkey-myeolchi-kalguksu", "seven-select-squid-alive-bokkeum-myeon", "gs25-teumsae-bigim-myeon",
           "seven-premium-tomita-buta-mazesoba", "seven-premium-sumire-allstars-miso",
           "seven-premium-ninniku-shoyu-mazesoba", "maruchan-tanakashoten-karaoni-tonkotsu",
           "nongshim-bowl-noodle-chipotle-shrimp-us", "nongshim-bowl-noodle-spicy-cheese-us",
           "weilih-cup-noodle-stewed-beef-tw", "vedan-suiyuan-mala-milk-hotpot-noodle-tw",
           "weilih-cup-noodle-hot-sour-shrimp-tw"]
T5LBL = {
    "en": ("TOP 5 per-100 g avg", "of your TOP 5 with per-100 g data"),
    "zh": ("TOP 5 每100克平均", "TOP 5 中有每100克数据的"),
    "ja": ("TOP 5 100gあたり平均", "TOP 5のうち100gデータのある"),
    "th": ("เฉลี่ยต่อ 100 กรัมของ TOP 5", "รายการใน TOP 5 ที่มีข้อมูลต่อ 100 กรัม"),
    "vi": ("Trung bình trên 100 g của TOP 5", "món trong TOP 5 có dữ liệu mỗi 100 g"),
    "es": ("Promedio por 100 g de tu TOP 5", "de tu TOP 5 con datos por 100 g"),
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


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    page.on("dialog", lambda d: d.accept())
    resp = page.goto(BASE + "/?lang=ko&v=56live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=56 (4곳)", html.count("?v=56") >= 4, html.count("?v=56"))
    check("푸터 v56", "v56" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 740장", n == 740, n)
    check("분포 배지 700종 돌파", page.inner_text("#distBadge").strip() == "700종 돌파", page.inner_text("#distBadge"))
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

    # ---- v56 신규 기능: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 ----
    def t5_clear():
        page.click('[data-tab="top5"]')
        page.wait_for_timeout(320)
        if page.locator("#t5Clear").count() and page.locator("#t5Clear").is_visible() and page.locator("#t5Clear").is_enabled():
            page.click("#t5Clear")
            page.wait_for_timeout(260)
    def t5_add(rid):
        if not page.locator("#t5Picker").is_visible():
            page.click("#t5Add")
            page.wait_for_timeout(320)
        btn = page.locator('#t5Picker [data-t5pick="%s"]' % rid)
        btn.scroll_into_view_if_needed()
        btn.click()
        page.wait_for_timeout(240)
    def t5_close():
        if page.locator("#t5PickClose").count() and page.locator("#t5PickClose").is_visible():
            page.click("#t5PickClose")
            page.wait_for_timeout(220)
    def t5_txt():
        return page.inner_text("#t5P100").replace("\n", " ").strip()

    t5_clear()
    t5_close()
    check("TOP5 빈 상태: #t5P100 숨김", (not page.locator("#t5P100").is_visible()) and page.inner_text("#t5P100").strip() == "")
    t5_add("seven-select-squid-alive-bokkeum-myeon")
    t5_add("gs25-teumsae-bigim-myeon")
    t5_close()
    t = t5_txt()
    tf = t.replace(" ", "")
    check("TOP5 복합: 418kcal(+5%)·1,256mg(-20%)·2종 기준", page.locator("#t5P100").is_visible() and "TOP 5 100g당 평균" in t and "418kcal" in tf and "+5%" in t and "1,256mg" in tf and "-20%" in t and "TOP 5 중 100g당 지표 2종 기준" in t, t)
    check("TOP5 복합: Δ 칩 up/down", page.locator("#t5P100 .dp100-d.up").count() == 1 and page.locator("#t5P100 .dp100-d.down").count() == 1)
    page.screenshot(path="/workspace/browser/v56_live_top5_p100.png")
    t5_clear()
    t5_add("mishi-eolkeun-cup")
    t5_add("mishi-dambak-cup")
    t5_close()
    t = t5_txt()
    check("TOP5 칼로리만: 335kcal(-16%)·mg 없음", page.locator("#t5P100").is_visible() and "335kcal" in t.replace(" ", "") and "-16%" in t and "mg" not in t and page.locator('#t5P100 [data-t5p100="na"]').count() == 0, t)
    t5_clear()
    t5_add("cu-cheatkey-myeolchi-kalguksu")
    t5_add("seven-premium-tomita-buta-mazesoba")
    t5_close()
    check("TOP5 지표 0종: #t5P100 숨김", (not page.locator("#t5P100").is_visible()) and page.inner_text("#t5P100").strip() == "")
    t5_clear()
    t5_add("seven-select-squid-alive-bokkeum-myeon")
    t5_add("gs25-teumsae-bigim-myeon")
    t5_close()
    for code, (lbl, base_lbl) in T5LBL.items():
        set_lang(page, code)
        page.click('[data-tab="top5"]')
        page.wait_for_timeout(380)
        lt = t5_txt()
        import re as _re
        leak = _re.findall(r'[\uac00-\ud7a3]+', lt)
        check("%s TOP5 요약 줄 라벨·기준·한글 누출 0" % code, lbl in lt and base_lbl in lt and "+5%" in lt and "-20%" in lt and not leak, (lt[:120], leak[:3]))
        set_lang(page, "ko")
        page.wait_for_timeout(150)
    t5_clear()
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)

    # ---- v55 회귀: 뽑기 100g당 배지 ----
    res = page.evaluate("""() => {
        for (let i = 0; i < 160; i++) {
            document.querySelector('#pkRoll').click();
            const card = document.querySelector('#pkP100');
            if (card && card.querySelector('[data-pk100="na"]')) return card.innerText.replace(/\\s+/g, ' ').trim();
        }
        return null;
    }""")
    check("v55 회귀: 뽑기 100g당 배지 표시", bool(res) and "100g당" in res and "kcal" in res and "mg" in res and "%" in res, (res or "")[:90])

    # ---- v54 회귀: 도감 요약 줄 ----
    page.click('#countryChips [data-country="KR"]')
    page.wait_for_timeout(320)
    st = page.inner_text("#listSum").replace("\n", " ")
    sf = st.replace(" ", "")
    check("v54 회귀: KR 요약 줄(현재 534종·384kcal·1,345mg·-4%/-14%·341종 기준)",
          page.locator("#listSum").is_visible() and "현재 534종" in st and "384kcal" in sf and "1,345mg" in sf and "-4%" in st and "-14%" in st and "100g당 지표 341종 기준" in st, st)
    page.click("#filterReset")
    page.wait_for_timeout(220)
    page.fill("#q", "Jif")
    page.wait_for_timeout(320)
    st = page.inner_text("#listSum").replace("\n", " ")
    sf = st.replace(" ", "")
    check("v54 회귀: Jif 요약 줄(440kcal·1,334mg·+11%/-15%)", "현재 2종" in st and "440kcal" in sf and "1,334mg" in sf and "+11%" in st and "-15%" in st, st)
    page.click("#qClear")
    page.wait_for_timeout(250)

    # 국가 필터
    for code, cnt in [("KR", 534), ("JP", 107), ("US", 25), ("TW", 13), ("TH", 13), ("ID", 18), ("VN", 6), ("PH", 4)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = grid_count(page)
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세(가격·영양)
    for rid, needle in [("cu-cheatkey-myeolchi-kalguksu", "2,100원"),
                        ("seven-select-squid-alive-bokkeum-myeon", "1,900원"),
                        ("gs25-teumsae-bigim-myeon", "16,800원"),
                        ("seven-premium-tomita-buta-mazesoba", "268엔"),
                        ("seven-premium-sumire-allstars-miso", "600엔"),
                        ("seven-premium-ninniku-shoyu-mazesoba", "248엔"),
                        ("maruchan-tanakashoten-karaoni-tonkotsu", "248엔"),
                        ("nongshim-bowl-noodle-chipotle-shrimp-us", "$1.99"),
                        ("nongshim-bowl-noodle-spicy-cheese-us", "$1.99"),
                        ("weilih-cup-noodle-stewed-beef-tw", "NT$20"),
                        ("vedan-suiyuan-mala-milk-hotpot-noodle-tw", "NT$39"),
                        ("weilih-cup-noodle-hot-sour-shrimp-tw", "NT$20")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle.replace(" ", "") in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    check("상세 100g당 지표(평균 398/1,566·518종)", "355" in f and "2,063" in f and "398" in f and "1,566" in f and "518종" in t and "평균보다 32% 높음" in t, t[-180:].replace("\n", " "))
    close_detail(page)

    # v53 회귀: 같은 국가 평균 대비 줄
    for rid, needles in [("ottogi-light-cupnoodle-rose", ["🇰🇷 한국 평균 대비", "384", "1,345", "-21%", "+15%"]),
                         ("maruchan-ganbare-jukensei-iriko-udon", ["🇯🇵 일본 평균 대비", "424", "2,208", "+4%", "+5%"]),
                         ("nissin-cup-noodles-texas-bbq-us", ["🇺🇸 미국 평균 대비", "437", "1,598", "+2%", "-3%"])]:
        t = open_detail(page, rid)
        cbox = page.locator("#sheetInner #p100Ctry")
        ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
        cf = ctxt.replace(" ", "")
        check("v53 회귀: %s 국가 평균 줄 %s" % (rid, needles[0]), cbox.count() == 1 and all(n.replace(" ", "") in cf for n in needles), ctxt)
        close_detail(page)

    # v52 회귀: 국가별 100g당 평균 지표 패널
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)
    page.evaluate("document.querySelector('#distTitle').scrollIntoView({block:'center'})")
    page.wait_for_timeout(200)
    page.locator('[data-distp100="1"]').click()
    page.wait_for_timeout(320)
    rows = page.locator("#distP100 [data-dp100row]")
    check("v52 회귀: 패널 열림·13개국 행", page.locator("#distP100").count() == 1 and rows.count() == 13, rows.count())
    ptxt = page.inner_text("#distP100").replace(" ", "")
    check("v52 회귀: 전체 평균 행(398kcal·1,566mg·518종)", "도감전체평균" in ptxt and "398" in ptxt and "1,566" in ptxt and "518종" in ptxt, ptxt[:110])
    row = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace(" ", "").replace("\n", "") for i in range(rows.count())}
    check("v52 회귀: KR 행(341종·384·1,345·-4%·-14%)", "341종" in row["KR"] and "384" in row["KR"] and "1,345" in row["KR"] and "-4%" in row["KR"] and "-14%" in row["KR"], row["KR"])
    check("v52 회귀: JP 행(95종·424·2,208·+7%·+41%)", "95종" in row["JP"] and "424" in row["JP"] and "2,208" in row["JP"] and "+7%" in row["JP"] and "+41%" in row["JP"], row["JP"])
    check("v52 회귀: US 행(24종·437·1,598·+10%·+2%)", "24종" in row["US"] and "437" in row["US"] and "1,598" in row["US"] and "+10%" in row["US"] and "+2%" in row["US"], row["US"])
    page.screenshot(path="/workspace/browser/v56_live_dist_p100.png")
    page.locator('#distP100 [data-dp100row="JP"]').click()
    page.wait_for_timeout(350)
    check("v52 회귀: JP 행 클릭 → 일본 107종", grid_count(page) == 107, grid_count(page))
    page.click("#filterReset")
    page.wait_for_timeout(220)
    check("v52 회귀: 초기화 후 740종", grid_count(page) == 740, grid_count(page))
    page.locator('[data-distp100="1"]').click()
    page.wait_for_timeout(250)

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
