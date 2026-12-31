# -*- coding: utf-8 -*-
"""v61 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=61 · 푸터 v61 · 806장 · 신규 13종 카드/로컬 포스터 800×800 · 800종 돌파 배지(7개국어) ·
라면 올림픽 우승 카드·최근 우승 기록 100g당 지표 칩(대결 카드 회귀·나트륨 null 칼로리만·PER100 없음 생략·7개국어) ·
도감 100g당 지표 570종·평균 397kcal/1,595mg · 모바일 360px 우승 카드·기록 줄·정렬 칩 넘침 0 ·
깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import re, sys, math
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["nongshim-shin-cup-newyear-2027", "gs25-bonjang-buldak-udon", "samyang-basil-cream-buldak-udon",
           "gs25-bonjang-instant-spicy-udon", "acecook-omotenashi-kuroshichimi-chukasoba", "acecook-omotenashi-kuroshichimi-udon",
           "sanyo-cupstar-karaguchi-onomichi-chukasoba", "sanyo-newtantan-misotan-tatebig",
           "waiwai-wow-moopad-cumin-th", "waiwai-wow-pork-ribs-black-pepper-th", "waiwai-wow-spicy-crispy-chicken-th",
           "haohao-mixao-tom-xao-chua-ngot-vn", "weilih-yiduzan-cilantro-beef-noodle-tw"]
BADGE = {"ko": "800종 돌파", "en": "Past 800", "zh": "突破800种", "ja": "800種突破", "th": "เกิน 800 ชนิด", "vi": "Vượt 800 loại", "es": "Más de 800"}
LBL = {"ko": "100g당", "en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
KT, NT = 397, 1595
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


OLY_HELPERS = """() => {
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
  window.__olyWin = () => {
    const w = document.querySelector('#olyWin');
    const wrap = w.querySelector('.oly-winp100');
    const chips = Array.from(w.querySelectorAll('.oly-p100-i')).map(x => ({ k: x.getAttribute('data-olyp100'), cls: x.className, dcls: (x.querySelector('.dp100-d') || {}).className || '', txt: x.innerText.replace(/\\s+/g, ' ').trim() }));
    const lbl = w.querySelector('.oly-p100-t');
    const nm = w.querySelector('.oly-winname');
    return { wrap: !!wrap, chips: chips, lbl: lbl ? lbl.innerText.trim() : '', name: nm ? nm.innerText.trim() : '' };
  };
}"""


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    page.on("dialog", lambda d: d.accept())
    resp = page.goto(BASE + "/?lang=ko&v=61live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=61 (4곳)", html.count("?v=61") >= 4, html.count("?v=61"))
    check("푸터 v61", "v61" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 806장", n == 806, n)
    check("분포 배지 800종 돌파", page.inner_text("#distBadge").strip() == "800종 돌파", page.inner_text("#distBadge"))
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

    # 신규 13종 상세: 100g당 지표(570종 평균 397/1,595)·값
    det = [
        ("nongshim-shin-cup-newyear-2027", ["1,375원", "300", "1,290", "65g", "2027.01.04", "462", "1,985"], True),
        ("gs25-bonjang-buldak-udon", ["2,900원", "400", "2,000", "239g", "167", "837"], True),
        ("samyang-basil-cream-buldak-udon", ["3,600원", "385", "1,150", "213.5g", "180", "539"], True),
        ("gs25-bonjang-instant-spicy-udon", ["2,900원", "250", "1,731", "164.5g", "152", "1,052"], True),
        ("acecook-omotenashi-kuroshichimi-chukasoba", ["255엔", "246", "1,140", "57g", "2026.11.02", "432", "2,000"], True),
        ("acecook-omotenashi-kuroshichimi-udon", ["255엔", "254", "1,454", "57g", "2026.11.02", "446", "2,551"], True),
        ("sanyo-cupstar-karaguchi-onomichi-chukasoba", ["236엔", "286", "1,886", "64g", "2026.11.02", "447", "2,947"], True),
        ("sanyo-newtantan-misotan-tatebig", ["271엔", "392", "2,672", "96g", "2026.11.02", "408", "2,783"], True),
        ("waiwai-wow-moopad-cumin-th", ["฿10", "340", "1,150", "72g", "472", "1,597"], True),
        ("waiwai-wow-pork-ribs-black-pepper-th", ["฿10", "330", "1,270", "72g", "458", "1,764"], True),
        ("waiwai-wow-spicy-crispy-chicken-th", ["฿11", "72g", "미확인"], False),
        ("haohao-mixao-tom-xao-chua-ngot-vn", ["4,600₫", "361", "968", "75g", "481", "1,291"], True),
        ("weilih-yiduzan-cilantro-beef-noodle-tw", ["NT$44", "544", "2,242", "185g", "2026.04.20", "294", "1,212"], True),
    ]
    for rid, toks, has_p in det:
        t = open_detail(page, rid)
        flat = t.replace("\n", " ")
        miss = [x for x in toks if x not in flat]
        has = page.locator("#sheetInner #per100").count() == 1
        ok = (not miss) and (has == has_p)
        if has_p:
            ok = ok and "570종" in flat and "397" in flat and "1,595" in flat
        check("라이브 상세 %s 표기·100g당 %s" % (rid, "있음" if has_p else "없음"), ok, (miss, has))
        close_detail(page)

    # 분포 100g당 평균: 570종 397kcal·1,595mg / KR 360종 382/1,347
    page.click('[data-distp100="1"]')
    page.wait_for_timeout(350)
    pb = page.inner_text("#distBody").replace("\n", " ")
    check("분포 100g당 평균 570종·397kcal·1,595mg", "570종" in pb and "397" in pb and "1,595" in pb, pb[:260])
    kr_row = page.evaluate("""() => { const b=document.querySelector('#distP100 [data-country="KR"]'); return b?b.innerText.replace(/\\s+/g,' '):''; }""")
    check("국가별 100g당 평균 KR 360종 382/1,347", "360종" in kr_row and "382" in kr_row and "1,347" in kr_row, kr_row[:120])
    page.click('[data-distp100="1"]')
    page.wait_for_timeout(200)

    # ---- 올림픽 대결 카드 회귀 + v61 우승 카드·최근 우승 기록 100g당 지표 칩 ----
    page.click('[data-tab="olympics"]')
    page.wait_for_timeout(300)
    page.evaluate(OLY_HELPERS)
    rb = page.evaluate("""() => {
      const has = (c, k) => c.chips.some(x => x.k === k);
      for (let seed = 1; seed <= 200; seed++) {
        window.__olyStart(seed);
        const cs = window.__olyCards();
        if (cs.length < 2) continue;
        const a = cs[0], b = cs[1];
        if (has(a, 'kcal') && has(a, 'na') && has(b, 'kcal') && has(b, 'na')) return { seed: seed, cards: cs };
      }
      return null;
    }""")
    check("라이브 올림픽 대결: 두 카드 모두 kcal·나트륨 칩인 대진", bool(rb), rb and rb["seed"])
    if rb:
        for tag, c in (("A", rb["cards"][0]), ("B", rb["cards"][1])):
            kc = [x for x in c["chips"] if x["k"] == "kcal"][0]
            nc = [x for x in c["chips"] if x["k"] == "na"][0]
            kv, kd = parse_chip(kc["txt"])
            nv, nd = parse_chip(nc["txt"])
            ek, ekc = exp_delta(kv, KT)
            en2, enc = exp_delta(nv, NT)
            check("라이브 대결 %s 카드 %s kcal(%s)·%s mg(%s)" % (tag, kv, kd, nv, nd),
                  c["lbl"] == "100g당" and kd == ek and nd == en2 and ekc in kc["dcls"] and enc in nc["dcls"])
        ka = [x for x in rb["cards"][0]["chips"] if x["k"] == "kcal"][0]
        kb = [x for x in rb["cards"][1]["chips"] if x["k"] == "kcal"][0]
        akv, _ = parse_chip(ka["txt"])
        bkv, _ = parse_chip(kb["txt"])
        check("라이브 대결 낮은 쪽만 .win", (("win" in ka["cls"]) and ("win" not in kb["cls"])) if akv < bkv else (((("win" in kb["cls"]) and ("win" not in ka["cls"])) if bkv < akv else (("win" not in ka["cls"]) and ("win" not in kb["cls"])))), (ka["cls"], kb["cls"]))

        win = page.evaluate("""(seed) => {
          window.__olyStart(seed);
          for (let g = 0; g < 30; g++) { const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]')); if (!cs.length) break; cs[0].click(); }
          return window.__olyWin();
        }""", rb["seed"])
        check("라이브 우승 카드: 100g당 칩 래퍼·라벨·값 있음", win["wrap"] and win["lbl"] == "100g당" and len(win["chips"]) == 2, win)
        wc = {x["k"]: x for x in win["chips"]}
        for key, avgv in (("kcal", KT), ("na", NT)):
            v, d = parse_chip(wc[key]["txt"])
            ex, exc = exp_delta(v, avgv)
            check("라이브 우승 카드 %s 칩 %s %s" % (key, v, d), v is not None and d == ex and exc in wc[key]["dcls"], wc[key])
        check("라이브 우승 카드 칩 .win 없음", all("win" not in x["cls"] for x in win["chips"]), [x["cls"] for x in win["chips"]])
        page.screenshot(path="/workspace/browser/v61_live_oly_win_ko.png")
        wk, _ = parse_chip(wc["kcal"]["txt"])
        wn, _ = parse_chip(wc["na"]["txt"])
        page.click("#olyWin [data-olydetail]")
        page.wait_for_timeout(350)
        dv = page.evaluate("""() => { const k = document.querySelector('#sheetInner [data-p100="kcal"] .d-p100-v b'); const n = document.querySelector('#sheetInner [data-p100="na"] .d-p100-v b'); const t = document.querySelector('#dTitle'); return { kcal: k ? k.innerText.trim() : '', na: n ? n.innerText.trim() : '', title: t ? t.innerText.trim() : '' }; }""")
        check("라이브 우승 카드 칩 = 상세 100g당 값·이름", dv["title"] == win["name"] and dv["kcal"] == "{:,}".format(wk) and dv["na"] == "{:,}".format(wn), dv)
        close_detail(page)
        page.click("#olyWin [data-olyother]")
        page.wait_for_timeout(350)
        hist = page.evaluate("""() => {
          const r = document.querySelector('#olyHist .oly-row'); if (!r) return null;
          const chips = Array.from(r.querySelectorAll('.oly-p100-i')).map(x => ({ k: x.getAttribute('data-olyp100'), cls: x.className, txt: x.innerText.replace(/\\s+/g, ' ').trim() }));
          const l = r.querySelector('.oly-p100-t'); const nm = r.querySelector('.nm');
          return { chips: chips, lbl: l ? l.innerText.trim() : '', name: nm ? nm.innerText.trim() : '' };
        }""")
        hk = None
        for ch in (hist or {}).get("chips", []):
            if ch["k"] == "kcal":
                hk, _ = parse_chip(ch["txt"])
        check("라이브 최근 우승 기록 첫 줄: 100g당 칩·값 일치·.win 없음",
              bool(hist) and hist["lbl"] == "100g당" and len(hist["chips"]) >= 2 and hk == wk and hist["name"] == win["name"] and all("win" not in x["cls"] for x in hist["chips"]), hist)
        page.screenshot(path="/workspace/browser/v61_live_oly_hist_ko.png")
        # 나트륨 null 우승자 → 칼로리만
        ko = page.evaluate("""() => {
          for (let seed = 1; seed <= 400; seed++) {
            window.__olyStart(seed);
            for (let g = 0; g < 30; g++) {
              const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]')); if (!cs.length) break;
              let pick = null;
              for (const c of cs) { const ks = Array.from(c.querySelectorAll('.oly-p100-i')).map(x => x.getAttribute('data-olyp100')); if (ks.length === 1 && ks[0] === 'kcal') { pick = c; break; } }
              (pick || cs[0]).click();
            }
            const w = window.__olyWin();
            const ks = w.chips.map(x => x.k);
            if (w.wrap && ks.length === 1 && ks[0] === 'kcal') return { seed: seed, chips: ks, sep: document.querySelector('#olyWin').innerHTML.indexOf('oly-p100-sep') >= 0 };
          }
          return null;
        }""")
        check("라이브 우승 카드(나트륨 null): 칼로리만·구분점 없음", bool(ko) and ko["chips"] == ["kcal"] and not ko["sep"], ko)
        # 7개국어 라벨·한글 누출 0
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            page.click('[data-tab="olympics"]')
            page.wait_for_timeout(250)
            wl = page.evaluate("""(seed) => {
              window.__olyStart(seed);
              for (let g = 0; g < 30; g++) { const cs = Array.from(document.querySelectorAll('#olyPlay [data-oly]')); if (!cs.length) break; cs[0].click(); }
              const w = document.querySelector('#olyWin'); const l = w.querySelector('.oly-p100-t'); const wrap = w.querySelector('.oly-winp100');
              return { lbl: l ? l.innerText.trim() : '', txt: wrap ? wrap.innerText : '' };
            }""", rb["seed"])
            leaks = re.findall(r"[\uac00-\ud7a3]+", wl["txt"])
            check("%s 라이브 우승 카드 칩 라벨(%s)·한글 누출 0" % (code, LBL[code]), wl["lbl"] == LBL[code] and not leaks and "kcal" in wl["txt"], (wl["lbl"], leaks[:2]))
            set_lang(page, "ko")
            page.wait_for_timeout(200)
        page.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        page.wait_for_timeout(300)
        # 7개국어 배지
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(300)
            check("%s 분포 배지 800" % code, page.inner_text("#distBadge").strip() == BADGE[code], page.inner_text("#distBadge"))
            set_lang(page, "ko")
            page.wait_for_timeout(200)

    # ---- 모바일 360px: 우승 카드·기록 줄·정렬 칩 넘침 0 ----
    mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
    mp = mctx.new_page()
    mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
    mp.on("dialog", lambda d: d.accept())
    mp.goto(BASE + "/?lang=ko&v=61live", wait_until="load")
    mp.wait_for_selector("#grid [data-open]")
    mp.click('[data-tab="olympics"]')
    mp.wait_for_timeout(300)
    mp.evaluate(OLY_HELPERS)
    mov = mp.evaluate("""() => {
      let seed = 0;
      for (let sd = 1; sd <= 200; sd++) {
        window.__olyStart(sd);
        const cs = window.__olyCards();
        if (cs.length < 2) continue;
        const ks = cs.map(c => c.chips.map(x => x.k));
        if (ks[0].indexOf('kcal') >= 0 && ks[0].indexOf('na') >= 0) { seed = sd; break; }
      }
      if (!seed) return { seed: 0 };
      for (let g = 0; g < 30; g++) { const cs = document.querySelectorAll('#olyPlay [data-oly]'); if (!cs.length) break; cs[0].click(); }
      const de = document.documentElement;
      const wp = document.querySelector('#olyWin .oly-p100'); const wr = wp ? wp.getBoundingClientRect() : null;
      const winBad = wr ? (wr.right > 361 || wr.left < -1 || wp.scrollWidth > wp.clientWidth + 1) : true;
      const winChip = document.querySelectorAll('#olyWin .oly-p100-i').length;
      const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click();
      const hr = document.querySelector('#olyHist .oly-row .oly-p100'); const rr = hr ? hr.getBoundingClientRect() : null;
      const rowBad = rr ? (rr.right > 361 || rr.left < -1 || hr.scrollWidth > hr.clientWidth + 1) : true;
      const rowChip = document.querySelectorAll('#olyHist .oly-row .oly-p100-i').length;
      return { seed: seed, sw: de.scrollWidth, iw: window.innerWidth, winBad: winBad, winChip: winChip, rowBad: rowBad, rowChip: rowChip };
    }""")
    check("모바일 360px 우승 카드·기록 줄 100g당 칩 넘침 0",
          mov.get("seed", 0) > 0 and mov["sw"] <= mov["iw"] + 1 and not mov["winBad"] and not mov["rowBad"] and mov["winChip"] >= 2 and mov["rowChip"] >= 2, mov)
    mp.screenshot(path="/workspace/browser/v61_live_oly_win_360.png")
    mp.evaluate("""() => { const qb = document.querySelector('[data-olyquit]'); if (qb) qb.click(); const ob = document.querySelector('#olyWin [data-olyother]'); if (ob) ob.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
    mp.wait_for_timeout(350)
    mp.select_option("#sortSel", "p100na")
    mp.wait_for_timeout(700)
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
    check("모바일 360px 정렬 칩(522장) 넘침 0", mob["sw"] <= mob["iw"] + 1 and mob["n"] == 522 and len(mob["over"]) == 0, mob)
    mctx.close()

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
