# -*- coding: utf-8 -*-
"""v58 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=58 · 푸터 v58 · 769장 · 신규 14종 카드/로컬 포스터 800×800 · 750종 돌파 배지(7개국어) ·
상세 시트 ‘같은 맛, 더 가벼운 선택’ 추천 카드 100g당 지표 칩(7개국어·PER100 없는 카드 생략·나트륨 없으면 칼로리만) ·
모바일 360px 가로 넘침 0 · 한글 누출 0 · 깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import sys
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["ottogi-oramyeon", "ottogi-jjajangmyeon", "ottogi-odongtongmyeon-cup", "ottogi-snackmyeon-cup",
           "seven-premium-iidashoten-wantan-shoyu", "seven-premium-moukotanmen-nakamoto-karashibi-miso",
           "seven-premium-santoka-asahikawa-tonkotsu-shio", "seven-premium-ippudo-akamaru-shinmi",
           "seven-premium-sumire-sapporo-nokomiso",
           "arih-modern-noodle-doenjang-butter-us", "sun-noodle-jiro-style-garlic-shoyu-us",
           "nissin-thai-signature-spicy-basil-dry-th", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw",
           "mama-cup-tom-saep-th"]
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
                na: b.querySelector('.sim-p100-i[data-simp100="na"]') ? b.querySelector('.sim-p100-i[data-simp100="na"]').innerText.replace(/\\s+/g, ' ').trim() : '',
                sep: !!b.querySelector('.sim-p100-sep'),
                cls: Array.from(b.querySelectorAll('.dp100-d')).map(e => e.className)
            };
        });
        return { text: s.innerText.replace(/\\s+/g, ' ').trim(), cards: out,
                 leak: (s.innerText.match(/[\\uac00-\\ud7a3]+/g) || []).slice(0, 4),
                 descLeak: (() => { const d = document.querySelector('#sheetInner .d-desc'); return d ? (d.innerText.match(/[\\uac00-\\ud7a3]+/g) || []).slice(0, 4) : []; })() };
    }""")


def scroll_lighter(page):
    page.evaluate("""() => { const ss = document.querySelectorAll('#sheetInner .sims'); const s = ss[ss.length - 1]; if (s) s.scrollIntoView({block:'center'}); }""")
    page.wait_for_timeout(300)


with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
    page = ctx.new_page()
    errors, failed, bad = [], [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
    page.on("dialog", lambda d: d.accept())
    resp = page.goto(BASE + "/?lang=ko&v=58live", wait_until="load")
    page.wait_for_selector("#grid [data-open]")
    check("라이브 HTTP 200", resp is not None and resp.status == 200, resp.status if resp else None)
    html = page.content()
    check("자산 ?v=58 (4곳)", html.count("?v=58") >= 4, html.count("?v=58"))
    check("푸터 v58", "v58" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    n = grid_count(page)
    check("도감 769장", n == 769, n)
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
    check("신규 14종 포스터 800×800 로드", all(d[1] == 800 and d[2] == 800 for d in dims), [d for d in dims if d[1] != 800][:3])

    # ---- v58 신규 기능: ‘같은 맛, 더 가벼운 선택’ 카드 100g당 지표 칩 ----
    open_detail(page, "ottogi-oramyeon")
    li = lighter_eval(page)
    c1 = li["cards"].get("paldo-kkokomyeon-wangcup")
    c2 = li["cards"].get("miyeokguk-cup")
    check("같은 맛 더 가벼운 선택: 팔도 꼬꼬면 왕컵 433kcal·+9%·1,533mg·-3%",
          bool(c1) and c1["has"] and "433kcal" in c1["kcal"].replace(" ", "") and "+9%" in c1["kcal"]
          and "1,533mg" in c1["na"].replace(" ", "") and "-3%" in c1["na"] and c1["sep"]
          and len(c1["cls"]) == 2 and "up" in c1["cls"][0] and "down" in c1["cls"][1], c1)
    check("같은 맛 더 가벼운 선택: 미역국컵 392kcal·-2%·1,717mg·+9%",
          bool(c2) and c2["has"] and "392kcal" in c2["kcal"].replace(" ", "") and "-2%" in c2["kcal"]
          and "1,717mg" in c2["na"].replace(" ", "") and "+9%" in c2["na"], c2)
    scroll_lighter(page)
    page.screenshot(path="/workspace/browser/v58_live_lighter_ko.png")
    close_detail(page)

    open_detail(page, "suttae")
    li = lighter_eval(page)
    ck = li["cards"].get("nobrand-geonmyeon-original")
    cf = li["cards"].get("ottogi-jin-sunhan-cup")
    check("칩: 나트륨 없는 카드는 칼로리만(362kcal·-9%, 구분점 없음)",
          bool(ck) and ck["has"] and "362kcal" in ck["kcal"].replace(" ", "") and "-9%" in ck["kcal"] and not ck["na"] and not ck["sep"], ck)
    check("칩: 복합 카드(431kcal·+8%·1,800mg·+14%)",
          bool(cf) and cf["has"] and "431kcal" in cf["kcal"].replace(" ", "") and "+8%" in cf["kcal"]
          and "1,800mg" in cf["na"].replace(" ", "") and "+14%" in cf["na"], cf)
    close_detail(page)

    open_detail(page, "mishi-dambak-cup")
    li = lighter_eval(page)
    cn = li["cards"].get("fromtoday-konjac-naengmyeon")
    cp = li["cards"].get("ottogi-mensarang-yubu-udon-2p")
    check("칩: PER100 없는 추천(곤약 냉면)은 생략", bool(cn) and not cn["has"] and not cn["sep"], cn)
    check("칩: 유부우동 160kcal·-60%·737mg·-53%",
          bool(cp) and cp["has"] and "160kcal" in cp["kcal"].replace(" ", "") and "-60%" in cp["kcal"]
          and "737mg" in cp["na"].replace(" ", "") and "-53%" in cp["na"], cp)
    close_detail(page)

    # 신규 11종: 100g당 지표 있음 (도감 평균 398/1,581·539종)
    for rid, pk, pn in [("ottogi-oramyeon", "429", "1,433"), ("ottogi-jjajangmyeon", "433", "778"),
                        ("ottogi-odongtongmyeon-cup", "415", "1,550"), ("ottogi-snackmyeon-cup", "419", "2,194"),
                        ("seven-premium-iidashoten-wantan-shoyu", "337", "1,978"),
                        ("seven-premium-moukotanmen-nakamoto-karashibi-miso", "444", "1,998"),
                        ("seven-premium-santoka-asahikawa-tonkotsu-shio", "386", "2,068"),
                        ("seven-premium-ippudo-akamaru-shinmi", "382", "2,437"),
                        ("seven-premium-sumire-sapporo-nokomiso", "399", "2,195"),
                        ("sun-noodle-jiro-style-garlic-shoyu-us", "205", "729"),
                        ("nissin-thai-signature-spicy-basil-dry-th", "455", "2,061")]:
        t = open_detail(page, rid)
        f = t.replace(" ", "")
        ok = page.locator("#sheetInner #per100").count() == 1 and pk in f and pn in f and "539종" in t and "398" in f and "1,581" in f
        check("%s 상세: 100g당 %s/%s·도감 평균 398/1,581·539종" % (rid, pk, pn), ok, t[t.find("100g당"):t.find("100g당") + 110].replace("\n", " "))
        close_detail(page)
    # 신규 해외 3종: 100g당 지표 없음(미확인)
    for rid in ("arih-modern-noodle-doenjang-butter-us", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", "mama-cup-tom-saep-th"):
        t = open_detail(page, rid)
        ok = "미확인" in t and page.locator("#sheetInner #per100").count() == 0 and "현지 통화 기준" in t
        check("%s 상세: 100g당 지표 없음·미확인·현지 통화" % rid, ok, t[:80].replace("\n", " "))
        close_detail(page)

    # v57 회귀: ‘이 라면이 좋다면’ 칩 (하림 맛나면 381/-4%·1,818/+15%)
    open_detail(page, "harim-matnamyeon")
    s1 = page.evaluate("""() => { const s = document.querySelectorAll('#sheetInner .sims')[0]; if (!s) return ''; return s.innerText.replace(/\\s+/g, ' ').trim(); }""")
    check("v57 회귀: 이 라면이 좋다면 칩 381kcal·-4%·1,818mg·+15%",
          "381" in s1 and "-4%" in s1 and "1,818" in s1 and "+15%" in s1, s1[:160])
    close_detail(page)

    # ---- 7개국어: 배지 + lighter 칩 라벨·수치·한글 누출 0 ----
    for code in ("en", "zh", "ja", "th", "vi", "es"):
        set_lang(page, code)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(320)
        check("%s 분포 배지 750" % code, page.inner_text("#distBadge").strip() == BADGE[code], page.inner_text("#distBadge"))
        open_detail(page, "ottogi-oramyeon")
        st = lighter_eval(page)
        c1 = st["cards"].get("paldo-kkokomyeon-wangcup")
        ok = (bool(c1) and c1["has"] and SIMLBL[code] in (c1["kcal"] + " " + st["text"]) and "433kcal" in c1["kcal"].replace(" ", "")
              and "1,533mg" in c1["na"].replace(" ", "") and "+9%" in c1["kcal"] and "-3%" in c1["na"]
              and not st["leak"] and not st["descLeak"])
        check("%s lighter 칩 라벨(%s)·수치·한글 누출 0" % (code, SIMLBL[code]), ok, (c1["text"][-90:] if c1 else None, st["leak"], st["descLeak"]))
        if code in ("en", "ja", "es"):
            scroll_lighter(page)
            page.screenshot(path="/workspace/browser/v58_live_lighter_%s.png" % code)
        close_detail(page)
        set_lang(page, "ko")
        page.wait_for_timeout(200)

    # ---- 모바일 360px: lighter 카드 칩 가로 넘침 0 ----
    mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
    mp = mctx.new_page()
    mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
    mp.on("dialog", lambda d: d.accept())
    mp.goto(BASE + "/?lang=ko&v=58live", wait_until="load")
    mp.wait_for_selector("#grid [data-open]")
    mp.evaluate("""() => { const b = document.querySelector('#grid [data-open="ottogi-oramyeon"]'); if (b) b.click(); }""")
    mp.wait_for_timeout(450)
    mob = mp.evaluate("""() => {
        const de = document.documentElement;
        const ss = document.querySelectorAll('#sheetInner .sims');
        const s = ss[ss.length - 1];
        const chips = s ? Array.from(s.querySelectorAll('.sim-p100')) : [];
        const over = [];
        chips.forEach(c => { const r = c.getBoundingClientRect(); if (r.right > window.innerWidth + 1 || r.left < -1) over.push([Math.round(r.left), Math.round(r.right)]); if (c.scrollWidth > c.clientWidth + 1) over.push(['scroll', c.scrollWidth, c.clientWidth]); });
        return { sw: de.scrollWidth, iw: window.innerWidth, n: chips.length, over: over,
                 txt: chips.map(c => c.innerText.replace(/\\s+/g, ' ').trim()).join(' | ') };
    }""")
    check("모바일 360px lighter 칩 넘침 0",
          mob["sw"] <= mob["iw"] + 1 and mob["n"] == 2 and len(mob["over"]) == 0
          and "433kcal" in mob["txt"].replace(" ", "") and "-3%" in mob["txt"] and "+9%" in mob["txt"], mob)
    scroll_lighter(mp)
    mp.wait_for_timeout(300)
    mp.screenshot(path="/workspace/browser/v58_live_lighter_mobile.png")
    mctx.close()

    broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
    check("깨진 이미지 0", len(broken) == 0, broken[:3])
    check("콘솔 오류 0", len(errors) == 0, errors[:3])
    check("실패 요청 0", len(failed) == 0, failed[:3])
    check("4xx/5xx 0", len(bad) == 0, bad[:3])
    browser.close()

print("\nLIVE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
