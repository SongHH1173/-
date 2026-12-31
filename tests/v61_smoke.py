#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v61 로컬 실렌더 스모크 — 806종(신규 13종: 국내 4 + 일본 4 + 해외 5) ·
800종 돌파 배지 · 라면 올림픽 우승 결과 카드·최근 우승 기록 100g당 지표 칩(대결 카드 회귀 포함,
나트륨 null 칼로리만·PER100 없음 생략·7개국어) · 신규 13종 800×800 로컬 포스터 ·
100g당 지표 570종(평균 397kcal·1,595mg) · 모바일 360px 우승 카드·기록 줄·정렬 칩 넘침 0 ·
v60/v59/v58/v57/v56/v54/v53 회귀 · 깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v61_smoke.py
"""
import functools, http.server, math, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["nongshim-shin-cup-newyear-2027", "gs25-bonjang-buldak-udon",
          "samyang-basil-cream-buldak-udon", "gs25-bonjang-instant-spicy-udon"]
NEW_JP = ["acecook-omotenashi-kuroshichimi-chukasoba", "acecook-omotenashi-kuroshichimi-udon",
          "sanyo-cupstar-karaguchi-onomichi-chukasoba", "sanyo-newtantan-misotan-tatebig"]
NEW_OV = ["waiwai-wow-moopad-cumin-th", "waiwai-wow-pork-ribs-black-pepper-th",
          "waiwai-wow-spicy-crispy-chicken-th", "haohao-mixao-tom-xao-chua-ngot-vn",
          "weilih-yiduzan-cilantro-beef-noodle-tw"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

TOTAL = 806
P100_KCAL, P100_NA, P100_N, P100_NA_N = 397, 1595, 570, 522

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
        check("도감 806장", n == TOTAL, n)
        check("푸터 v61", "v61" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=61 (4곳)", page.content().count("?v=61") >= 4, page.content().count("?v=61"))
        check("분포 배지 800종 돌파", page.inner_text("#distBadge").strip() == "800종 돌파", page.inner_text("#distBadge"))

        # 신규 13종 카드·로컬 포스터·800×800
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
        check("신규 13종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가 필터: KR 547 · JP 121 · US 29 · TH 18 · ID 20 · TW 16 · 수입 234
        for code, exp in (("KR", 555), ("JP", 129), ("US", 31), ("TH", 21), ("ID", 20), ("TW", 18)):
            page.click('[data-country="%s"]' % code)
            page.wait_for_timeout(220)
            c = grid_count(page)
            check("국가 필터 %s %d종" % (code, exp), c == exp, c)
            reset_all(page)
        page.click('[data-origin="import"]')
        page.wait_for_timeout(250)
        c = grid_count(page)
        check("수입·해외 필터 251종", c == 251, c)
        reset_all(page)

        # 100g당 평균(분포 패널) — 549종 평균 397kcal·1,584mg
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(300)
        pb = page.inner_text("#distBody").replace("\n", " ")
        check("분포 100g당 평균 570종·397kcal·1,595mg",
              "570종" in pb and "397" in pb and "1,595" in pb, pb[:300])
        kr_row = page.evaluate("""() => { const b=document.querySelector('#distP100 [data-country="KR"]'); return b?b.innerText.replace(/\\s+/g,' '):''; }""")
        check("국가별 100g당 평균 KR 360종 382/1,347", "360종" in kr_row and "382" in kr_row and "1,347" in kr_row, kr_row[:160])
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(200)

        # 신규 상세: 가격·kcal·나트륨·중량·100g당·출시일 / 미확인 항목
        det = [
            ("nongshim-shin-cup-newyear-2027", ["1,375원", "300", "1,290", "65g", "2027.01.04", "462", "1,985"]),
            ("gs25-bonjang-buldak-udon", ["2,900원", "400", "2,000", "239g", "167", "837"]),
            ("samyang-basil-cream-buldak-udon", ["3,600원", "385", "1,150", "213.5g", "180", "539", "전자레인지"]),
            ("gs25-bonjang-instant-spicy-udon", ["2,900원", "250", "1,731", "164.5g", "152", "1,052"]),
            ("acecook-omotenashi-kuroshichimi-chukasoba", ["255엔", "246", "1,140", "57g", "2026.11.02", "432", "2,000"]),
            ("acecook-omotenashi-kuroshichimi-udon", ["255엔", "254", "1,454", "57g", "2026.11.02", "446", "2,551"]),
            ("sanyo-cupstar-karaguchi-onomichi-chukasoba", ["236엔", "286", "1,886", "64g", "2026.11.02", "447", "2,947"]),
            ("sanyo-newtantan-misotan-tatebig", ["271엔", "392", "2,672", "96g", "2026.11.02", "408", "2,783"]),
            ("waiwai-wow-moopad-cumin-th", ["฿10", "340", "1,150", "72g", "472", "1,597"]),
            ("waiwai-wow-pork-ribs-black-pepper-th", ["฿10", "330", "1,270", "72g", "458", "1,764"]),
            ("waiwai-wow-spicy-crispy-chicken-th", ["฿11", "72g", "미확인"]),
            ("haohao-mixao-tom-xao-chua-ngot-vn", ["4,600₫", "361", "968", "75g", "481", "1,291"]),
            ("weilih-yiduzan-cilantro-beef-noodle-tw", ["NT$44", "544", "2,242", "185g", "2026.04.20", "294", "1,212"]),
        ]
        no_p100 = {"waiwai-wow-spicy-crispy-chicken-th"}
        for rid, toks in det:
            txt = open_detail(page, rid)
            flat = txt.replace("\n", " ")
            miss = [t for t in toks if t not in flat]
            check("신규 상세 %s 표기" % rid, not miss, miss)
            has_p100 = page.locator("#sheetInner #per100").count() == 1
            check("신규 상세 %s 100g당 블록 %s" % (rid, "없음" if rid in no_p100 else "있음"),
                  (not has_p100) if rid in no_p100 else has_p100)
            close_detail(page)

        # ---- 올림픽 100g당 지표 칩: 대결 카드(v60 회귀) · 우승 카드·최근 우승 기록(v61 신규) ----
        KT, NT = 397, 1595

        page.evaluate("""() => {
          window.__olyStart = (seed) => {
            const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click();
            const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click();
            const t = document.querySelector('[data-tab="olympics"]'); if (t) t.click();
            const c = document.querySelector('[data-olycat="all"]'); if (c) c.click();
            const s8 = document.querySelector('[data-olysize="8"]'); if (s8) s8.click();
            let st = seed >>> 0; const orig = Math.random;
            Math.random = () => { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
            const sb = document.querySelector('#olyStart'); if (sb) sb.click();
            Math.random = orig;
          };
          window.__olyCards = () => Array.from(document.querySelectorAll('#olyPlay [data-oly]')).map(c => {
            const p = c.querySelector('.oly-p100');
            const chips = Array.from(c.querySelectorAll('.oly-p100-i')).map(x => ({ k: x.getAttribute('data-olyp100'), cls: x.className, dcls: (x.querySelector('.dp100-d') || {}).className || '', txt: x.innerText.replace(/\\s+/g, ' ').trim() }));
            const lbl = c.querySelector('.oly-p100-t');
            return { id: c.getAttribute('data-oly'), p100: p ? p.innerText.replace(/\\s+/g, ' ').trim() : '', lbl: lbl ? lbl.innerText.trim() : '', chips: chips };
          });
        }""")

        def oly_find(mode, max_seed=300):
            return page.evaluate("""(args) => {
              const has = (c, k) => c.chips.some(x => x.k === k);
              for (let seed = 1; seed <= args.maxSeed; seed++) {
                window.__olyStart(seed);
                const cs = window.__olyCards();
                if (cs.length < 2) continue;
                const a = cs[0], b = cs[1];
                if (args.mode === 'both' && has(a, 'kcal') && has(a, 'na') && has(b, 'kcal') && has(b, 'na')) return { seed: seed, cards: cs };
                if (args.mode === 'konly' && ((has(a, 'kcal') && !has(a, 'na')) || (has(b, 'kcal') && !has(b, 'na')))) return { seed: seed, cards: cs };
                if (args.mode === 'none' && ((a.p100 === '' && has(b, 'kcal')) || (b.p100 === '' && has(a, 'kcal')))) return { seed: seed, cards: cs };
              }
              return null;
            }""", {"mode": mode, "maxSeed": max_seed})

        def parse_chip(txt):
            t = (txt or "").replace(" ", "")
            m = re.match(r"^([\d,]+)(kcal|mg)", t)
            v = int(m.group(1).replace(",", "")) if m else None
            dm = re.search(r"(\+\d+%|-\d+%|±0%)", t)
            return v, (dm.group(1) if dm else "")

        def exp_delta(v, avg):
            d = int(math.floor((v - avg) / avg * 100 + 0.5))
            if d == 0:
                return "±0%", "same"
            return ("+%d%%" % d, "up") if d > 0 else ("%d%%" % d, "down")

        def chip_of(card, key):
            for ch in card.get("chips", []):
                if ch["k"] == key:
                    return ch
            return {}

        rb = oly_find("both")
        check("올림픽 대결 카드: 두 카드 모두 kcal·나트륨 칩인 대진(시드 탐색)", bool(rb), rb and rb["seed"])
        if rb:
            ca, cb = rb["cards"][0], rb["cards"][1]
            for tag, c in (("A", ca), ("B", cb)):
                kc, nc = chip_of(c, "kcal"), chip_of(c, "na")
                kv, kd = parse_chip(kc.get("txt", ""))
                nv, nd = parse_chip(nc.get("txt", ""))
                ek, ekc = exp_delta(kv, KT) if kv else ("", "")
                en2, enc = exp_delta(nv, NT) if nv else ("", "")
                check("올림픽 대결 %s 카드 100g당 라벨·값(%s kcal · %s mg)" % (tag, kv, nv),
                      c.get("lbl") == "100g당" and kv is not None and nv is not None, c.get("p100", "")[:80])
                check("올림픽 대결 %s 카드 도감 평균 대비 ±%% (%s / %s)" % (tag, kd, nd),
                      kd == ek and nd == en2 and ekc in kc.get("dcls", "") and enc in nc.get("dcls", ""), (kc.get("cls"), nc.get("cls")))
            ka, kb = chip_of(ca, "kcal"), chip_of(cb, "kcal")
            akv, _ = parse_chip(ka.get("txt", ""))
            bkv, _ = parse_chip(kb.get("txt", ""))
            check("올림픽 대결 낮은 쪽만 .win (kcal %s vs %s)" % (akv, bkv),
                  (("win" in ka.get("cls", "")) and not ("win" in kb.get("cls", ""))) if akv < bkv else ((("win" in kb.get("cls", "")) and not ("win" in ka.get("cls", ""))) if bkv < akv else ("win" not in ka.get("cls", "") and "win" not in kb.get("cls", ""))),
                  (ka.get("cls"), kb.get("cls")))
            na_a, na_b = chip_of(ca, "na"), chip_of(cb, "na")
            anv, _ = parse_chip(na_a.get("txt", ""))
            bnv, _ = parse_chip(na_b.get("txt", ""))
            check("올림픽 대결 낮은 쪽만 .win (나트륨 %s vs %s)" % (anv, bnv),
                  (("win" in na_a.get("cls", "")) and not ("win" in na_b.get("cls", ""))) if anv < bnv else ((("win" in na_b.get("cls", "")) and not ("win" in na_a.get("cls", ""))) if bnv < anv else ("win" not in na_a.get("cls", "") and "win" not in na_b.get("cls", ""))),
                  (na_a.get("cls"), na_b.get("cls")))
            page.screenshot(path=os.path.join(SHOTS, "v61_oly_pair_ko.png"))

        rk = oly_find("konly")
        check("올림픽 대결: 나트륨 null 카드(칼로리만) 대진 찾음", bool(rk), rk and rk["seed"])
        if rk:
            kcs = [c for c in rk["cards"] if chip_of(c, "kcal") and not chip_of(c, "na")]
            kc = kcs[0] if kcs else {}
            kv, kd = parse_chip(chip_of(kc, "kcal").get("txt", ""))
            check("올림픽 대결 나트륨 null: 칼로리 칩 1개·구분점 없음", len(kc.get("chips", [])) == 1 and kv is not None and kd == exp_delta(kv, KT)[0] and "-" not in kc.get("p100", ""), kc)

        rn = oly_find("none")
        check("올림픽 대결: PER100 없는 카드 대진 찾음", bool(rn), rn and rn["seed"])
        if rn:
            none_c = [c for c in rn["cards"] if c.get("p100", "") == "" and not c.get("chips")]
            other_c = [c for c in rn["cards"] if len(c.get("chips", [])) > 0]
            check("올림픽 대결 PER100 없음: 칩 생략", len(none_c) == 1, [c["id"] for c in rn["cards"]])
            check("올림픽 대결 상대 카드: 칩 있고 .win 없음", len(other_c) == 1 and all("win" not in x["cls"] for x in other_c[0]["chips"]), other_c and other_c[0]["chips"])

        # ---- v61: 우승 결과 카드 + 최근 우승 기록 100g당 지표 칩 ----
        win = page.evaluate("""(seed) => {
          window.__olyStart(seed);
          for (let g = 0; g < 30; g++) {
            const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]'));
            if (!cs.length) break;
            cs[0].click();
          }
          const w = document.querySelector('#olyWin');
          const wrap = w.querySelector('.oly-winp100');
          const chips = Array.from(w.querySelectorAll('.oly-p100-i')).map(x => ({ k: x.getAttribute('data-olyp100'), cls: x.className, dcls: (x.querySelector('.dp100-d') || {}).className || '', txt: x.innerText.replace(/\\s+/g, ' ').trim() }));
          const lbl = w.querySelector('.oly-p100-t');
          const nm = w.querySelector('.oly-winname');
          let order = false;
          if (wrap) { const b = w.querySelector('.oly-winbrand'), m = w.querySelector('.oly-winmeta'); if (b && m) { const r1 = b.getBoundingClientRect(), r2 = wrap.getBoundingClientRect(), r3 = m.getBoundingClientRect(); order = r1.bottom <= r2.top + 2 && r2.bottom <= r3.top + 2; } }
          return { wrap: !!wrap, chips: chips, lbl: lbl ? lbl.innerText.trim() : '', name: nm ? nm.innerText.trim() : '', order: order };
        }""", rb["seed"] if rb else 1)
        check("v61 우승 카드: 100g당 칩 래퍼·라벨·브랜드–메타 사이", win["wrap"] and win["lbl"] == "100g당" and win["order"] and len(win["chips"]) >= 1, win)
        win_chips = {x["k"]: x for x in win["chips"]}
        for key, avgv in (("kcal", KT), ("na", NT)):
            if key not in win_chips:
                continue
            v, d = parse_chip(win_chips[key]["txt"])
            ex, exc = exp_delta(v, avgv) if v else ("", "")
            check("v61 우승 카드 %s 칩 값·±%% (%s %s)" % (key, v, d), v is not None and d == ex and exc in win_chips[key].get("dcls", ""), win_chips[key])
        check("v61 우승 카드 칩 .win 없음(대결 상대 없음)", all("win" not in x["cls"] for x in win["chips"]), [x["cls"] for x in win["chips"]])
        page.screenshot(path=os.path.join(SHOTS, "v61_oly_win_ko.png"))
        page.click("#olyWin [data-olydetail]")
        page.wait_for_timeout(350)
        dvals = page.evaluate("""() => { const k = document.querySelector('#sheetInner [data-p100="kcal"] .d-p100-v b'); const n = document.querySelector('#sheetInner [data-p100="na"] .d-p100-v b'); const t = document.querySelector('#dTitle'); return { kcal: k ? k.innerText.trim() : '', na: n ? n.innerText.trim() : '', title: t ? t.innerText.trim() : '' }; }""")
        wk, _ = parse_chip(win_chips.get("kcal", {}).get("txt", ""))
        wn, _ = parse_chip(win_chips.get("na", {}).get("txt", ""))
        same_title = dvals["title"] == win["name"]
        same_k = (wk is not None and dvals["kcal"] == "{:,}".format(wk))
        same_n = (wn is None and dvals["na"] == "") or (wn is not None and dvals["na"] == "{:,}".format(wn))
        check("v61 우승 카드 칩 = 상세 100g당 값 · 이름 일치", same_title and same_k and same_n, (dvals, win["name"], wk, wn))
        close_detail(page)
        page.click("#olyWin [data-olyother]")
        page.wait_for_timeout(350)
        hist = page.evaluate("""() => {
          const rows = Array.from(document.querySelectorAll('#olyHist .oly-row'));
          const r = rows[0];
          if (!r) return null;
          const chips = Array.from(r.querySelectorAll('.oly-p100-i')).map(x => ({ k: x.getAttribute('data-olyp100'), cls: x.className, dcls: (x.querySelector('.dp100-d') || {}).className || '', txt: x.innerText.replace(/\\s+/g, ' ').trim() }));
          const lbl = r.querySelector('.oly-p100-t');
          const nm = r.querySelector('.nm');
          return { n: rows.length, chips: chips, lbl: lbl ? lbl.innerText.trim() : '', name: nm ? nm.innerText.trim() : '' };
        }""")
        check("v61 최근 우승 기록: 첫 줄에 100g당 칩·.win 없음", bool(hist) and hist["lbl"] == "100g당" and len(hist["chips"]) >= 1 and all("win" not in x["cls"] for x in hist["chips"]), hist)
        if hist and hist["chips"]:
            hc = {x["k"]: x for x in hist["chips"]}
            hk, _ = parse_chip(hc.get("kcal", {}).get("txt", ""))
            check("v61 최근 우승 기록 칩 값 = 우승 카드 값", hk == wk and hist["name"] == win["name"], (hk, wk, hist["name"]))
        page.screenshot(path=os.path.join(SHOTS, "v61_oly_hist_ko.png"))

        def win_with_pick(mode, max_seed=600):
            return page.evaluate("""(args) => {
              for (let seed = 1; seed <= args.maxSeed; seed++) {
                window.__olyStart(seed);
                for (let g = 0; g < 30; g++) {
                  const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]'));
                  if (!cs.length) break;
                  let pick = null;
                  for (const c of cs) {
                    const ks = Array.from(c.querySelectorAll('.oly-p100-i')).map(x => x.getAttribute('data-olyp100'));
                    if (args.mode === 'konly' && ks.length === 1 && ks[0] === 'kcal') { pick = c; break; }
                    if (args.mode === 'none' && ks.length === 0) { pick = c; break; }
                  }
                  (pick || cs[0]).click();
                }
                const w = document.querySelector('#olyWin');
                const wrap = w.querySelector('.oly-winp100');
                const ks = Array.from(w.querySelectorAll('.oly-p100-i')).map(x => x.getAttribute('data-olyp100'));
                if (args.mode === 'konly' && wrap && ks.length === 1 && ks[0] === 'kcal') return { seed: seed, chips: ks, wrap: true, sep: w.innerHTML.indexOf('oly-p100-sep') >= 0 };
                if (args.mode === 'none' && !wrap && !w.querySelector('.oly-p100') && w.querySelector('.oly-winname')) return { seed: seed, chips: ks, wrap: false };
              }
              return null;
            }""", {"mode": mode, "maxSeed": max_seed})

        ko = win_with_pick("konly")
        check("v61 우승 카드(나트륨 null): 칼로리만·구분점 없음", bool(ko) and ko["chips"] == ["kcal"] and not ko["sep"], ko)
        no = win_with_pick("none")
        check("v61 우승 카드(PER100 없음): 칩·래퍼 생략", bool(no) and no["wrap"] is False, no)

        # 7개국어: 라벨 번역 · 한글 누출 0
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            wl = page.evaluate("""(seed) => {
              window.__olyStart(seed);
              for (let g = 0; g < 30; g++) { const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]')); if (!cs.length) break; cs[0].click(); }
              const w = document.querySelector('#olyWin');
              const l = w.querySelector('.oly-p100-t');
              const wrap = w.querySelector('.oly-winp100');
              return { lbl: l ? l.innerText.trim() : '', txt: wrap ? wrap.innerText : '' };
            }""", rb["seed"] if rb else 1)
            leaks = re.findall(r"[\uac00-\ud7a3]+", wl["txt"])
            check("%s 우승 카드 칩 라벨 '%s'·한글 누출 0" % (code, sLang[code]), wl["lbl"] == sLang[code] and not leaks and "kcal" in wl["txt"], (wl["lbl"], leaks[:2]))
            page.click("#olyWin [data-olyother]")
            page.wait_for_timeout(250)
            hl = page.evaluate("""() => { const r = document.querySelector('#olyHist .oly-row'); if (!r) return null; const l = r.querySelector('.oly-p100-t'); const w = r.querySelector('.oly-p100'); return { lbl: l ? l.innerText.trim() : '', txt: w ? w.innerText : '' }; }""")
            hl_leaks = re.findall(r"[\uac00-\ud7a3]+", (hl or {}).get("txt", ""))
            check("%s 최근 우승 기록 칩 라벨 '%s'·한글 누출 0" % (code, sLang[code]), bool(hl) and hl["lbl"] == sLang[code] and not hl_leaks and "kcal" in hl["txt"], (hl, hl_leaks[:2]))
            if code in ("en", "ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v61_oly_win_%s.png" % code))
            set_lang(page, "ko")
            page.wait_for_timeout(150)
        page.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        page.wait_for_timeout(300)

        # ---- v59 신규 기능: 100g당 정렬 카드 칩 ----
        page.select_option("#sortSel", "p100kcal")
        page.wait_for_timeout(400)
        sc = sort_chips(page)
        check("v59 p100kcal 정렬: 칩 카드 570장", sc["n"] == 570 and sc["n"] == P100_N, sc["n"])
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
        check("v59 p100na 정렬: 칩 카드 522장", sc2["n"] == 522 and sc2["n"] == P100_NA_N, sc2["n"])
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
                  sc3["n"] == 522 and labels == {sLang[code]} and not leaks, (sc3["n"], list(labels)[:2], leaks[:2]))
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
        check("v54 회귀: KR 요약 줄 555종·382kcal·1,347mg·360종",
              "555종" in ls and "382" in lsf and "1,347" in lsf and "360종" in lsf, ls[:220])
        reset_all(page)

        # 8) v53 회귀: 상세 ‘같은 국가 평균 대비’ (오뚜기 로제 vs KR 384/1,350 → -21%/+15%)
        txt = open_detail(page, "ottogi-light-cupnoodle-rose")
        flat = txt.replace("\n", " ")
        check("v53 회귀: 한국 평균 대비 382·1,347·-20%·+15%", "382" in flat and "1,347" in flat and "-20%" in flat and "+15%" in flat, flat[flat.find("평균 대비") - 20: flat.find("평균 대비") + 160])
        close_detail(page)

        # 9) 비한국어 화면 한글 누출 0 (신규 상세 설명·정렬 칩·그리드 카드명) 6개 언어
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            leaks = []
            for rid in ("nongshim-shin-cup-newyear-2027", "acecook-omotenashi-kuroshichimi-chukasoba", "waiwai-wow-moopad-cumin-th", "weilih-yiduzan-cilantro-beef-noodle-tw"):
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
        # v61 모바일 360px: 올림픽 우승 카드·최근 기록 줄 100g당 칩 가로 넘침 0
        mp.evaluate("""() => {
          window.__olyStart = (seed) => {
            const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click();
            const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click();
            const t = document.querySelector('[data-tab="olympics"]'); if (t) t.click();
            const c = document.querySelector('[data-olycat="all"]'); if (c) c.click();
            const s8 = document.querySelector('[data-olysize="8"]'); if (s8) s8.click();
            let st = seed >>> 0; const orig = Math.random;
            Math.random = () => { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
            const sb = document.querySelector('#olyStart'); if (sb) sb.click();
            Math.random = orig;
          };
        }""")
        mov = mp.evaluate("""() => {
          let seed = 0;
          for (let sd = 1; sd <= 200; sd++) {
            window.__olyStart(sd);
            const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]'));
            if (cs.length < 2) continue;
            const chips = cs.map(c => Array.from(c.querySelectorAll('.oly-p100-i')).map(x => x.getAttribute('data-olyp100')));
            if (chips[0].indexOf('kcal') >= 0 && chips[0].indexOf('na') >= 0) { seed = sd; break; }
          }
          if (!seed) return { seed: 0 };
          for (let g = 0; g < 30; g++) { const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]')); if (!cs.length) break; cs[0].click(); }
          const de = document.documentElement;
          const wp = document.querySelector('#olyWin .oly-p100');
          const wr = wp ? wp.getBoundingClientRect() : null;
          const winBad = wr ? (wr.right > 361 || wr.left < -1) : true;
          const winChip = document.querySelectorAll('#olyWin .oly-p100-i').length;
          const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click();
          const hr = document.querySelector('#olyHist .oly-row .oly-p100');
          const rr = hr ? hr.getBoundingClientRect() : null;
          const rowBad = rr ? (rr.right > 361 || rr.left < -1) : true;
          const rowChip = document.querySelectorAll('#olyHist .oly-row .oly-p100-i').length;
          return { seed: seed, sw: de.scrollWidth, cw: de.clientWidth, winBad: winBad, winChip: winChip, rowBad: rowBad, rowChip: rowChip };
        }""")
        check("모바일 360px 우승 카드·기록 줄 100g당 칩 넘침 0",
              mov.get("seed", 0) > 0 and mov["sw"] <= 361 and mov["cw"] <= 361 and not mov["winBad"] and not mov["rowBad"]
              and mov["winChip"] >= 2 and mov["rowChip"] >= 2, mov)
        mp.screenshot(path=os.path.join(SHOTS, "v61_oly_win_360.png"))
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
        check("모바일 360px p100kcal 칩 570장", ov["chips"] == 570, ov["chips"])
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
        check("모바일 360px p100na 칩 522장·넘침 0", ov2["sw"] <= 361 and len(ov2["bad"]) == 0 and ov2["chips"] == 522, ov2)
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
