# -*- coding: utf-8 -*-
"""v52 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=52 · 푸터 v52 · 689장 · 신규 13종 카드/로컬 포스터 800×800 ·
도감 분포 ‘국가별 100g당 평균 지표’ 토글 패널(13개국·전체 평균 398kcal/1,547mg/478종·±% 칩·국가 행 클릭 필터) ·
100g당 지표 478종(평균 398kcal·1,547mg) · 650종 돌파 배지 ·
6개 외언어 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["hanil-gangneung-soondubu-udon", "hanil-paju-chicken-kalguksu", "ottogi-jin-ramen-slightly-spicy-small-cup",
           "yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "yamadai-sugomen-chiba-takeoka-shoyu",
           "maruchan-zubaan-ninniku-uma-buta-shoyu", "maruka-peyoung-paella-yakisoba",
           "sugakiya-shioramen-shinka-ao-togarashi-shio",
           "maruchan-saucy-noods-sweet-cheese-us", "maruchan-saucy-noods-spicy-chicken-us",
           "indomie-hype-abis-nyemek-jogja-rendang-id", "mama-spicy-chicken-korean-sauce-th",
           "unipresident-ramendo-tokunou-tonkotsu-tw"]
D100 = {
    "en": ("Per-100 g country averages", "Past 650"),
    "zh": ("各国每100克平均", "突破650种"),
    "ja": ("国別100gあたり平均", "650種突破"),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "เกิน 650 ชนิด"),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Vượt 650 loại"),
    "es": ("Media por 100 g por país", "Más de 650"),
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
    resp = page.goto(BASE + "/?lang=ko&v=52live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=52 (4곳)", html.count("?v=52") >= 4, html.count("?v=52"))
    check("푸터 v52", "v52" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 689장", n == 689, n)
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
    check("신규 13종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])
    # 국가 필터
    for code, cnt in [("KR", 522), ("JP", 88), ("US", 17), ("ID", 15), ("TW", 6), ("TH", 11), ("VN", 6)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = grid_count(page)
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("hanil-gangneung-soondubu-udon", "4,800원"), ("hanil-paju-chicken-kalguksu", "4,800원"),
                        ("ottogi-jin-ramen-slightly-spicy-small-cup", "1,300원"),
                        ("yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "278엔"),
                        ("yamadai-sugomen-chiba-takeoka-shoyu", "278엔"),
                        ("maruchan-zubaan-ninniku-uma-buta-shoyu", "432엔"),
                        ("maruka-peyoung-paella-yakisoba", "250엔"),
                        ("sugakiya-shioramen-shinka-ao-togarashi-shio", "336엔"),
                        ("maruchan-saucy-noods-sweet-cheese-us", "$1.99"),
                        ("maruchan-saucy-noods-spicy-chicken-us", "$1.99"),
                        ("indomie-hype-abis-nyemek-jogja-rendang-id", "Rp3,500"),
                        ("mama-spicy-chicken-korean-sauce-th", "฿7"),
                        ("unipresident-ramendo-tokunou-tonkotsu-tw", "NT$49")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "398" in f and "1,547" in f and "478종" in t and "평균보다 33% 높음" in t)
    check("상세 100g당 지표(평균 398/1,547·478종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)

    # v52 기능: 도감 분포 카드 국가별 100g당 평균 지표 패널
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
    check("전체 평균 행(398kcal·1,547mg·478종)", "도감전체평균" in ptxt and "398" in ptxt and "1,547" in ptxt and "478종" in ptxt, ptxt[:110])
    row = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace(" ", "").replace("\n", "") for i in range(rows.count())}
    check("KR 행(331종·386·1,351·-3%·-13%)", "331종" in row["KR"] and "386" in row["KR"] and "1,351" in row["KR"] and "-3%" in row["KR"] and "-13%" in row["KR"], row["KR"])
    check("JP 행(79종·426·2,207·+7%·+43%)", "79종" in row["JP"] and "426" in row["JP"] and "2,207" in row["JP"] and "+7%" in row["JP"] and "+43%" in row["JP"], row["JP"])
    check("ID 행(11종·444·1,175·+12%·-24%)", "11종" in row["ID"] and "444" in row["ID"] and "1,175" in row["ID"] and "+12%" in row["ID"] and "-24%" in row["ID"], row["ID"])
    page.screenshot(path="/workspace/browser/v52_live_dist_p100.png")
    page.locator('#distP100 [data-dp100row="JP"]').click()
    page.wait_for_timeout(350)
    check("JP 행 클릭 → 일본 88종·패널 유지·행 켜짐", grid_count(page) == 88 and page.locator("#distP100").count() == 1
          and page.locator('#distP100 [data-dp100row="JP"]').get_attribute("aria-pressed") == "true", grid_count(page))
    page.click("#filterReset")
    page.wait_for_timeout(220)
    check("초기화 후 689종", grid_count(page) == 689, grid_count(page))
    page.locator('[data-distp100="1"]').click()
    page.wait_for_timeout(250)
    check("토글 닫힘", page.locator("#distP100").count() == 0)

    # 6개 외언어: 패널 제목·650 배지·한글 누출 0
    for code, (title, badge) in D100.items():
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
        check("%s 패널 제목·13행·650 배지·한글 누출 0" % code, ok, (leak, page.inner_text("#distBadge")))
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(200)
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
