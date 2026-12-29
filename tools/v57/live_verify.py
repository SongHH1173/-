# -*- coding: utf-8 -*-
"""v57 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=57 · 푸터 v57 · 755장 · 신규 15종 카드/로컬 포스터 800×800 · 750종 돌파 배지(7개국어) ·
상세 시트 ‘이 라면이 좋다면’ 추천 카드 100g당 지표 칩(7개국어·PER100 없는 카드 생략·나트륨 없으면 칼로리만) ·
모바일 360px 가로 넘침 0 · 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["harim-matnamyeon", "themishi-bibimmyeon-maepssak", "ottogi-old-rice-noodle-anchovy",
           "ottogi-old-rice-noodle-kimchi", "gs25-paldo-jumbo-dosirak",
           "sanpo-yakibuta-ramen-kotteri-tonkotsu", "myojo-chukazanmai-jukei-hanten-maratanmen",
           "sugakiya-karame-no-karame-karakara-uo", "lawson-kaisen-chige-ramen",
           "nissin-wagyumafia-ultra-raoh-seafood",
           "laoxiezhen-ginseng-chicken-noodle-tw", "masterspicy-green-pepper-clam-soup-noodle-tw",
           "jif-hot-honey-peanut-butter-noodles-us", "kraft-cheesy-ramen-spicy-us",
           "mama-ok-rose-high-fiber-th"]
BADGE = {"ko": "750종 돌파", "en": "Past 750", "zh": "突破750种", "ja": "750種突破", "th": "เกิน 750 ชนิด", "vi": "Vượt 750 loại", "es": "Más de 750"}
SIMLBL = {"ko": "100g당", "en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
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


def sim_eval(page):
    return page.evaluate("""() => {
        const box = document.querySelector('#sheetInner .sims');
        const btn = box ? box.querySelector('[data-sim="maruchan-gold-spicy-creamy-chicken-us"]') : null;
        const chip = btn ? btn.querySelector('.sim-p100') : null;
        const oj = box ? box.querySelector('[data-sim="ojingeo"]') : null;
        return {chip: chip ? chip.innerText.replace(/\\s+/g, ' ').trim() : null,
                kcal: btn && btn.querySelector('.sim-p100-i[data-simp100="kcal"] b') ? btn.querySelector('.sim-p100-i[data-simp100="kcal"] b').innerText : null,
                na: btn && btn.querySelector('.sim-p100-i[data-simp100="na"] b') ? btn.querySelector('.sim-p100-i[data-simp100="na"] b').innerText : null,
                cls: btn ? Array.from(btn.querySelectorAll('.dp100-d')).map(e => e.className) : [],
                ojChip: !!(oj && oj.querySelector('.sim-p100'))};
    }""")


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    page.on("dialog", lambda d: d.accept())
    resp = page.goto(BASE + "/?lang=ko&v=57live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=57 (4곳)", html.count("?v=57") >= 4, html.count("?v=57"))
    check("푸터 v57", "v57" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 755장", n == 755, n)
    check("분포 배지 750종 돌파", page.inner_text("#distBadge").strip() == "750종 돌파", page.inner_text("#distBadge"))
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
    check("신규 15종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])

    # ---- v57 신규 기능 1: ‘이 라면이 좋다면’ 추천 카드 100g당 지표 칩 ----
    open_detail(page, "harim-matnamyeon")
    si = sim_eval(page)
    sc = si["chip"] or ""
    check("추천 카드 칩: 100g당 381kcal·1,818mg·-4%·+15%",
          si["kcal"] == "381" and si["na"] == "1,818" and "100g당" in sc and "-4%" in sc and "+15%" in sc
          and len(si["cls"]) == 2 and "up" in si["cls"][1] and "down" in si["cls"][0], si)
    check("추천 카드 칩: PER100 없는 추천(오징어)은 생략", si["ojChip"] is False, si["ojChip"])
    page.evaluate("""() => { const s = document.querySelector('#sheetInner .sims'); if (s) s.scrollIntoView({block:'center'}); }""")
    page.wait_for_timeout(300)
    page.screenshot(path="/workspace/browser/v57_live_sim_p100_ko.png")
    close_detail(page)
    # 나트륨 없는 추천(다케오카 277kcal)은 칼로리만
    open_detail(page, "laoxiezhen-ginseng-chicken-noodle-tw")
    sol = page.evaluate("""() => {
        const btn = document.querySelector('#sheetInner .sims [data-sim="yamadai-sugomen-chiba-takeoka-shoyu"]');
        const chip = btn ? btn.querySelector('.sim-p100') : null;
        return {chip: chip ? chip.innerText.replace(/\\s+/g, ' ').trim() : null,
                na: !!(btn && btn.querySelector('[data-simp100="na"]')),
                sep: !!(btn && btn.querySelector('.sim-p100-sep'))};
    }""")
    check("추천 카드 칩: 나트륨 없는 추천은 칼로리만(277kcal·-30%)",
          sol["chip"] is not None and "277kcal" in sol["chip"].replace(" ", "") and "-30%" in sol["chip"] and not sol["na"] and not sol["sep"], sol)
    close_detail(page)
    # 해외 5종: 100g당 지표 없음(미확인)
    for rid in NEW_IDS[10:]:
        t = open_detail(page, rid)
        ok = "미확인" in t and page.locator("#sheetInner #per100").count() == 0 and "현지 통화 기준" in t
        check("%s 상세: 100g당 지표 없음·미확인·현지 통화" % rid, ok, t[:80].replace("\n", " "))
        close_detail(page)
    # 국내·일본 10종: 100g당 지표 있음
    for rid, pk, pn in [("harim-matnamyeon", "429", "1,429"), ("themishi-bibimmyeon-maepssak", "400", "993"),
                        ("ottogi-old-rice-noodle-anchovy", "342", "1,772"), ("ottogi-old-rice-noodle-kimchi", "337", "2,228"),
                        ("gs25-paldo-jumbo-dosirak", "433", "2,232"), ("sanpo-yakibuta-ramen-kotteri-tonkotsu", "489", "2,300"),
                        ("myojo-chukazanmai-jukei-hanten-maratanmen", "387", "2,936"), ("sugakiya-karame-no-karame-karakara-uo", "359", "1,908"),
                        ("lawson-kaisen-chige-ramen", "463", "2,702"), ("nissin-wagyumafia-ultra-raoh-seafood", "401", "2,141")]:
        t = open_detail(page, rid)
        f = t.replace(" ", "")
        ok = page.locator("#sheetInner #per100").count() == 1 and pk in f and pn in f and "528종" in t and "398" in f and "1,576" in f
        check("%s 상세: 100g당 %s/%s·도감 평균 398/1,576·528종" % (rid, pk, pn), ok, t[t.find("100g당"):t.find("100g당") + 120].replace("\n", " "))
        close_detail(page)

    # ---- 7개국어: 배지 + 추천 카드 칩 라벨·수치·한글 누출 0 ----
    for code in ("en", "zh", "ja", "th", "vi", "es"):
        set_lang(page, code)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(320)
        check("%s 분포 배지 750" % code, page.inner_text("#distBadge").strip() == BADGE[code], page.inner_text("#distBadge"))
        open_detail(page, "harim-matnamyeon")
        st = page.evaluate("""() => {
            const s = document.querySelector('#sheetInner .sims');
            const chip = s ? s.querySelector('.sim-p100') : null;
            return {chip: chip ? chip.innerText.replace(/\\s+/g, ' ').trim() : null,
                    chips: s ? s.querySelectorAll('.sim-p100').length : -1,
                    leak: (s ? (s.innerText.match(/[\\uac00-\\ud7a3]+/g) || []) : []).slice(0, 4),
                    desc: (() => { const d = document.querySelector('#sheetInner .d-desc'); return d ? (d.innerText.match(/[\\uac00-\\ud7a3]+/g) || []).slice(0, 4) : []; })()};
        }""")
        cc = (st["chip"] or "").replace(" ", "")
        ok = st["chips"] == 1 and SIMLBL[code] in (st["chip"] or "") and "381kcal" in cc and "1,818mg" in cc and "-4%" in (st["chip"] or "") and "+15%" in (st["chip"] or "") and not st["leak"] and not st["desc"]
        check("%s 추천 카드 칩 라벨(%s)·수치·한글 누출 0" % (code, SIMLBL[code]), ok, (st["chip"], st["leak"], st["desc"]))
        if code in ("en", "ja", "es"):
            page.evaluate("""() => { const s = document.querySelector('#sheetInner .sims'); if (s) s.scrollIntoView({block:'center'}); }""")
            page.wait_for_timeout(250)
            page.screenshot(path="/workspace/browser/v57_live_sim_p100_%s.png" % code)
        close_detail(page)
        set_lang(page, "ko")
        page.wait_for_timeout(200)

    # ---- 모바일 360px: 추천 카드 칩 가로 넘침 0 ----
    mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
    mp = mctx.new_page()
    mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
    mp.on("dialog", lambda d: d.accept())
    mp.goto(BASE + "/?lang=ko&v=57live", wait_until="load")
    mp.wait_for_selector("#grid [data-open]")
    mp.evaluate("""() => { const b = document.querySelector('#grid [data-open="harim-matnamyeon"]'); if (b) b.click(); }""")
    mp.wait_for_timeout(400)
    mob = mp.evaluate("""() => {
        const de = document.documentElement;
        const chip = document.querySelector('#sheetInner .sims .sim-p100');
        const r = chip ? chip.getBoundingClientRect() : null;
        const sh = document.querySelector('#sheetInner');
        return {sw: de.scrollWidth, iw: window.innerWidth, found: !!chip,
                lw: chip ? chip.scrollWidth : -1, lc: chip ? chip.clientWidth : -1,
                rr: r ? r.right : -1, shw: sh ? sh.scrollWidth : -1, shc: sh ? sh.clientWidth : -1,
                txt: chip ? chip.innerText.replace(/\\s+/g, ' ').trim() : ''};
    }""")
    check("모바일 360px 추천 카드 칩 넘침 0",
          mob["found"] and mob["sw"] <= mob["iw"] + 1 and mob["lw"] <= mob["lc"] + 1 and mob["rr"] <= mob["iw"] + 1
          and "381kcal" in mob["txt"].replace(" ", "") and "+15%" in mob["txt"], mob)
    mp.evaluate("""() => { const s = document.querySelector('#sheetInner .sims'); if (s) s.scrollIntoView({block:'center'}); }""")
    mp.wait_for_timeout(300)
    mp.screenshot(path="/workspace/browser/v57_live_sim_p100_mobile.png")
    mctx.close()

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
