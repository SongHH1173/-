# -*- coding: utf-8 -*-
"""v59 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=59 · 푸터 v59 · 781장 · 신규 12종 카드/로컬 포스터 800×800 · 750종 돌파 배지(7개국어) ·
도감 100g당 정렬 카드 칩(7개국어·549/501장·도감 평균 397/1,584 대비 ±%·PER100 없으면 생략·나트륨 null 생략) ·
상세 100g당 지표(도감 평균 397kcal·1,584mg·549종) · v58/v57 회귀 ·
모바일 360px 가로 넘침 0 · 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["nongshim-tteokgukmyeon", "paldo-handon-ramen", "cu-hanil-kakiage-tempura-udon",
           "ottogi-myeonsarang-yeol-kimchi-udon",
           "yamadai-sugomen-negimiso-udon-hen", "sanyo-tenkaippin-kyoto-toripaitan-tatebig",
           "acecook-jut-wonton-wasabi-shio", "maruchan-aka-tanuki-ten-udon",
           "yumyum-jumbo-pork-nam-tok-dry-th", "yumyum-cup-tom-saep-isan-th",
           "popmie-pokemon-chicken-yuzu-id", "popmie-pokemon-spicy-torimen-id"]
BADGE = {"ko": "750종 돌파", "en": "Past 750", "zh": "突破750种", "ja": "750種突破", "th": "เกิน 750 ชนิด", "vi": "Vượt 750 loại", "es": "Más de 750"}
LBL = {"ko": "100g당", "en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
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


def sort_info(page):
    return page.evaluate("""() => {
        const out = {};
        let n = 0;
        document.querySelectorAll('#grid [data-open]').forEach(c => {
            const ch = c.querySelector('.p100-chip');
            if (!ch) return;
            n++;
            out[c.getAttribute('data-open')] = {
                text: ch.innerText.replace(/\\s+/g, ' ').trim(),
                html: ch.innerHTML,
                kind: ch.getAttribute('data-p100sort') || '',
                lbl: (ch.querySelector('.p100-chip-t') || {}).innerText || ''
            };
        });
        return { n: n, cards: out };
    }""")


def lighter_eval(page):
    return page.evaluate("""() => {
        const ss = document.querySelectorAll('#sheetInner .sims');
        const s = ss[ss.length - 1];
        if (!s) return { text: '', cards: {} };
        const out = {};
        s.querySelectorAll('button.sim').forEach(b => {
            out[b.getAttribute('data-sim') || ''] = {
                text: b.innerText.replace(/\\s+/g, ' ').trim(),
                has: !!b.querySelector('.sim-p100'),
                kcal: b.querySelector('.sim-p100-i[data-simp100="kcal"]') ? b.querySelector('.sim-p100-i[data-simp100="kcal"]').innerText.replace(/\\s+/g, ' ').trim() : '',
                na: b.querySelector('.sim-p100-i[data-simp100="na"]') ? b.querySelector('.sim-p100-i[data-simp100="na"]').innerText.replace(/\\s+/g, ' ').trim() : ''
            };
        });
        return { text: s.innerText.replace(/\\s+/g, ' ').trim(), cards: out };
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
    resp = page.goto(BASE + "/?lang=ko&v=59live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=59 (4곳)", html.count("?v=59") >= 4, html.count("?v=59"))
    check("푸터 v59", "v59" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 781장", n == 781, n)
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
    check("신규 12종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])

    # ---- v59 신규 기능: 100g당 정렬 카드 칩 ----
    page.select_option("#sortSel", "p100kcal")
    page.wait_for_timeout(500)
    sc = sort_info(page)
    check("p100kcal 정렬: 칩 카드 549장", sc["n"] == 549, sc["n"])
    c1 = sc["cards"].get("ottogi-chik-naengmyeon") or {}
    check("p100kcal 첫 카드 칩 100g당 106kcal -73%",
          c1.get("kind") == "kcal" and c1.get("lbl") == "100g당" and "106kcal" in c1.get("text", "").replace(" ", "")
          and "-73%" in c1.get("text", "") and "down" in c1.get("html", ""), c1.get("text"))
    py = sc["cards"].get("popmie-pokemon-chicken-yuzu-id") or {}
    check("p100kcal 팝미 칩 100g당 467kcal +18%",
          py.get("kind") == "kcal" and "467kcal" in py.get("text", "").replace(" ", "") and "+18%" in py.get("text", ""), py.get("text"))
    check("p100kcal PER100 없는 항목 칩 생략", "mama-ok-rose-high-protein-th" not in sc["cards"])
    page.screenshot(path="/workspace/browser/v59_live_sort_kcal_ko.png")

    page.select_option("#sortSel", "p100na")
    page.wait_for_timeout(500)
    sc2 = sort_info(page)
    check("p100na 정렬: 칩 카드 501장", sc2["n"] == 501, sc2["n"])
    c2 = sc2["cards"].get("koko-curry-udon") or {}
    check("p100na 첫 카드 칩 100g당 412mg -74%",
          c2.get("kind") == "na" and c2.get("lbl") == "100g당" and "412mg" in c2.get("text", "").replace(" ", "")
          and "-74%" in c2.get("text", "") and "down" in c2.get("html", ""), c2.get("text"))
    check("p100na 나트륨 null 팝미 칩 생략", "popmie-pokemon-chicken-yuzu-id" not in sc2["cards"])
    page.screenshot(path="/workspace/browser/v59_live_sort_na_ko.png")

    # 신규 10종(팝미 포함) 상세: 100g당 지표 있음 (도감 평균 397/1,584·549종)
    for rid, pk, pn in [("nongshim-tteokgukmyeon", "363", "1,513"), ("paldo-handon-ramen", "414", "1,676"),
                        ("cu-hanil-kakiage-tempura-udon", "196", "881"), ("ottogi-myeonsarang-yeol-kimchi-udon", "172", "857"),
                        ("yamadai-sugomen-negimiso-udon-hen", "324", "2,068"), ("sanyo-tenkaippin-kyoto-toripaitan-tatebig", "443", "2,712"),
                        ("acecook-jut-wonton-wasabi-shio", "440", "2,358"), ("maruchan-aka-tanuki-ten-udon", "460", "2,358")]:
        t = open_detail(page, rid)
        f = t.replace(" ", "")
        ok = page.locator("#sheetInner #per100").count() == 1 and pk in f and pn in f and "549종" in t and "397" in f and "1,584" in f
        check("%s 상세: 100g당 %s/%s·도감 평균 397/1,584·549종" % (rid, pk, pn), ok, t[t.find("100g당"):t.find("100g당") + 110].replace("\n", " "))
        close_detail(page)
    for rid, pk in [("popmie-pokemon-chicken-yuzu-id", "467"), ("popmie-pokemon-spicy-torimen-id", "443")]:
        t = open_detail(page, rid)
        f = t.replace(" ", "")
        ok = page.locator("#sheetInner #per100").count() == 1 and pk in f and "미확인" in t and page.locator('#sheetInner #per100 [data-p100="na"]').count() == 0
        check("%s 상세: 칼로리만 %s·나트륨 미확인" % (rid, pk), ok, t[:60].replace("\n", " "))
        close_detail(page)
    for rid in ("yumyum-jumbo-pork-nam-tok-dry-th", "yumyum-cup-tom-saep-isan-th"):
        t = open_detail(page, rid)
        ok = "미확인" in t and page.locator("#sheetInner #per100").count() == 0 and "현지 통화 기준" in t
        check("%s 상세: 100g당 지표 없음·미확인·현지 통화" % rid, ok, t[:60].replace("\n", " "))
        close_detail(page)

    # v58 회귀: ‘같은 맛, 더 가벼운 선택’ 카드 100g당 지표 칩 (오라면 → 꼬꼬면왕컵 433/+9%·1,533/-3%)
    open_detail(page, "ottogi-oramyeon")
    li = lighter_eval(page)
    c3 = li["cards"].get("paldo-kkokomyeon-wangcup")
    check("v58 회귀: lighter 칩 433kcal·+9%·1,533mg·-3%",
          bool(c3) and c3["has"] and "433kcal" in c3["kcal"].replace(" ", "") and "+9%" in c3["kcal"]
          and "1,533mg" in c3["na"].replace(" ", "") and "-3%" in c3["na"], c3 and (c3["kcal"], c3["na"]))
    close_detail(page)

    # v57 회귀: ‘이 라면이 좋다면’ 칩 (하림 맛나면 381/-4%·1,818/+15%)
    open_detail(page, "harim-matnamyeon")
    s1 = page.evaluate("""() => { const s = document.querySelectorAll('#sheetInner .sims')[0]; if (!s) return ''; return s.innerText.replace(/\\s+/g, ' ').trim(); }""")
    check("v57 회귀: 이 라면이 좋다면 칩 381kcal·-4%·1,818mg·+15%",
          "381" in s1 and "-4%" in s1 and "1,818" in s1 and "+15%" in s1, s1[:160])
    close_detail(page)

    # ---- 7개국어: 배지 + 정렬 칩 라벨·수치·한글 누출 0 ----
    for code in ("en", "zh", "ja", "th", "vi", "es"):
        set_lang(page, code)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(350)
        check("%s 분포 배지 750" % code, page.inner_text("#distBadge").strip() == BADGE[code], page.inner_text("#distBadge"))
        page.select_option("#sortSel", "p100na")
        page.wait_for_timeout(450)
        sc3 = sort_info(page)
        labels = set(v["lbl"] for v in sc3["cards"].values())
        leaks = [v["text"] for v in sc3["cards"].values() if any("\uac00" <= ch <= "\ud7a3" for ch in v["text"])]
        c4 = sc3["cards"].get("koko-curry-udon") or {}
        ok = sc3["n"] == 501 and labels == {LBL[code]} and not leaks and "412mg" in c4.get("text", "").replace(" ", "") and "-74%" in c4.get("text", "")
        check("%s 정렬 칩 라벨(%s)·수치·한글 누출 0" % (code, LBL[code]), ok, (sc3["n"], list(labels)[:2], leaks[:2]))
        if code in ("en", "ja", "es"):
            page.screenshot(path="/workspace/browser/v59_live_sort_na_%s.png" % code)
        page.select_option("#sortSel", "default")
        page.wait_for_timeout(300)
        set_lang(page, "ko")
        page.wait_for_timeout(200)

    # ---- 모바일 360px: 정렬 칩 카드 가로 넘침 0 ----
    mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
    mp = mctx.new_page()
    mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
    mp.on("dialog", lambda d: d.accept())
    mp.goto(BASE + "/?lang=ko&v=59live", wait_until="load")
    mp.wait_for_selector("#grid [data-open]")
    mp.select_option("#sortSel", "p100na")
    mp.wait_for_timeout(600)
    mob = mp.evaluate("""() => {
        const de = document.documentElement;
        const chips = Array.from(document.querySelectorAll('#grid .p100-chip'));
        const over = [];
        chips.forEach(c => {
            const r = c.getBoundingClientRect();
            if (r.right > window.innerWidth + 1 || r.left < -1) over.push([Math.round(r.left), Math.round(r.right)]);
            if (c.scrollWidth > c.clientWidth + 1) over.push(['scroll', c.scrollWidth, c.clientWidth]);
        });
        return { sw: de.scrollWidth, iw: window.innerWidth, n: chips.length, over: over.slice(0, 5) };
    }""")
    check("모바일 360px 정렬 칩(501장) 넘침 0", mob["sw"] <= mob["iw"] + 1 and mob["n"] == 501 and len(mob["over"]) == 0, mob)
    mp.screenshot(path="/workspace/browser/v59_live_sort_na_mobile.png")
    mctx.close()

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
