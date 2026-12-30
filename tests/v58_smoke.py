#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v58 로컬 실렌더 스모크 — 769종(신규 14종: 국내 4 + 일본 5 + 해외 5) ·
상세 시트 ‘같은 맛, 더 가벼운 선택’ 추천 카드 100g당 지표 칩(7개국어) ·
신규 14종 800×800 로컬 포스터 · 100g당 지표 539종(평균 398kcal·1,581mg) ·
v57/v56/v54/v53/v52 회귀 · 모바일 360px 가로 넘침 0 · 깨진 이미지 0 ·
콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v58_smoke.py
"""
import functools, http.server, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-oramyeon", "ottogi-jjajangmyeon", "ottogi-odongtongmyeon-cup", "ottogi-snackmyeon-cup"]
NEW_JP = ["seven-premium-iidashoten-wantan-shoyu", "seven-premium-moukotanmen-nakamoto-karashibi-miso",
          "seven-premium-santoka-asahikawa-tonkotsu-shio", "seven-premium-ippudo-akamaru-shinmi",
          "seven-premium-sumire-sapporo-nokomiso"]
NEW_OV = ["arih-modern-noodle-doenjang-butter-us", "sun-noodle-jiro-style-garlic-shoyu-us",
          "nissin-thai-signature-spicy-basil-dry-th", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw",
          "mama-cup-tom-saep-th"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

TOTAL = 769
P100_KCAL, P100_NA, P100_N = 398, 1581, 539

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
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open=\"' + id + '\"]'); if (b) b.click(); }""", rid)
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


def lighter_info(page):
    """상세 시트의 마지막 .sims = ‘같은 맛, 더 가벼운 선택’ 블록."""
    return page.evaluate("""() => {
        const ss = document.querySelectorAll('#sheetInner .sims');
        const s = ss[ss.length - 1];
        if (!s) return null;
        const cards = Array.from(s.querySelectorAll('button.sim')).map(b => ({
            id: b.getAttribute('data-sim') || '',
            html: b.innerHTML,
            text: b.innerText.replace(/\\s+/g, ' ').trim(),
            chips: b.querySelectorAll('[data-simp100="1"]').length,
            kcal: b.querySelector('[data-simp100="kcal"]') ? b.querySelector('[data-simp100="kcal"]').innerText.replace(/\\s+/g, ' ').trim() : '',
            na: b.querySelector('[data-simp100="na"]') ? b.querySelector('[data-simp100="na"]').innerText.replace(/\\s+/g, ' ').trim() : '',
            sep: !!b.querySelector('.sim-p100-sep'),
            cls: b.querySelector('.sim-delta') ? Array.from(b.querySelectorAll('.dp100-d')).map(e => e.className) : []
        }));
        return { text: s.innerText.replace(/\\s+/g, ' ').trim(), cards: cards };
    }""")


def card_info(info, rid):
    for c in (info or {}).get("cards", []):
        if c["id"] == rid:
            return c
    return None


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
        check("도감 769장", n == TOTAL, n)
        check("푸터 v58", "v58" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=58 (4곳)", page.content().count("?v=58") >= 4, page.content().count("?v=58"))
        check("분포 배지 750종 돌파", page.inner_text("#distBadge").strip() == "750종 돌파", page.inner_text("#distBadge"))

        # 신규 14종 카드·로컬 포스터·800×800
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
        check("신규 14종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가 필터: KR 543 · JP 117 · US 29 · TH 16 · TW 16 · 수입 226
        for code, exp in (("KR", 543), ("JP", 117), ("US", 29), ("TH", 16), ("TW", 16)):
            page.click('[data-country="%s"]' % code)
            page.wait_for_timeout(220)
            c = grid_count(page)
            check("국가 필터 %s %d종" % (code, exp), c == exp, c)
            reset_all(page)
        page.click('[data-origin="import"]')
        page.wait_for_timeout(250)
        c = grid_count(page)
        check("수입·해외 필터 226종", c == 226, c)
        reset_all(page)

        # 100g당 평균(분포 패널) — 539종 평균 398kcal·1,581mg
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(300)
        pb = page.inner_text("#distBody").replace("\n", " ")
        check("분포 100g당 평균 539종·398kcal·1,581mg",
              "539종" in pb and "398" in pb and "1,581" in pb, pb[:300])
        kr_row = page.evaluate("""() => { const b=document.querySelector('#distP100 [data-country="KR"]'); return b?b.innerText.replace(/\\s+/g,' '):''; }""")
        check("국가별 100g당 평균 KR 350종 385/1,353", "350종" in kr_row and "385" in kr_row and "1,353" in kr_row, kr_row[:160])
        page.click('[data-distp100="1"]')
        page.wait_for_timeout(200)

        # 신규 상세: 가격·kcal·나트륨·중량·100g당·출시일 / 미확인 항목
        det = [
            ("ottogi-oramyeon", ["531원", "515", "1,720", "120g", "2019.09.09", "429", "1,433"]),
            ("ottogi-jjajangmyeon", ["845원", "585", "1,050", "135g", "2019.05", "433", "778"]),
            ("ottogi-odongtongmyeon-cup", ["1,230원", "415", "1,550", "100g", "415"]),
            ("ottogi-snackmyeon-cup", ["1,080원", "260", "1,360", "62g", "419", "2,194"]),
            ("seven-premium-iidashoten-wantan-shoyu", ["328엔", "509", "2,987", "151g", "2025.02.11", "337", "1,978"]),
            ("seven-premium-moukotanmen-nakamoto-karashibi-miso", ["240엔", "542", "2,437", "122g", "2019.10.29", "444", "1,998"]),
            ("seven-premium-santoka-asahikawa-tonkotsu-shio", ["328엔", "513", "2,751", "133g", "2024.09.16", "386", "2,068"]),
            ("seven-premium-ippudo-akamaru-shinmi", ["328엔", "493", "3,144", "129g", "2024.08.12", "382", "2,437"]),
            ("seven-premium-sumire-sapporo-nokomiso", ["328엔", "579", "3,183", "145g", "2024.08.12", "399", "2,195"]),
            ("arih-modern-noodle-doenjang-butter-us", ["$2.19", "130g", "1,420", "2026.10.28", "미확인"]),
            ("sun-noodle-jiro-style-garlic-shoyu-us", ["$6.59", "530", "1,880", "258g", "205", "729"]),
            ("nissin-thai-signature-spicy-basil-dry-th", ["฿10", "300", "1,360", "66g", "2026.11", "455", "2,061"]),
            ("kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", ["NT$49", "2026.11.25", "미확인"]),
            ("mama-cup-tom-saep-th", ["฿12.5", "60g", "1,460", "미확인"]),
        ]
        no_p100 = {"arih-modern-noodle-doenjang-butter-us", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", "mama-cup-tom-saep-th"}
        for rid, toks in det:
            txt = open_detail(page, rid)
            flat = txt.replace("\n", " ")
            miss = [t for t in toks if t not in flat]
            check("신규 상세 %s 표기" % rid, not miss, miss)
            has_p100 = page.locator("#sheetInner #per100").count() == 1
            check("신규 상세 %s 100g당 블록 %s" % (rid, "없음" if rid in no_p100 else "있음"),
                  (not has_p100) if rid in no_p100 else has_p100)
            close_detail(page)

        # ---- v58 신규 기능: ‘같은 맛, 더 가벼운 선택’ 카드 100g당 지표 칩 ----
        # 1) 신규 오뚜기 오라면: 팔도 꼬꼬면 왕컵 433/1,533(+9%/-3%), 미역국컵 392/1,717(-2%/+9%)
        open_detail(page, "ottogi-oramyeon")
        li = lighter_info(page)
        check("v58 lighter: 오라면 후보 카드 2장", li is not None and len(li["cards"]) == 2, li and len(li["cards"]))
        c1 = card_info(li, "paldo-kkokomyeon-wangcup")
        c2 = card_info(li, "miyeokguk-cup")
        check("v58 lighter: 팔도 꼬꼬면 왕컵 칩 433kcal·+9%·1,533mg·-3%",
              bool(c1) and c1["chips"] == 1 and "433kcal" in c1["kcal"].replace(" ", "") and "+9%" in c1["kcal"] and "1,533mg" in c1["na"].replace(" ", "") and "-3%" in c1["na"] and c1["sep"],
              c1 and (c1["kcal"], c1["na"]))
        check("v58 lighter: 미역국컵 칩 392kcal·-2%·1,717mg·+9%",
              bool(c2) and c2["chips"] == 1 and "392kcal" in c2["kcal"].replace(" ", "") and "-2%" in c2["kcal"] and "1,717mg" in c2["na"].replace(" ", "") and "+9%" in c2["na"],
              c2 and (c2["kcal"], c2["na"]))
        check("v58 lighter: Δ 칩 클래스 up/down", bool(c1) and len(c1["cls"]) == 2 and "up" in c1["cls"][0] and "down" in c1["cls"][1], c1 and c1["cls"])
        page.evaluate("""() => { const ss = document.querySelectorAll('#sheetInner .sims'); const s = ss[ss.length - 1]; if (s) s.scrollIntoView({block:'center'}); }""")
        page.wait_for_timeout(300)
        page.screenshot(path=os.path.join(SHOTS, "v58_lighter_ko.png"))
        close_detail(page)

        # 2) 순대국(수타면): 칼로리만 362kcal -9% / 복합 431kcal +8%·1,800mg +14%
        open_detail(page, "suttae")
        li = lighter_info(page)
        ck = card_info(li, "nobrand-geonmyeon-original")
        cf = card_info(li, "ottogi-jin-sunhan-cup")
        check("v58 lighter: 나트륨 없는 카드 칼로리만(362kcal·-9%, 구분점 없음)",
              bool(ck) and ck["chips"] == 1 and "362kcal" in ck["kcal"].replace(" ", "") and "-9%" in ck["kcal"] and not ck["na"] and not ck["sep"],
              ck and (ck["kcal"], ck["na"], ck["sep"]))
        check("v58 lighter: 복합 카드(431kcal·+8%, 1,800mg·+14%)",
              bool(cf) and cf["chips"] == 1 and "431kcal" in cf["kcal"].replace(" ", "") and "+8%" in cf["kcal"] and "1,800mg" in cf["na"].replace(" ", "") and "+14%" in cf["na"],
              cf and (cf["kcal"], cf["na"]))
        close_detail(page)

        # 3) 담백한맛 미시컵: PER100 없는 추천(곤약 냉면)은 칩 생략, 유부우동 160/737
        open_detail(page, "mishi-dambak-cup")
        li = lighter_info(page)
        cn = card_info(li, "fromtoday-konjac-naengmyeon")
        cp = card_info(li, "ottogi-mensarang-yubu-udon-2p")
        check("v58 lighter: PER100 없는 추천 카드는 칩 생략",
              bool(cn) and cn["chips"] == 0 and "sim-p100" not in cn["html"] and not cn["sep"],
              cn and cn["text"][:120])
        check("v58 lighter: 유부우동 칩 160kcal·-60%·737mg·-53%",
              bool(cp) and cp["chips"] == 1 and "160kcal" in cp["kcal"].replace(" ", "") and "-60%" in cp["kcal"] and "737mg" in cp["na"].replace(" ", "") and "-53%" in cp["na"],
              cp and (cp["kcal"], cp["na"]))
        close_detail(page)

        # 4) 6개 외언어: lighter 라벨 번역·수치·한글 누출 0
        pLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            open_detail(page, "ottogi-oramyeon")
            li = lighter_info(page)
            lt = (li or {}).get("text", "")
            leak = re.findall(r"[\uac00-\ud7a3]+", lt)
            c1 = card_info(li, "paldo-kkokomyeon-wangcup")
            check("%s lighter 칩 라벨·수치·한글 누출 0" % code,
                  bool(li) and pLang[code] in lt and bool(c1) and c1["chips"] == 1 and "433kcal" in c1["kcal"].replace(" ", "") and "1,533mg" in c1["na"].replace(" ", "")
                  and "+9%" in c1["kcal"] and "-3%" in c1["na"] and not leak,
                  (lt[:100], leak[:3]))
            if code in ("en", "ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v58_lighter_%s.png" % code))
            close_detail(page)
            set_lang(page, "ko")

        # 5) v57 회귀: ‘이 라면이 좋다면’ 카드 100g당 칩 (하림 맛나면: 381/+15%, 1,818/+15%; 맛나면은 381kcal -4%)
        open_detail(page, "harim-matnamyeon")
        sim1 = page.evaluate("""() => {
            const s = document.querySelectorAll('#sheetInner .sims')[0];
            const b = s ? Array.from(s.querySelectorAll('button.sim')).find(x => x.querySelector('[data-simp100="1"]')) : null;
            return b ? { kcal: (b.querySelector('[data-simp100="kcal"]')||{}).innerText||'', na: (b.querySelector('[data-simp100="na"]')||{}).innerText||'' } : null;
        }""")
        kt = (sim1 or {}).get("kcal", "").replace("\n", " ")
        nt = (sim1 or {}).get("na", "").replace("\n", " ")
        check("v57 회귀: sim 칩 381kcal(-4%)·1,818mg(+15%)", "381" in kt and "-4%" in kt and "1,818" in nt and "+15%" in nt, (kt, nt))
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
            b = page.locator('#t5Picker [data-t5pick="%s"]' % rid)
            b.scroll_into_view_if_needed()
            b.click()
            page.wait_for_timeout(200)
        if page.locator("#t5PickClose").count() and page.locator("#t5PickClose").is_visible():
            page.click("#t5PickClose")
            page.wait_for_timeout(200)
        t5 = page.inner_text("#t5P100").replace("\n", " ").replace(" ", "")
        check("v56 회귀: TOP5 418kcal·+5%·1,256mg·-21%·2종", "418kcal" in t5 and "+5%" in t5 and "1,256mg" in t5 and "-21%" in t5 and "2종" in t5, t5)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(250)

        # 7) v54 회귀: 국가 필터 KR 요약 줄 '현재 543종 · 100g당 평균 385kcal·1,353mg · 350종 기준'
        page.click('[data-country="KR"]')
        page.wait_for_timeout(300)
        ls = page.inner_text("#listSum").replace("\n", " ")
        lsf = ls.replace(" ", "")
        check("v54 회귀: KR 요약 줄 543종·385kcal·1,353mg·350종",
              "543종" in ls and "385" in lsf and "1,353" in lsf and "350종" in lsf, ls[:220])
        reset_all(page)

        # 8) v53 회귀: 상세 ‘같은 국가 평균 대비’ (오뚜기 로제 vs KR 385/1,353 → -21%/+14%)
        txt = open_detail(page, "ottogi-light-cupnoodle-rose")
        flat = txt.replace("\n", " ")
        check("v53 회귀: 한국 평균 대비 385·1,353·-21%·+14%", "385" in flat and "1,353" in flat and "-21%" in flat and "+14%" in flat, flat[flat.find("평균 대비") - 20: flat.find("평균 대비") + 160])
        close_detail(page)

        # 9) 비한국어 화면 한글 누출 0 (신규 상세 설명·lighter·그리드 카드명) 6개 언어
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            leaks = []
            for rid in ("ottogi-oramyeon", "seven-premium-moukotanmen-nakamoto-karashibi-miso", "sun-noodle-jiro-style-garlic-shoyu-us"):
                open_detail(page, rid)
                dseg = page.evaluate("""() => { const d=document.querySelector('#sheetInner .d-desc'); const ss=document.querySelectorAll('#sheetInner .sims'); const s=ss[ss.length-1]; return (d?d.innerText:'') + ' ' + (s?s.innerText:''); }""")
                d = re.search(r"[\uac00-\ud7a3]+", dseg)
                if d:
                    leaks.append((rid, d.group(0)))
                close_detail(page)
            card_txt = page.inner_text("#grid")
            d2 = re.findall(r"[\uac00-\ud7a3]+", card_txt)
            check("%s 화면 신규 상세·카드 한글 누출 0" % code, not leaks and not d2, (leaks[:2], d2[:3]))
            set_lang(page, "ko")

        # 10) 모바일 360px: 상세 lighter 카드 가로 넘침 0
        m = browser.new_context(viewport={"width": 360, "height": 780}, is_mobile=True, has_touch=True)
        mp = m.new_page()
        mp.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        mp.on("requestfailed", lambda r: failed.append(r.url))
        mp.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("""() => { const b=document.querySelector('#grid [data-open="ottogi-oramyeon"]'); if(b) b.click(); }""")
        mp.wait_for_timeout(500)
        ov = mp.evaluate("""() => {
            const de = document.documentElement;
            const bad = [];
            const ss = document.querySelectorAll('#sheetInner .sims');
            const s = ss[ss.length - 1];
            if (s) s.querySelectorAll('button.sim').forEach(b => {
                const r = b.getBoundingClientRect();
                if (r.right > 361 || r.left < -1) bad.push([b.getAttribute('data-sim'), Math.round(r.left), Math.round(r.right)]);
                const p = b.querySelector('.sim-p100');
                if (p) { const pr = p.getBoundingClientRect(); if (pr.right > 361 || pr.left < -1) bad.push(['chip', Math.round(pr.left), Math.round(pr.right)]); }
            });
            return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad };
        }""")
        check("모바일 360px 가로 넘침 0", ov["sw"] <= 361 and ov["cw"] <= 361 and len(ov["bad"]) == 0, ov)
        check("모바일 360px lighter 칩 표시", mp.locator("#sheetInner .sim-p100").count() >= 2, mp.locator("#sheetInner .sim-p100").count())
        mp.screenshot(path=os.path.join(SHOTS, "v58_lighter_mobile.png"))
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
