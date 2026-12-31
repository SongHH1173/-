# -*- coding: utf-8 -*-
"""v60 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=60 · 푸터 v60 · 793장 · 신규 12종 카드/로컬 포스터 800×800 · 750종 돌파 배지(7개국어) ·
라면 올림픽 대결 카드 100g당 지표 비교 칩(낮은 쪽 .win·나트륨 null 칼로리만·PER100 없음 생략·7개국어) ·
도감 100g당 정렬 카드 칩(7개국어·558/510장·도감 평균 397/1,593 대비 ±%) ·
상세 100g당 지표(도감 평균 397kcal·1,593mg·558종) · v59/v58/v57 회귀 ·
모바일 360px 가로 넘침 0 · 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["gs25-ghwahchun-bul-jjajang", "ottogi-yukgaejang-smallcup",
           "chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold",
           "seven-premium-edamame-salmon-cream-udon", "seven-premium-ebi-bisque-noodle",
           "maruchan-seimen-cup-korean-seafood-chanpon", "seven-premium-tororo-konbu-ume-udon",
           "nissin-cup-noodles-protein-rich-savory-beef-us", "nissin-cup-noodles-protein-rich-savory-chicken-us",
           "haohao-sa-te-hanh-tim-vn", "shuishui-zaoka-numbing-milky-beef-noodle-tw"]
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
    resp = page.goto(BASE + "/?lang=ko&v=60live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=60 (4곳)", html.count("?v=60") >= 4, html.count("?v=60"))
    check("푸터 v60", "v60" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 793장", n == 793, n)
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

    # ---- v60 신규 기능: 라면 올림픽 대결 카드 100g당 지표 비교 칩 ----
    def oly_forced(pg, seed):
        pg.evaluate("""(seed) => {
            const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click();
            const tab = document.querySelector('[data-tab="olympics"]'); if (tab) tab.click();
            const cat = document.querySelector('[data-olycat="all"]'); if (cat) cat.click();
            let st = seed >>> 0; const orig = Math.random;
            Math.random = () => { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
            const sb = document.querySelector('#olyStart'); if (sb) sb.click();
            Math.random = orig;
        }""", seed)
        pg.wait_for_timeout(400)
        return pg.evaluate("""() => Array.from(document.querySelectorAll('#olyPlay [data-oly]')).map(c => {
            const p = c.querySelector('.oly-p100');
            const chips = Array.from(c.querySelectorAll('.oly-p100-i')).map(x => ({
                k: x.getAttribute('data-olyp100'), cls: x.className, txt: x.innerText.replace(/\s+/g, ' ').trim()
            }));
            const lbl = c.querySelector('.oly-p100-t');
            return { id: c.getAttribute('data-oly'), p100: p ? p.innerText.replace(/\s+/g, ' ').trim() : '',
                     lbl: lbl ? lbl.innerText.trim() : '', chips: chips };
        })""")

    def oly_map(cards):
        return {c["id"]: c for c in cards}

    def chip_of(card, key):
        for ch in card.get("chips", []):
            if ch["k"] == key:
                return ch
        return {}

    A_ID, B_ID = "ottogi-yukgaejang-smallcup", "gs25-ghwahchun-bul-jjajang"
    oc = oly_map(oly_forced(page, 331180))
    ca, cb = oc.get(A_ID), oc.get(B_ID)
    check("v60 라이브 올림픽 대진(시드 331180) A·B 카드", bool(ca and cb), list(oc.keys()))
    if ca and cb:
        ka, na = chip_of(ca, "kcal"), chip_of(ca, "na")
        kb, nb = chip_of(cb, "kcal"), chip_of(cb, "na")
        check("v60 라이브 A 466kcal +17%·1,587mg ±0%", "100g당" in ca.get("lbl", "") and "466" in ka.get("txt", "") and "+17%" in ka.get("txt", "") and "1,587" in na.get("txt", "") and "±0%" in na.get("txt", ""), (ka.get("txt"), na.get("txt")))
        check("v60 라이브 B 297kcal -25%·781mg -51%", "297" in kb.get("txt", "") and "-25%" in kb.get("txt", "") and "781" in nb.get("txt", "") and "-51%" in nb.get("txt", ""), (kb.get("txt"), nb.get("txt")))
        check("v60 라이브 낮은 쪽만 .win (A 0·B 2)", "win" not in ka.get("cls", "") and "win" not in na.get("cls", "") and "win" in kb.get("cls", "") and "win" in nb.get("cls", ""), (ka.get("cls"), kb.get("cls"), nb.get("cls")))
        page.screenshot(path="/workspace/browser/v60_live_oly_pair_ko.png")
    K_ID = "popmie-pokemon-chicken-yuzu-id"
    ck = oly_map(oly_forced(page, 1849)).get(K_ID)
    check("v60 라이브 나트륨 null 팝미 칼로리만", bool(ck) and len(ck.get("chips", [])) == 1 and ck["chips"][0]["k"] == "kcal" and "467" in ck["chips"][0]["txt"], ck)
    N_ID = "mama-ok-rose-high-protein-th"
    o3 = oly_map(oly_forced(page, 55103))
    cn, ch = o3.get(N_ID), o3.get("haemul-eomuk")
    check("v60 라이브 PER100 없음 칩 생략", bool(cn) and cn.get("p100", "") == "" and len(cn.get("chips", [])) == 0, cn)
    check("v60 라이브 상대 칩 있고 .win 없음", bool(ch) and len(ch.get("chips", [])) == 2 and all("win" not in x["cls"] for x in ch["chips"]), ch)
    OLY_LBL = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
    for code in ("en", "zh", "ja", "th", "vi", "es"):
        set_lang(page, code)
        ol = oly_map(oly_forced(page, 331180))
        cl = ol.get(A_ID) or {}
        leaks = [ch for ch in cl.get("p100", "") if "\uac00" <= ch <= "\ud7a3"]
        check("%s 라이브 올림픽 칩 라벨(%s)·한글 누출 0" % (code, OLY_LBL[code]), cl.get("lbl") == OLY_LBL[code] and not leaks and "466" in cl.get("p100", ""), (cl.get("lbl"), leaks[:2]))
        set_lang(page, "ko")
        page.wait_for_timeout(200)
    page.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
    page.wait_for_timeout(300)

    # ---- v59 신규 기능: 100g당 정렬 카드 칩 ----
    page.select_option("#sortSel", "p100kcal")
    page.wait_for_timeout(500)
    sc = sort_info(page)
    check("p100kcal 정렬: 칩 카드 558장", sc["n"] == 558, sc["n"])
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
    check("p100na 정렬: 칩 카드 510장", sc2["n"] == 510, sc2["n"])
    c2 = sc2["cards"].get("koko-curry-udon") or {}
    check("p100na 첫 카드 칩 100g당 412mg -74%",
          c2.get("kind") == "na" and c2.get("lbl") == "100g당" and "412mg" in c2.get("text", "").replace(" ", "")
          and "-74%" in c2.get("text", "") and "down" in c2.get("html", ""), c2.get("text"))
    check("p100na 나트륨 null 팝미 칩 생략", "popmie-pokemon-chicken-yuzu-id" not in sc2["cards"])
    page.screenshot(path="/workspace/browser/v59_live_sort_na_ko.png")

    # 신규 상세: 100g당 지표 있음 (도감 평균 397/1,593·558종) / 두부면 2종·TW 1종은 없음
    for rid, pk, pn in [("gs25-ghwahchun-bul-jjajang", "297", "781"), ("ottogi-yukgaejang-smallcup", "466", "1,587"),
                        ("seven-premium-edamame-salmon-cream-udon", "361", "2,561"), ("seven-premium-ebi-bisque-noodle", "435", "2,312"),
                        ("maruchan-seimen-cup-korean-seafood-chanpon", "341", "2,394"), ("seven-premium-tororo-konbu-ume-udon", "352", "2,916"),
                        ("nissin-cup-noodles-protein-rich-savory-beef-us", "444", "1,931"), ("nissin-cup-noodles-protein-rich-savory-chicken-us", "444", "2,056"),
                        ("haohao-sa-te-hanh-tim-vn", "459", "2,091")]:
        t = open_detail(page, rid)
        f = t.replace(" ", "")
        ok = page.locator("#sheetInner #per100").count() == 1 and pk in f and pn in f and "558종" in t and "397" in f and "1,593" in f
        check("%s 상세: 100g당 %s/%s·도감 평균 397/1,593·558종" % (rid, pk, pn), ok, t[t.find("100g당"):t.find("100g당") + 110].replace("\n", " "))
        close_detail(page)
    for rid in ("chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold", "shuishui-zaoka-numbing-milky-beef-noodle-tw"):
        t = open_detail(page, rid)
        ok = page.locator("#sheetInner #per100").count() == 0
        if rid.startswith("shuishui"):
            ok = ok and "미확인" in t and "NT$79" in t
        else:
            ok = ok and "2,980원" in t
        check("%s 상세: 100g당 지표 없음" % rid, ok, t[:80].replace("\n", " "))
        close_detail(page)

    # v58 회귀: ‘같은 맛, 더 가벼운 선택’ 카드 100g당 지표 칩 (오라면 → 꼬꼬면왕컵 433/+9%·1,533/-4%)
    open_detail(page, "ottogi-oramyeon")
    li = lighter_eval(page)
    c3 = li["cards"].get("paldo-kkokomyeon-wangcup")
    check("v58 회귀: lighter 칩 433kcal·+9%·1,533mg·-4%",
          bool(c3) and c3["has"] and "433kcal" in c3["kcal"].replace(" ", "") and "+9%" in c3["kcal"]
          and "1,533mg" in c3["na"].replace(" ", "") and "-4%" in c3["na"], c3 and (c3["kcal"], c3["na"]))
    close_detail(page)

    # v57 회귀: ‘이 라면이 좋다면’ 칩 (하림 맛나면 381/-4%·1,818/+14%)
    open_detail(page, "harim-matnamyeon")
    s1 = page.evaluate("""() => { const s = document.querySelectorAll('#sheetInner .sims')[0]; if (!s) return ''; return s.innerText.replace(/\\s+/g, ' ').trim(); }""")
    check("v57 회귀: 이 라면이 좋다면 칩 381kcal·-4%·1,818mg·+14%",
          "381" in s1 and "-4%" in s1 and "1,818" in s1 and "+14%" in s1, s1[:160])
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
        ok = sc3["n"] == 510 and labels == {LBL[code]} and not leaks and "412mg" in c4.get("text", "").replace(" ", "") and "-74%" in c4.get("text", "")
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
    mp.goto(BASE + "/?lang=ko&v=60live", wait_until="load")
    mp.wait_for_selector("#grid [data-open]")
    mp.evaluate("""(seed) => {
        const tab = document.querySelector('[data-tab="olympics"]'); if (tab) tab.click();
        const cat = document.querySelector('[data-olycat="all"]'); if (cat) cat.click();
        let st = seed >>> 0; const orig = Math.random;
        Math.random = () => { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
        const sb = document.querySelector('#olyStart'); if (sb) sb.click();
        Math.random = orig;
    }""", 331180)
    mp.wait_for_timeout(500)
    mov = mp.evaluate("""() => {
        const de = document.documentElement;
        const over = [];
        document.querySelectorAll('#olyPlay .oly-p100, #olyPlay .oly-card').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.right > 361 || r.left < -1) over.push([el.className, Math.round(r.left), Math.round(r.right)]);
        });
        return { sw: de.scrollWidth, iw: window.innerWidth, cards: document.querySelectorAll('#olyPlay [data-oly]').length,
                 chips: document.querySelectorAll('#olyPlay .oly-p100').length, over: over.slice(0, 5) };
    }""")
    check("모바일 360px 올림픽 카드·칩 넘침 0", mov["sw"] <= mov["iw"] + 1 and mov["cards"] == 2 and mov["chips"] == 2 and len(mov["over"]) == 0, mov)
    mp.screenshot(path="/workspace/browser/v60_live_oly_360.png")
    mp.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
    mp.wait_for_timeout(350)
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
    check("모바일 360px 정렬 칩(510장) 넘침 0", mob["sw"] <= mob["iw"] + 1 and mob["n"] == 510 and len(mob["over"]) == 0, mob)
    mp.screenshot(path="/workspace/browser/v60_live_sort_na_mobile.png")
    mctx.close()

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
