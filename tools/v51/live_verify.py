# -*- coding: utf-8 -*-
"""v51 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=51 · 푸터 v51 · 676장 · 신규 13종 카드/로컬 포스터 800×800 ·
내 수집 통계 요약 모달 100g당 평균 지표(459kcal·1,327mg, 도감 평균 398·1,546 대비 증감, 복사 텍스트) ·
100g당 지표 468종(평균 398kcal·1,546mg) · ‘오늘 뭐 먹지?’ 100g당 저칼로리(79종)·저나트륨(130종) 토글(함께 43종) ·
650종 돌파 배지 · 6개 외언어 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-deep-carbonara-jin-jjamppong", "samyang-maepteng-cool-spicy-bibim-kimchi",
           "ottogi-jin-ramen-slightly-spicy-big-cup",
           "acecook-otoriyose-nippon-hanasaki-crab-shoyu", "acecook-otoriyose-nippon-ise-ebi-miso",
           "acecook-otoriyose-nippon-oma-tuna-shio", "acecook-supercup-1-5-shibire-tantanmen",
           "myojo-ippei-chan-omori-kohaku-mayo",
           "nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "nissin-cup-noodles-wings-garlic-parmesan-us",
           "mie-sedaap-cup-goreng-pedas-dinamit-id", "cj-ohya-mi-kuah-ayam-bawang-id",
           "haohao-premium-mi-tron-sa-te-tom-tac-vn"]
PK_LBL = {
    "en": ("Low kcal per 100 g", "Low sodium per 100 g", "Past 650", "Your per-100 g average"),
    "zh": ("每100克低热量", "每100克低钠", "突破650种", "吃过的每100克平均"),
    "ja": ("100gあたり低カロリー", "100gあたり低ナトリウム", "650種突破", "食べた100gあたり平均"),
    "th": ("แคลอรีต่ำต่อ 100 กรัม", "โซเดียมต่ำต่อ 100 กรัม", "เกิน 650 ชนิด", "ค่าเฉลี่ยต่อ 100 กรัมที่เคยกิน"),
    "vi": ("Ít calo trên 100 g", "Ít natri trên 100 g", "Vượt 650 loại", "Trung bình mỗi 100 g đã ăn"),
    "es": ("Bajo en calorías por 100 g", "Bajo en sodio por 100 g", "Más de 650", "Media por 100 g de lo probado"),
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


def stats_text(page):
    return page.evaluate("""() => { const m = document.getElementById('statsModal'); const p = m && m.querySelector('#statsP100'); return p ? String(p.innerText || '') : ''; }""")


def stats_html(page):
    return page.evaluate("""() => { const m = document.getElementById('statsModal'); return m ? String(m.querySelector('.stats-card').innerHTML) : ''; }""")


def stats_share(page):
    return page.evaluate("""() => { const t = document.getElementById('statsShare'); return t ? String(t.value || '') : ''; }""")


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    resp = page.goto(BASE + "/?lang=ko&v=51live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=51 (4곳)", html.count("?v=51") >= 4, html.count("?v=51"))
    check("푸터 v51", "v51" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    check("도감 676장", n == 676, n)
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
    for code, cnt in [("KR", 519), ("JP", 83), ("US", 15), ("ID", 14), ("TW", 5), ("TH", 10), ("VN", 6)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세
    for rid, needle in [("ottogi-deep-carbonara-jin-jjamppong", "2,000원"), ("samyang-maepteng-cool-spicy-bibim-kimchi", "1,400원"),
                        ("ottogi-jin-ramen-slightly-spicy-big-cup", "1,600원"),
                        ("acecook-otoriyose-nippon-hanasaki-crab-shoyu", "255엔"), ("acecook-otoriyose-nippon-ise-ebi-miso", "255엔"),
                        ("acecook-otoriyose-nippon-oma-tuna-shio", "255엔"), ("acecook-supercup-1-5-shibire-tantanmen", "298엔"),
                        ("myojo-ippei-chan-omori-kohaku-mayo", "368엔"),
                        ("nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "$1.18"), ("nissin-cup-noodles-wings-garlic-parmesan-us", "$1.18"),
                        ("mie-sedaap-cup-goreng-pedas-dinamit-id", "Rp5,700"), ("cj-ohya-mi-kuah-ayam-bawang-id", "Rp4,800"),
                        ("haohao-premium-mi-tron-sa-te-tom-tac-vn", "7,000₫")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "398" in f and "1,546" in f and "468종" in t and "평균보다 33% 높음" in t)
    check("상세 100g당 지표(평균 398/1,546·468종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)
    # v51 기능: 내 수집 통계 요약 모달 100g당 평균 지표
    page.click("#collect") if page.locator("#collect [data-stats='1']").count() == 0 else None
    page.wait_for_timeout(150)
    page.click('#collect [data-stats="1"]')
    page.wait_for_timeout(280)
    stt = stats_text(page)
    check("통계 100g당 평균 블록·빈 상태 안내", "100g당 정보가 있는 라면을 먹어보면" in stt and "kcal" not in stt, stt[:120].replace("\n", " "))
    page.click('#statsModal [data-statsclose]')
    page.wait_for_timeout(150)
    open_detail(page, "ottogi-deep-carbonara-jin-jjamppong")
    page.click('#sheetInner [data-eat="ottogi-deep-carbonara-jin-jjamppong"]')
    page.wait_for_timeout(200)
    close_detail(page)
    page.click('#collect [data-stats="1"]')
    page.wait_for_timeout(280)
    stt = stats_text(page)
    sh = stats_share(page)
    f = stt.replace(" ", "")
    check("통계 100g당 평균 1종(459kcal·1,327mg)", "459" in f and "1,327" in f and "1종 기준" in stt, stt.replace("\n", " ")[:220])
    check("도감 평균 대비 증감(398kcal·1,546mg·+15%·-14%)", "398kcal" in f and "1,546mg" in f and "평균보다 15% 높음" in stt and "평균보다 14% 낮음" in stt and "468종" in stt, stt.replace("\n", " ")[-160:])
    check("복사 텍스트 100g당 평균 줄", "먹어본 100g당 평균:" in sh and "459 kcal (평균보다 15% 높음)" in sh and "1,327 mg (평균보다 14% 낮음)" in sh and "1종 기준" in sh, sh[-240:].replace("\n", " | "))
    page.screenshot(path="/workspace/browser/v51_live_stats_p100.png")
    page.click('#statsModal [data-statsclose]')
    page.wait_for_timeout(150)
    # v50 기능 유지: 100g당 저칼로리·저나트륨 뽑기 토글
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(300)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)
    base_pool = page.inner_text("#picker .pk-pool")
    check("뽑기 풀 676종", "676" in base_pool, base_pool)
    page.locator('[data-pktoggle="p100kcal"]').click()
    page.wait_for_timeout(250)
    k_pool = page.inner_text("#picker .pk-pool")
    check("100g당 저칼로리 풀 79종", "79" in k_pool, k_pool)
    page.locator('[data-pktoggle="p100na"]').click()
    page.wait_for_timeout(250)
    both_pool = page.inner_text("#picker .pk-pool")
    check("두 토글 함께 43종", "43" in both_pool, both_pool)
    page.locator('[data-pktoggle="p100kcal"]').click()
    page.wait_for_timeout(200)
    check("저나트륨만 풀 130종", "130" in page.inner_text("#picker .pk-pool"), page.inner_text("#picker .pk-pool"))
    page.locator('[data-pktoggle="p100na"]').click()
    page.wait_for_timeout(200)
    check("토글 해제 풀 복귀", page.inner_text("#picker .pk-pool") == base_pool, page.inner_text("#picker .pk-pool"))
    # 6개 외언어: 토글 라벨·650 배지·통계 100g당 평균 제목·신규 상세 한글 누출 0
    for code, (l1, l2, badge, p100title) in PK_LBL.items():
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
        page.click('#collect [data-stats="1"]')
        page.wait_for_timeout(280)
        sh2 = stats_html(page)
        sleak = page.evaluate("""() => {
            const m = document.getElementById('statsModal'); if (!m) return ['NO_MODAL'];
            const out = [];
            const a = String(m.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (a) out.push(...a);
            const t = document.getElementById('statsShare'); if (t) { const b = String(t.value || '').match(/[\\uac00-\\ud7a3]+/g); if (b) out.push(...b); }
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 통계 100g당 평균 제목·한글 누출 0" % code, p100title in sh2 and len(sleak) == 0, sleak)
        page.click('#statsModal [data-statsclose]')
        page.wait_for_timeout(150)
        t = open_detail(page, "ottogi-deep-carbonara-jin-jjamppong")
        dleak = page.evaluate("""() => {
            const out = [];
            const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
            add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner #per100'); add('#sheetInner .points');
            return Array.from(new Set(out)).slice(0, 6);
        }""")
        check("%s 신규 상세 한글 누출 0" % code, len(dleak) == 0 and "505" in t, dleak)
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
