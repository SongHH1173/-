#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v60 로컬 실렌더 스모크 — 793종(신규 12종: 국내 4 + 일본 4 + 해외 4) ·
라면 올림픽 대결 카드 100g당 지표 비교 칩(낮은 쪽 .win 강조, 나트륨 null 칼로리만,
PER100 없음 생략, 7개국어) · 신규 12종 800×800 로컬 포스터 ·
100g당 지표 558종(평균 397kcal·1,593mg) · 모바일 360px 올림픽 카드·정렬 칩 넘침 0 ·
v59/v58/v57/v56/v54/v53 회귀 · 깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v60_smoke.py
"""
import functools, http.server, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["gs25-ghwahchun-bul-jjajang", "ottogi-yukgaejang-smallcup",
          "chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold"]
NEW_JP = ["seven-premium-edamame-salmon-cream-udon", "seven-premium-ebi-bisque-noodle",
          "maruchan-seimen-cup-korean-seafood-chanpon", "seven-premium-tororo-konbu-ume-udon"]
NEW_OV = ["nissin-cup-noodles-protein-rich-savory-beef-us", "nissin-cup-noodles-protein-rich-savory-chicken-us",
          "haohao-sa-te-hanh-tim-vn", "shuishui-zaoka-numbing-milky-beef-noodle-tw"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

TOTAL = 793
P100_KCAL, P100_NA, P100_N = 397, 1593, 558

fails = []


def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        fails.append(name)


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, "http://127.0.0.1:%d/index.html" % httpd.server_address[1]


def open_detail(page, rid):
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(180)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(100)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(100)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(400)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def reset_all(page):
    page.evaluate("""() => { const sb=document.querySelector('#q'); if(sb){sb.value=''; sb.dispatchEvent(new Event('input',{bubbles:true}));} }""")
    page.wait_for_timeout(150)
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(200)


def sort_chips(page):
    return page.evaluate("""() => {
        const cards = Array.from(document.querySelectorAll('#grid [data-open]'));
        const out = {};
        let n = 0;
        cards.forEach(c => {
            const ch = c.querySelector('.p100-chip');
            if (ch) {
                n++;
                out[c.getAttribute('data-open')] = {
                    html: ch.innerHTML,
                    text: ch.innerText.replace(/\\s+/g, ' ').trim(),
                    kind: ch.getAttribute('data-p100sort') || '',
                    lbl: (ch.querySelector('.p100-chip-t') || {}).innerText || ''
                };
            }
        });
        return { n: n, cards: out };
    }""")


def main():
    httpd, url = serve()
    errors, failed, bad_status = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.on("dialog", lambda d: d.accept())
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = grid_count(page)
        check("도감 793장", n == TOTAL, n)
        check("푸터 v60", "v60" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=60 (4곳)", page.content().count("?v=60") >= 4, page.content().count("?v=60"))
        check("분포 배지 750종 돌파", page.inner_text("#distBadge").strip() == "750종 돌파", page.inner_text("#distBadge"))

        # 신규 12종 카드·로컬 포스터·800×800
        grid_html = page.inner_html("#grid")
        for rid in NEW_IDS:
            ok_card = page.locator('#grid [data-open="%s"]' % rid).count() == 1
            ok_src = ('src="images/%s.jpg"' % rid) in grid_html
            check("신규 카드·로컬 포스터 %s" % rid, ok_card and ok_src)
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)
        dims = page.evaluate("""async (ids) => {
            const out = [];
            for (const id of ids) {
                const im = new Image();
                await new Promise(r => { im.onload = r; im.onerror = r; im.src = 'images/' + id + '.jpg'; });
                out.push([id, im.naturalWidth, im.naturalHeight]);
            }
            return out;
        }""", NEW_IDS)
        bad_dim = [d for d in dims if d[1] != 800 or d[2] != 800]
        check("신규 12종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가 필터: KR 547 · JP 121 · US 29 · TH 18 · ID 20 · TW 16 · 수입 234
        for code, exp in (("KR", 551), ("JP", 125), ("US", 31), ("TH", 18), ("ID", 20), ("TW", 17)):
            page.click('[data-country="%s"]' % code)
            page.wait_for_timeout(220)
            c = grid_count(page)
            check("국가 필터 %s %d종" % (code, exp), c == exp, c)
            reset_all(page)
        page.click('[data-origin="import"]')
        page.wait_for_timeout(250)
        c = grid_count(page)
        check("수입·해외 필터 242종", c == 242, c)
        reset_all(page)

        # 100g당 평균(분포 패널) — 549종 평균 397kcal·1,584mg
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(300)
        pb = page.inner_text("#distBody").replace("\n", " ")
        check("분포 100g당 평균 558종·397kcal·1,593mg",
              "558종" in pb and "397" in pb and "1,593" in pb, pb[:300])
        kr_row = page.evaluate("""() => { const b=document.querySelector('#distP100 [data-country="KR"]'); return b?b.innerText.replace(/\\s+/g,' '):''; }""")
        check("국가별 100g당 평균 KR 356종 384/1,350", "356종" in kr_row and "384" in kr_row and "1,350" in kr_row, kr_row[:160])
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(200)

        # 신규 상세: 가격·kcal·나트륨·중량·100g당·출시일 / 미확인 항목
        det = [
            ("gs25-ghwahchun-bul-jjajang", ["1,950원", "475", "1,250", "160g", "297", "781"]),
            ("ottogi-yukgaejang-smallcup", ["1,200원", "485", "1,650", "104g", "466", "1,587"]),
            ("chungjungone-kongdambaek-plus", ["2,980원", "85", "75", "150g", "2026.09.02"]),
            ("chungjungone-kongdambaek-gold", ["2,980원", "30", "85", "150g", "2025.07.23"]),
            ("seven-premium-edamame-salmon-cream-udon", ["171엔", "238", "1,690", "66g", "2026.11.17", "361", "2,561"]),
            ("seven-premium-ebi-bisque-noodle", ["171엔", "296", "1,572", "68g", "2026.11.24", "435", "2,312"]),
            ("maruchan-seimen-cup-korean-seafood-chanpon", ["314엔", "375", "2,633", "110g", "2026.11.23", "341", "2,394"]),
            ("seven-premium-tororo-konbu-ume-udon", ["171엔", "218", "1,808", "62g", "2026.06.09", "352", "2,916"]),
            ("nissin-cup-noodles-protein-rich-savory-beef-us", ["$1.57", "320", "1,390", "72g", "444", "1,931"]),
            ("nissin-cup-noodles-protein-rich-savory-chicken-us", ["$1.33", "320", "1,480", "72g", "444", "2,056"]),
            ("haohao-sa-te-hanh-tim-vn", ["4,600₫", "344", "1,568", "75g", "459", "2,091"]),
            ("shuishui-zaoka-numbing-milky-beef-noodle-tw", ["NT$79", "79", "미확인"]),
        ]
        no_p100 = {"chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold", "shuishui-zaoka-numbing-milky-beef-noodle-tw"}
        na_null = {"popmie-pokemon-chicken-yuzu-id"}
        for rid, toks in det:
            txt = open_detail(page, rid)
            flat = txt.replace("\n", " ")
            miss = [t for t in toks if t not in flat]
            check("신규 상세 %s 표기" % rid, not miss, miss)
            has_p100 = page.locator("#sheetInner #per100").count() == 1
            check("신규 상세 %s 100g당 블록 %s" % (rid, "없음" if rid in no_p100 else "있음"),
                  (not has_p100) if rid in no_p100 else has_p100)
            if rid in na_null:
                check("신규 상세 %s 나트륨 행 없음" % rid, page.locator('#sheetInner #per100 [data-p100="na"]').count() == 0)
            close_detail(page)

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
            pg.wait_for_timeout(300)
            return pg.evaluate("""() => Array.from(document.querySelectorAll('#olyPlay [data-oly]')).map(c => {
                const p = c.querySelector('.oly-p100');
                const chips = Array.from(c.querySelectorAll('.oly-p100-i')).map(x => ({
                    k: x.getAttribute('data-olyp100'), cls: x.className, txt: x.innerText.replace(/\s+/g, ' ').trim()
                }));
                const lbl = c.querySelector('.oly-p100-t');
                return { id: c.getAttribute('data-oly'), p100: p ? p.innerText.replace(/\s+/g, ' ').trim() : '',
                         lbl: lbl ? lbl.innerText.trim() : '', chips: chips };
            })""")

        def by_id(cards):
            return {c["id"]: c for c in cards}

        def chip_of(card, key):
            for ch in card.get("chips", []):
                if ch["k"] == key:
                    return ch
            return {}

        A_ID, B_ID = "ottogi-yukgaejang-smallcup", "gs25-ghwahchun-bul-jjajang"
        oc = by_id(oly_forced(page, 331180))
        ca, cb = oc.get(A_ID), oc.get(B_ID)
        check("v60 올림픽 대진(시드 331180) A·B 카드", bool(ca and cb), list(oc.keys()))
        if ca and cb:
            ka, na = chip_of(ca, "kcal"), chip_of(ca, "na")
            kb, nb = chip_of(cb, "kcal"), chip_of(cb, "na")
            check("v60 올림픽 A 카드 466kcal +17%·1,587mg ±0%", "100g당" in ca.get("lbl", "") and "466" in ka.get("txt", "") and "+17%" in ka.get("txt", "") and "1,587" in na.get("txt", "") and "±0%" in na.get("txt", ""), (ka.get("txt"), na.get("txt")))
            check("v60 올림픽 B 카드 297kcal -25%·781mg -51%", "297" in kb.get("txt", "") and "-25%" in kb.get("txt", "") and "781" in nb.get("txt", "") and "-51%" in nb.get("txt", ""), (kb.get("txt"), nb.get("txt")))
            check("v60 올림픽 낮은 쪽만 .win (A 0개·B 2개)", "win" not in ka.get("cls", "") and "win" not in na.get("cls", "") and "win" in kb.get("cls", "") and "win" in nb.get("cls", ""), (ka.get("cls"), kb.get("cls"), nb.get("cls")))
            page.screenshot(path=os.path.join(SHOTS, "v60_oly_pair_ko.png"))

        K_ID = "popmie-pokemon-chicken-yuzu-id"
        o2 = by_id(oly_forced(page, 1849))
        ck = o2.get(K_ID)
        check("v60 올림픽 나트륨 null 팝미: 칼로리만", bool(ck) and len(ck.get("chips", [])) == 1 and ck["chips"][0]["k"] == "kcal" and "467" in ck["chips"][0]["txt"], ck)

        N_ID = "mama-ok-rose-high-protein-th"
        o3 = by_id(oly_forced(page, 55103))
        cn, ch = o3.get(N_ID), o3.get("haemul-eomuk")
        check("v60 올림픽 PER100 없음 맘스 OK: 칩 생략", bool(cn) and cn.get("p100", "") == "" and len(cn.get("chips", [])) == 0, cn)
        check("v60 올림픽 상대(해물어묵) 칩 있고 .win 없음", bool(ch) and len(ch.get("chips", [])) == 2 and all("win" not in x["cls"] for x in ch["chips"]), ch)

        # 7개국어: 라벨 번역 · 한글 누출 0
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            ol = by_id(oly_forced(page, 331180))
            cl = ol.get(A_ID) or {}
            leaks = re.findall(r"[\uac00-\ud7a3]+", cl.get("p100", ""))
            check("%s 올림픽 칩 라벨 '%s'·한글 누출 0" % (code, sLang[code]), cl.get("lbl") == sLang[code] and not leaks and "466" in cl.get("p100", ""), (cl.get("lbl"), leaks[:2]))
            if code in ("en", "ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v60_oly_pair_%s.png" % code))
            set_lang(page, "ko")
            page.wait_for_timeout(150)
        page.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        page.wait_for_timeout(300)

        # ---- v59 신규 기능: 100g당 정렬 카드 칩 ----
        page.select_option("#sortSel", "p100kcal")
        page.wait_for_timeout(400)
        sc = sort_chips(page)
        check("v59 p100kcal 정렬: 칩 카드 558장", sc["n"] == 558 and sc["n"] == P100_N, sc["n"])
        c1 = sc["cards"].get("ottogi-chik-naengmyeon") or {}
        check("v59 p100kcal 첫 카드 칩 '100g당 106kcal -73%'",
              c1.get("kind") == "kcal" and c1.get("lbl") == "100g당" and "106kcal" in c1.get("text", "").replace(" ", "")
              and "-73%" in c1.get("text", "") and "down" in c1.get("html", ""), c1.get("text"))
        py = sc["cards"].get("popmie-pokemon-chicken-yuzu-id") or {}
        check("v59 p100kcal 팝미 칩 '100g당 467kcal +18%'",
              py.get("kind") == "kcal" and "467kcal" in py.get("text", "").replace(" ", "") and "+18%" in py.get("text", "") and "up" in py.get("html", ""), py.get("text"))
        check("v59 p100kcal PER100 없는 항목 칩 생략", "mama-ok-rose-high-protein-th" not in sc["cards"])
        page.screenshot(path=os.path.join(SHOTS, "v59_sort_kcal_ko.png"))

        page.select_option("#sortSel", "p100na")
        page.wait_for_timeout(400)
        sc2 = sort_chips(page)
        check("v59 p100na 정렬: 칩 카드 510장", sc2["n"] == 510, sc2["n"])
        c2 = sc2["cards"].get("koko-curry-udon") or {}
        check("v59 p100na 첫 카드 칩 '100g당 412mg -74%'",
              c2.get("kind") == "na" and c2.get("lbl") == "100g당" and "412mg" in c2.get("text", "").replace(" ", "")
              and "-74%" in c2.get("text", "") and "down" in c2.get("html", ""), c2.get("text"))
        check("v59 p100na 나트륨 null 팝미 칩 생략", "popmie-pokemon-chicken-yuzu-id" not in sc2["cards"])
        check("v59 p100na PER100 없는 항목 칩 생략", "mama-ok-rose-high-protein-th" not in sc2["cards"])
        page.screenshot(path=os.path.join(SHOTS, "v59_sort_na_ko.png"))

        # 6개 외언어: 라벨 번역·한글 누출 0 (p100na 정렬 유지)
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            page.wait_for_timeout(250)
            sc3 = sort_chips(page)
            labels = set(v["lbl"] for v in sc3["cards"].values())
            leaks = [v["text"] for v in sc3["cards"].values() if re.search(r"[\uac00-\ud7a3]", v["text"])]
            check("%s 정렬 칩 라벨 '%s'·한글 누출 0" % (code, sLang[code]),
                  sc3["n"] == 510 and labels == {sLang[code]} and not leaks, (sc3["n"], list(labels)[:2], leaks[:2]))
            if code in ("en", "ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v59_sort_na_%s.png" % code))
            set_lang(page, "ko")
            page.wait_for_timeout(200)

        page.select_option("#sortSel", "default")
        page.wait_for_timeout(300)
        check("v59 기본 정렬 복귀 시 칩 0", page.locator("#grid .p100-chip, #grid .p100-flag").count() == 0)

        # ---- v58 회귀: ‘같은 맛, 더 가벼운 선택’ 카드 100g당 지표 칩 (오라면 → 꼬꼬면왕컵 433/+9%·1,533/-3%, 미역국컵 392/-1%·1,717/+8%) ----
        open_detail(page, "ottogi-oramyeon")
        lh = page.evaluate("""() => {
            const ss = document.querySelectorAll('#sheetInner .sims');
            const s = ss[ss.length - 1];
            if (!s) return {};
            const o = {};
            s.querySelectorAll('button.sim').forEach(b => {
                o[b.getAttribute('data-sim')] = {
                    kcal: b.querySelector('[data-simp100="kcal"]') ? b.querySelector('[data-simp100="kcal"]').innerText.replace(/\\s+/g, ' ').trim() : '',
                    na: b.querySelector('[data-simp100="na"]') ? b.querySelector('[data-simp100="na"]').innerText.replace(/\\s+/g, ' ').trim() : ''
                };
            });
            return o;
        }""")
        a = lh.get("paldo-kkokomyeon-wangcup") or {}
        b = lh.get("miyeokguk-cup") or {}
        check("v58 회귀: lighter 칩 433/+9%·1,533/-4%", "433" in a.get("kcal", "") and "+9%" in a.get("kcal", "") and "1,533" in a.get("na", "") and "-4%" in a.get("na", ""), a)
        check("v58 회귀: lighter 칩 392/-1%·1,717/+8%", "392" in b.get("kcal", "") and "-1%" in b.get("kcal", "") and "1,717" in b.get("na", "") and "+8%" in b.get("na", ""), b)
        close_detail(page)

        # 5) v57 회귀: ‘이 라면이 좋다면’ 카드 100g당 칩 (하림 맛나면)
        open_detail(page, "harim-matnamyeon")
        sim1 = page.evaluate("""() => {
            const s = document.querySelectorAll('#sheetInner .sims')[0];
            const b = s ? Array.from(s.querySelectorAll('button.sim')).find(x => x.querySelector('[data-simp100="1"]')) : null;
            return b ? { kcal: (b.querySelector('[data-simp100="kcal"]')||{}).innerText||'', na: (b.querySelector('[data-simp100="na"]')||{}).innerText||'' } : null;
        }""")
        kt = (sim1 or {}).get("kcal", "").replace("\n", " ")
        nt = (sim1 or {}).get("na", "").replace("\n", " ")
        check("v57 회귀: sim 칩 381kcal(-4%)·1,818mg(+14%)", "381" in kt and "-4%" in kt and "1,818" in nt and "+14%" in nt, (kt, nt))
        close_detail(page)

        # 6) v56 회귀: TOP 5 100g당 평균 요약 줄 418kcal(+5%)·1,256mg(-21%)
        page.click('[data-tab="top5"]')
        page.wait_for_timeout(300)
        if page.locator("#t5Clear").count() and page.locator("#t5Clear").is_visible() and page.locator("#t5Clear").is_enabled():
            page.click("#t5Clear")
            page.wait_for_timeout(200)
        if not page.locator("#t5Picker").is_visible():
            page.click("#t5Add")
            page.wait_for_timeout(250)
        for rid in ("seven-select-squid-alive-bokkeum-myeon", "gs25-teumsae-bigim-myeon"):
            bp = page.locator('#t5Picker [data-t5pick="%s"]' % rid)
            bp.scroll_into_view_if_needed()
            bp.click()
            page.wait_for_timeout(200)
        if page.locator("#t5PickClose").count() and page.locator("#t5PickClose").is_visible():
            page.click("#t5PickClose")
            page.wait_for_timeout(200)
        t5 = page.inner_text("#t5P100").replace("\n", " ").replace(" ", "")
        check("v56 회귀: TOP5 418kcal·+5%·1,256mg·-21%·2종", "418kcal" in t5 and "+5%" in t5 and "1,256mg" in t5 and "-21%" in t5 and "2종" in t5, t5)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(250)

        # 7) v54 회귀: 국가 필터 KR 요약 줄 551종·384kcal·1,350mg·356종
        page.click('[data-country="KR"]')
        page.wait_for_timeout(300)
        ls = page.inner_text("#listSum").replace("\n", " ")
        lsf = ls.replace(" ", "")
        check("v54 회귀: KR 요약 줄 551종·384kcal·1,350mg·356종",
              "551종" in ls and "384" in lsf and "1,350" in lsf and "356종" in lsf, ls[:220])
        reset_all(page)

        # 8) v53 회귀: 상세 ‘같은 국가 평균 대비’ (오뚜기 로제 vs KR 384/1,350 → -21%/+15%)
        txt = open_detail(page, "ottogi-light-cupnoodle-rose")
        flat = txt.replace("\n", " ")
        check("v53 회귀: 한국 평균 대비 384·1,350·-21%·+15%", "384" in flat and "1,350" in flat and "-21%" in flat and "+15%" in flat, flat[flat.find("평균 대비") - 20: flat.find("평균 대비") + 160])
        close_detail(page)

        # 9) 비한국어 화면 한글 누출 0 (신규 상세 설명·정렬 칩·그리드 카드명) 6개 언어
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            leaks = []
            for rid in ("gs25-ghwahchun-bul-jjajang", "seven-premium-edamame-salmon-cream-udon", "haohao-sa-te-hanh-tim-vn", "shuishui-zaoka-numbing-milky-beef-noodle-tw"):
                open_detail(page, rid)
                dseg = page.evaluate("""() => { const d=document.querySelector('#sheetInner .d-desc'); return d?d.innerText:''; }""")
                d = re.search(r"[\uac00-\ud7a3]+", dseg)
                if d:
                    leaks.append((rid, d.group(0)))
                close_detail(page)
            card_txt = page.inner_text("#grid")
            d2 = re.findall(r"[\uac00-\ud7a3]+", card_txt)
            check("%s 화면 신규 상세·카드 한글 누출 0" % code, not leaks and not d2, (leaks[:2], d2[:3]))
            set_lang(page, "ko")

        # 10) 모바일 360px: 정렬 칩 카드 가로 넘침 0
        m = browser.new_context(viewport={"width": 360, "height": 780}, is_mobile=True, has_touch=True)
        mp = m.new_page()
        mp.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        mp.on("requestfailed", lambda r: failed.append(r.url))
        mp.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        # v60 모바일 360px: 올림픽 대결 카드 100g당 칩 가로 넘침 0
        mp.evaluate("""(seed) => {
            const tab = document.querySelector('[data-tab="olympics"]'); if (tab) tab.click();
            const cat = document.querySelector('[data-olycat="all"]'); if (cat) cat.click();
            let st = seed >>> 0; const orig = Math.random;
            Math.random = () => { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
            const sb = document.querySelector('#olyStart'); if (sb) sb.click();
            Math.random = orig;
        }""", 331180)
        mp.wait_for_timeout(400)
        ov_oly = mp.evaluate("""() => {
            const de = document.documentElement;
            const bad = [];
            document.querySelectorAll('#olyPlay .oly-p100, #olyPlay .oly-card').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.right > 361 || r.left < -1) bad.push([el.className, Math.round(r.left), Math.round(r.right)]);
            });
            const cards = document.querySelectorAll('#olyPlay [data-oly]').length;
            const chips = document.querySelectorAll('#olyPlay .oly-p100').length;
            return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 5), cards: cards, chips: chips };
        }""")
        check("모바일 360px 올림픽 카드·칩 넘침 0", ov_oly["sw"] <= 361 and ov_oly["cw"] <= 361 and len(ov_oly["bad"]) == 0 and ov_oly["cards"] == 2 and ov_oly["chips"] == 2, ov_oly)
        mp.screenshot(path=os.path.join(SHOTS, "v60_oly_360.png"))
        mp.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        mp.wait_for_timeout(300)
        mp.select_option("#sortSel", "p100kcal")
        mp.wait_for_timeout(500)
        ov = mp.evaluate("""() => {
            const de = document.documentElement;
            const bad = [];
            document.querySelectorAll('#grid .p100-chip').forEach(ch => {
                const r = ch.getBoundingClientRect();
                if (r.right > 361 || r.left < -1) bad.push([ch.getAttribute('data-p100sort'), Math.round(r.left), Math.round(r.right)]);
            });
            return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 5), chips: document.querySelectorAll('#grid .p100-chip').length };
        }""")
        check("모바일 360px 가로 넘침 0", ov["sw"] <= 361 and ov["cw"] <= 361 and len(ov["bad"]) == 0, ov)
        check("모바일 360px p100kcal 칩 558장", ov["chips"] == 558, ov["chips"])
        mp.select_option("#sortSel", "p100na")
        mp.wait_for_timeout(500)
        ov2 = mp.evaluate("""() => {
            const de = document.documentElement;
            const bad = [];
            document.querySelectorAll('#grid .p100-chip').forEach(ch => {
                const r = ch.getBoundingClientRect();
                if (r.right > 361 || r.left < -1) bad.push([ch.getAttribute('data-p100sort'), Math.round(r.left), Math.round(r.right)]);
            });
            return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 5), chips: document.querySelectorAll('#grid .p100-chip').length };
        }""")
        check("모바일 360px p100na 칩 510장·넘침 0", ov2["sw"] <= 361 and len(ov2["bad"]) == 0 and ov2["chips"] == 510, ov2)
        mp.screenshot(path=os.path.join(SHOTS, "v59_sort_na_mobile.png"))
        m.close()

        # 깨진 이미지 0
        page.wait_for_timeout(300)
        broken = page.evaluate("""() => Array.from(document.images).filter(im => im.complete && im.naturalWidth === 0).map(im => im.getAttribute('src'))""")
        check("깨진 이미지 0", len(broken) == 0, broken[:5])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("요청 실패 0", len(failed) == 0, failed[:3])
        check("4xx·5xx 응답 0", len(bad_status) == 0, bad_status[:3])

        browser.close()
    httpd.shutdown()
    print("\nSMOKE RESULT:", "PASS" if not fails else "FAIL %d: %s" % (len(fails), fails[:10]))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
