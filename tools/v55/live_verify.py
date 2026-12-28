# -*- coding: utf-8 -*-
"""v55 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=55 · 푸터 v55 · 728장 · 신규 13종 카드/로컬 포스터 800×800 · 700종 돌파 배지 ·
‘오늘 뭐 먹지?’ 뽑기 결과 카드 100g당 지표 배지(#pkP100·도감 평균 397kcal/1,556mg 대비 ±% 칩·칼로리만·숨김·v50 토글 강조) ·
v54 요약 줄(#listSum) · v53 국가 평균 줄(#p100Ctry) · v52 국가별 100g당 평균 패널(13개국·전체 평균 397kcal/1,556mg/508종) 회귀 ·
6개 외언어 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-jinhan-jang-kaljebi-2p", "mishi-mapssa-cup", "ottogi-cupnoodle-jjasullang",
           "famima-yasai-tantanmen", "seven-premium-rayu-niku-soba", "ikemori-kuro-kakumei-soba",
           "famima-junren-kaori-shoyu-ramen", "lawson-kitsune-udon-150",
           "kingcar-kavalan-whisky-beef-noodle-tw", "vedan-shuangxiangpao-scallion-beef-noodle-tw",
           "popmie-goreng-cabe-ijo-cup-id", "cj-ohya-mi-goreng-ayam-pedas-id",
           "weilih-supiaoxiang-coriander-radish-noodle-tw"]
D100 = {
    "en": ("Per-100 g country averages", "Past 700", "average", ("Showing", "per-100 g avg")),
    "zh": ("各国每100克平均", "突破700种", "平均值相比", ("当前", "每100克平均")),
    "ja": ("国別100gあたり平均", "700種突破", "の平均と比較", ("現在", "100gあたり平均")),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "เกิน 700 ชนิด", "เทียบค่าเฉลี่ย", ("ขณะนี้", "เฉลี่ยต่อ 100 กรัม")),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Vượt 700 loại", "So với trung bình", ("Hiện có", "Trung bình mỗi 100 g")),
    "es": ("Media por 100 g por país", "Más de 700", "Frente a la media de", ("Mostrando", "Media por 100 g")),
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
    resp = page.goto(BASE + "/?lang=ko&v=55live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=55 (4곳)", html.count("?v=55") >= 4, html.count("?v=55"))
    check("푸터 v55", "v55" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 728장", n == 728, n)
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

    # v54 신규 기능: 도감 필터 결과 ‘100g당 평균’ 요약 줄
    check("요약 줄 #listSum 존재·기본 숨김", page.locator("#listSum").count() == 1 and not page.locator("#listSum").is_visible())
    page.click('#countryChips [data-country="KR"]')
    page.wait_for_timeout(320)
    st = page.inner_text("#listSum").replace("\n", " ")
    sf = st.replace(" ", "")
    check("KR 요약 줄(현재 531종·384kcal·1,345mg·-3%/-14%·339종 기준)",
          page.locator("#listSum").is_visible() and "현재 531종" in st and "100g당 평균" in st and "384kcal" in sf and "1,345mg" in sf
          and "-3%" in st and "-14%" in st and "100g당 지표 339종 기준" in st and page.locator('#listSum .dp100-d.down').count() == 2, st)
    page.screenshot(path="/workspace/browser/v55_live_summary.png")
    page.click("#filterReset")
    page.wait_for_timeout(220)
    check("필터 초기화 → 요약 줄 숨김", not page.locator("#listSum").is_visible())
    page.fill("#q", "Jif")
    page.wait_for_timeout(320)
    st = page.inner_text("#listSum").replace("\n", " ")
    sf = st.replace(" ", "")
    check("검색 Jif 요약 줄(현재 2종·440kcal·1,334mg·+11%/-14%)",
          "현재 2종" in st and "440kcal" in sf and "1,334mg" in sf and "+11%" in st and "-14%" in st and "100g당 지표 2종 기준" in st, st)
    page.fill("#q", "한일 진한 사골 떡칼국수")
    page.wait_for_timeout(320)
    st = page.inner_text("#listSum").replace("\n", " ")
    check("0건 요약 줄(현재 1종만·수치 숨김)",
          "현재 1종" in st and page.locator('#listSum [data-lsum="kcal"]').count() == 0 and page.locator('#listSum [data-lsum="na"]').count() == 0
          and "kcal" not in st and "mg" not in st and "100g당 평균" not in st, st)
    page.click("#qClear")
    page.wait_for_timeout(250)
    check("검색 지우면 요약 줄 숨김", not page.locator("#listSum").is_visible())

    # 국가 필터
    for code, cnt in [("KR", 531), ("JP", 103), ("US", 23), ("ID", 18), ("TW", 10), ("TH", 13), ("VN", 6)]:
        page.click('#countryChips [data-country="%s"]' % code)
        page.wait_for_timeout(300)
        got = grid_count(page)
        check("라이브 %s 필터 %d종" % (code, cnt), got == cnt, got)
        page.click("#filterReset")
        page.wait_for_timeout(220)
    # 신규 상세(가격)
    for rid, needle in [("ottogi-jinhan-jang-kaljebi-2p", "8,980원"),
                        ("mishi-mapssa-cup", "2,800원"),
                        ("ottogi-cupnoodle-jjasullang", "1,680원"),
                        ("famima-yasai-tantanmen", "221엔"),
                        ("seven-premium-rayu-niku-soba", "168엔"),
                        ("ikemori-kuro-kakumei-soba", "330엔"),
                        ("famima-junren-kaori-shoyu-ramen", "267엔"),
                        ("lawson-kitsune-udon-150", "179엔"),
                        ("kingcar-kavalan-whisky-beef-noodle-tw", "NT$99"),
                        ("vedan-shuangxiangpao-scallion-beef-noodle-tw", "NT$35"),
                        ("popmie-goreng-cabe-ijo-cup-id", "Rp 6,500"),
                        ("cj-ohya-mi-goreng-ayam-pedas-id", "Rp 5,700"),
                        ("weilih-supiaoxiang-coriander-radish-noodle-tw", "80g")]:
        t = open_detail(page, rid)
        check("%s 상세 %s" % (rid, needle), needle.replace(" ", "") in t.replace(" ", ""), t[:100].replace("\n", " "))
        close_detail(page)
    # 100g당 지표 평균 갱신
    t = open_detail(page, "nissin-mao-daimaou-miso")
    f = t.replace(" ", "")
    ok = (page.locator("#sheetInner #per100").count() == 1 and "355" in f and "2,063" in f
          and "397" in f and "1,556" in f and "508종" in t and "평균보다 33% 높음" in t)
    check("상세 100g당 지표(평균 397/1,556·508종)", ok, t[-200:].replace("\n", " "))
    close_detail(page)

    # v53 회귀: 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교 줄
    t = open_detail(page, "ottogi-light-cupnoodle-rose")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("KR 국가 평균 줄(🇰🇷 한국 평균 대비·384kcal·1,345mg·-21%·+15%)",
          cbox.count() == 1 and "🇰🇷 한국 평균 대비" in ctxt and "384" in cf and "1,345" in cf and "-21%" in ctxt and "+15%" in ctxt, ctxt)
    page.screenshot(path="/workspace/browser/v55_live_detail_country.png")
    close_detail(page)
    t = open_detail(page, "maruchan-ganbare-jukensei-iriko-udon")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("JP 국가 평균 줄(🇯🇵 일본 평균 대비·425kcal·2,216mg·+4%·+5%)",
          cbox.count() == 1 and "🇯🇵 일본 평균 대비" in ctxt and "425" in cf and "2,216" in cf and "+4%" in ctxt and "+5%" in ctxt, ctxt)
    close_detail(page)
    t = open_detail(page, "nissin-cup-noodles-texas-bbq-us")
    cbox = page.locator("#sheetInner #p100Ctry")
    ctxt = cbox.inner_text().replace("\n", " ") if cbox.count() else ""
    cf = ctxt.replace(" ", "")
    check("US 국가 평균 줄(🇺🇸 미국 평균 대비·436kcal·1,551mg·+3%·±0%)",
          cbox.count() == 1 and "🇺🇸 미국 평균 대비" in ctxt and "436" in cf and "1,551" in cf and "+3%" in ctxt and "±0%" in ctxt, ctxt)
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
    check("전체 평균 행(397kcal·1,556mg·508종)", "도감전체평균" in ptxt and "397" in ptxt and "1,556" in ptxt and "508종" in ptxt, ptxt[:110])
    row = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace(" ", "").replace("\n", "") for i in range(rows.count())}
    check("KR 행(339종·384·1,345·-3%·-14%)", "339종" in row["KR"] and "384" in row["KR"] and "1,345" in row["KR"] and "-3%" in row["KR"] and "-14%" in row["KR"], row["KR"])
    check("JP 행(92종·425·2,216·+7%·+42%)", "92종" in row["JP"] and "425" in row["JP"] and "2,216" in row["JP"] and "+7%" in row["JP"] and "+42%" in row["JP"], row["JP"])
    check("US 행(22종·436·1,551·+10%·±0%)", "22종" in row["US"] and "436" in row["US"] and "1,551" in row["US"] and "+10%" in row["US"] and "±0%" in row["US"], row["US"])
    check("ID 행(12종·447·1,183·+13%·-24%)", "12종" in row["ID"] and "447" in row["ID"] and "1,183" in row["ID"] and "+13%" in row["ID"] and "-24%" in row["ID"], row["ID"])
    page.screenshot(path="/workspace/browser/v55_live_dist_p100.png")
    page.locator('#distP100 [data-dp100row="JP"]').click()
    page.wait_for_timeout(350)
    check("JP 행 클릭 → 일본 103종·패널 유지·행 켜짐", grid_count(page) == 103 and page.locator("#distP100").count() == 1
          and page.locator('#distP100 [data-dp100row="JP"]').get_attribute("aria-pressed") == "true", grid_count(page))
    page.click("#filterReset")
    page.wait_for_timeout(220)
    check("초기화 후 728종", grid_count(page) == 728, grid_count(page))
    page.locator('[data-distp100="1"]').click()
    page.wait_for_timeout(250)
    check("토글 닫힘", page.locator("#distP100").count() == 0)

    # 6개 외언어: 패널 제목·700 배지·요약 줄 라벨·국가 평균 줄 라벨·한글 누출 0
    for code, (title, badge, ctry_lbl, sum_lbl) in D100.items():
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
        # 요약 줄 라벨 번역·한글 누출 0
        page.click('#countryChips [data-country="KR"]')
        page.wait_for_timeout(320)
        sum_txt = page.inner_text("#listSum").replace("\n", " ")
        sleak = page.evaluate("""() => { const el = document.querySelector('#listSum'); const m = String((el && el.innerText) || '').match(/[\\uac00-\\ud7a3]+/g); return m ? Array.from(new Set(m)).slice(0, 6) : []; }""")
        check("%s 요약 줄 라벨·한글 누출 0" % code, sum_lbl[0] in sum_txt and sum_lbl[1] in sum_txt and "339" in sum_txt and "384" in sum_txt and "1,345" in sum_txt and len(sleak) == 0, (sum_txt[:110], sleak))
        page.click("#filterReset")
        page.wait_for_timeout(220)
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
    # v55 신규 기능: ‘오늘 뭐 먹지?’ 뽑기 결과 카드 100g당 지표 배지 (라이브, 도감 평균 397kcal·1,556mg)
    set_lang(page, "ko")
    page.wait_for_timeout(300)
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(320)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)
    res = page.evaluate("""() => {
        const out = {both: null, onlyK: null, none: null, bad: []};
        const segs = document.querySelectorAll('[data-pk]');
        for (const s of segs) { if (s.getAttribute('data-pkv') === 'any' && !s.classList.contains('on')) s.click(); }
        for (const t of ['unseen','recent','micro','lowNa','value','light','p100kcal','p100na']) {
            const b = document.querySelector('[data-pktoggle="' + t + '"]');
            if (b && b.getAttribute('aria-pressed') === 'true') b.click();
        }
        for (let i = 0; i < 160; i++) {
            document.querySelector('#pkRoll').click();
            const card = document.querySelector('#pkP100');
            const pc = document.querySelector('[data-pkopen]');
            const pid = pc && pc.getAttribute('data-pkopen');
            if (!card) { if (!out.none) out.none = pid; }
            else {
                const kh = card.querySelector('[data-pk100="kcal"]');
                const nh = card.querySelector('[data-pk100="na"]');
                const txt = card.innerText.replace(/\\s+/g, ' ').trim();
                if (!kh) out.bad.push(pid);
                else if (nh) { if (!out.both) out.both = {id: pid, txt: txt}; }
                else { if (!out.onlyK) out.onlyK = {id: pid, txt: txt}; }
            }
            if (out.both && out.onlyK && out.none) break;
        }
        return out;
    }""")
    check("라이브 뽑기 배지 세 경우(복합/칼로리만/없음)", bool(res["both"]) and bool(res["onlyK"]) and bool(res["none"]) and not res["bad"], res)
    bt = res["both"]["txt"] if res["both"] else ""
    check("라이브 뽑기 배지 복합 항목(100g당 kcal·mg·±% 칩)", "100g당" in bt and "kcal" in bt and "mg" in bt and ("%" in bt), bt)
    ot = res["onlyK"]["txt"] if res["onlyK"] else ""
    check("라이브 나트륨 미확인 항목은 칼로리만", "kcal" in ot and "mg" not in ot, ot)
    page.screenshot(path="/workspace/browser/v55_live_pick_badge.png")
    page.click('[data-pktoggle="p100kcal"]')
    page.wait_for_timeout(220)
    hi = page.evaluate("""() => {
        for (let i = 0; i < 60; i++) {
            document.querySelector('#pkRoll').click();
            const c = document.querySelector('#pkP100');
            if (c) { const k = c.querySelector('[data-pk100="kcal"]'); return {cls: c.className, on: k ? k.getAttribute('data-pk100on') : null}; }
        }
        return null;
    }""")
    check("라이브 v50 토글 연결(배지 강조·kcal 칩 표시)", bool(hi) and "hi" in hi["cls"] and hi["on"] == "1", hi)
    page.click('[data-pktoggle="p100kcal"]')
    page.wait_for_timeout(200)
    BL = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
    for code, lbl in BL.items():
        set_lang(page, code)
        page.wait_for_timeout(250)
        b = page.evaluate("""() => {
            for (let i = 0; i < 80; i++) {
                document.querySelector('#pkRoll').click();
                const c = document.querySelector('#pkP100');
                if (c) return c.innerText.replace(/\\s+/g, ' ').trim();
            }
            return null;
        }""")
        import re as _re
        leak = _re.findall(r'[\uac00-\ud7a3]+', b or "")
        check("%s 라이브 뽑기 배지 라벨·한글 누출 0" % code, bool(b) and lbl in b and not leak, ((b or "")[:80], leak[:3]))
        set_lang(page, "ko")
        page.wait_for_timeout(150)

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
