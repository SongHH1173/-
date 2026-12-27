# -*- coding: utf-8 -*-
"""v53 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=53 · 푸터 v53 · 702장 · 신규 13종 카드/로컬 포스터 800×800 ·
700종 돌파 배지 · 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교 줄(#p100Ctry·±% 칩·나트륨 없으면 칼로리만) ·
도감 분포 ‘국가별 100g당 평균 지표’ 패널 회귀(13개국·전체 평균 398kcal/1,554mg/490종) ·
100g당 지표 490종(평균 398kcal·1,554mg) · 6개 외언어 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-light-cupnoodle-rose", "ottogi-light-cupnoodle-jjimdak", "hanil-jinhan-sagol-tteokkalguksu",
           "maruchan-ganbare-jukensei-iriko-udon", "maruchan-ganbare-jukensei-iriko-shoyu",
           "acecook-tatelong-wakame-bancho-ninniku-shoyu", "sanyo-hotate-biyori-hotate-chowder-noodle",
           "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio",
           "nissin-cup-noodles-texas-bbq-us", "nissin-cup-noodles-lemon-pepper-wings-us",
           "maruchan-gold-spicy-creamy-chicken-us", "unipresident-dabutie-bianjiang-mayouji-tw",
           "indomie-hype-abis-nyemek-banglahdese-kari-id"]
D100 = {
    "en": ("Per-100 g country averages", "Past 700", "average"),
    "zh": ("各国每100克平均", "突破700种", "平均值相比"),
    "ja": ("国別100gあたり平均", "700種突破", "の平均と比較"),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "เกิน 700 ชนิด", "เทียบค่าเฉลี่ย"),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Vượt 700 loại", "So với trung bình"),
    "es": ("Media por 100 g por país", "Más de 700", "Frente a la media de"),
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
    resp = page.goto(BASE + "/?lang=ko&v=53live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=53 (4곳)", html.count("?v=53") >= 4, html.count("?v=53"))
    check("푸터 v53", "v53" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 702장", n == 702, n)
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
    check("신규 13종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])
    # 국가 필터
    for code, cnt in [("KR", 525), ("JP", 93), ("US", 20), ("ID", 16), ("TW", 7), ("TH", 11), ("VN", 6)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = grid_count(page)
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("ottogi-light-cupnoodle-rose", "1,680원"), ("ottogi-light-cupnoodle-jjimdak", "1,680원"),
                        ("hanil-jinhan-sagol-tteokkalguksu", "4,700원"),
                        ("maruchan-ganbare-jukensei-iriko-udon", "248엔"),
                        ("maruchan-ganbare-jukensei-iriko-shoyu", "248엔"),
                        ("acecook-tatelong-wakame-bancho-ninniku-shoyu", "298엔"),
                        ("sanyo-hotate-biyori-hotate-chowder-noodle", "288엔"),
                        ("sanyo-sapporo-ichiban-ramen-hisui-jidori-shio", "288엔"),
                        ("nissin-cup-noodles-texas-bbq-us", "$1.18"),
                        ("nissin-cup-noodles-lemon-pepper-wings-us", "$1.18"),
                        ("maruchan-gold-spicy-creamy-chicken-us", "$2.40"),
                        ("unipresident-dabutie-bianjiang-mayouji-tw", "NT$89"),
                        ("indomie-hype-abis-nyemek-banglahdese-kari-id", "Rp3,200")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "398" in f and "1,554" in f and "490종" in t and "평균보다 33% 높음" in t)
    check("상세 100g당 지표(평균 398/1,554·490종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)

    # v53 기능: 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교 줄
    t = open_detail(page, "ottogi-light-cupnoodle-rose")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("KR 국가 평균 줄(🇰🇷 한국 평균 대비·386kcal·1,351mg·-21%·+15%)",
          cbox.count() == 1 and "🇰🇷 한국 평균 대비" in ctxt and "386" in cf and "1,351" in cf and "-21%" in ctxt and "+15%" in ctxt, ctxt)
    page.screenshot(path="/workspace/browser/v53_live_detail_country.png")
    close_detail(page)
    t = open_detail(page, "maruchan-ganbare-jukensei-iriko-udon")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("JP 국가 평균 줄(🇯🇵 일본 평균 대비·425kcal·2,219mg·+4%·+5%)",
          cbox.count() == 1 and "🇯🇵 일본 평균 대비" in ctxt and "425" in cf and "2,219" in cf and "+4%" in ctxt and "+5%" in ctxt, ctxt)
    close_detail(page)
    t = open_detail(page, "nissin-cup-noodles-texas-bbq-us")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("US 국가 평균 줄(🇺🇸 미국 평균 대비·438kcal·1,591mg·+2%·-2%)",
          cbox.count() == 1 and "🇺🇸 미국 평균 대비" in ctxt and "438" in cf and "1,591" in cf and "+2%" in ctxt and "-2%" in ctxt, ctxt)
    close_detail(page)
    t = open_detail(page, "yamadai-sugomen-kyoto-fushimi-sakekasu-miso")
    cbox = page.locator("#sheetInner #p100Ctry")
    names = cbox.evaluate("e => Array.from(e.querySelectorAll('[data-cp100]')).map(x => x.getAttribute('data-cp100'))") if cbox.count() else []
    check("나트륨 미확인 제품은 국가 비교 칼로리만(JP 425kcal)", names == ["kcal"], names)
    close_detail(page)
    t = open_detail(page, "hanil-jinhan-sagol-tteokkalguksu")
    check("한일 떡칼국수 100g당·국가 평균 줄 없음",
          page.locator("#sheetInner #per100").count() == 0 and page.locator("#sheetInner #p100Ctry").count() == 0)
    close_detail(page)

    # v52 회귀: 도감 분포 카드 국가별 100g당 평균 지표 패널
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)
    page.evaluate("document.querySelector('#distTitle').scrollIntoView({block:'center'})")
    page.wait_for_timeout(200)
    tgl = page.locator('[data-distp100="1"]')
    check("국가별 100g당 평균 토글 표시", tgl.count() == 1 and page.locator("#distP100").count() == 0, tgl.count())
    tgl.click()
    page.wait_for_timeout(320)
    rows = page.locator("#distP100 [data-dp100row]")
    check("패널 열림·13개국 행", page.locator("#distP100").count() == 1 and rows.count() == 13, rows.count())
    ptxt = page.inner_text("#distP100").replace(" ", "")
    check("전체 평균 행(398kcal·1,554mg·490종)", "도감전체평균" in ptxt and "398" in ptxt and "1,554" in ptxt and "490종" in ptxt, ptxt[:110])
    row = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace(" ", "").replace("\n", "") for i in range(rows.count())}
    check("KR 행(333종·386·1,351·-3%·-13%)", "333종" in row["KR"] and "386" in row["KR"] and "1,351" in row["KR"] and "-3%" in row["KR"] and "-13%" in row["KR"], row["KR"])
    check("JP 행(84종·425·2,219·+7%·+43%)", "84종" in row["JP"] and "425" in row["JP"] and "2,219" in row["JP"] and "+7%" in row["JP"] and "+43%" in row["JP"], row["JP"])
    check("ID 행(12종·447·1,183·+12%·-24%)", "12종" in row["ID"] and "447" in row["ID"] and "1,183" in row["ID"] and "+12%" in row["ID"] and "-24%" in row["ID"], row["ID"])
    page.screenshot(path="/workspace/browser/v53_live_dist_p100.png")
    page.locator('#distP100 [data-dp100row="JP"]').click()
    page.wait_for_timeout(350)
    check("JP 행 클릭 → 일본 93종·패널 유지·행 켜짐", grid_count(page) == 93 and page.locator("#distP100").count() == 1
          and page.locator('#distP100 [data-dp100row="JP"]').get_attribute("aria-pressed") == "true", grid_count(page))
    page.click("#filterReset")
    page.wait_for_timeout(220)
    check("초기화 후 702종", grid_count(page) == 702, grid_count(page))
    page.locator('[data-distp100="1"]').click()
    page.wait_for_timeout(250)
    check("토글 닫힘", page.locator("#distP100").count() == 0)

    # 6개 외언어: 패널 제목·700 배지·국가 평균 줄 라벨·한글 누출 0
    for code, (title, badge, ctry_lbl) in D100.items():
        set_lang(page, code)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(350)
        if page.locator("#filterReset").is_visible():
            page.click("#filterReset")
            page.wait_for_timeout(200)
        if page.locator("#distP100").count() == 0:
            page.locator('[data-distp100="1"]').click()
            page.wait_for_timeout(300)
        body = page.inner_text("#distBody")
        leak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#distBody'); add('#distBadge'); add('#picker');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        ok = title in body and page.locator("#distP100 [data-dp100row]").count() == 13 and page.inner_text("#distBadge").strip() == badge and len(leak) == 0
        check("%s 패널 제목·13행·700 배지·한글 누출 0" % code, ok, (leak, page.inner_text("#distBadge")))
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(200)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(200)
        t = open_detail(page, "ottogi-light-cupnoodle-rose")
        cbox = page.locator("#sheetInner #p100Ctry")
        ctxt = cbox.inner_text() if cbox.count() else ""
        dleak = page.evaluate("""() => {
            const out = [];
            const pick = (el) => { if (el) { const m = String(el.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); } };
            pick(document.querySelector('#sheetInner .d-desc'));
            pick(document.querySelector('#sheetInner #dTitle'));
            pick(document.querySelector('#sheetInner #per100'));
            pick(document.querySelector('#sheetInner #p100Ctry'));
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 국가 평균 줄 라벨·상세 한글 누출 0" % code, ctry_lbl in ctxt and len(dleak) == 0, (ctxt[:70], dleak))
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
