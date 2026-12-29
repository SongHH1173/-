#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v56 로컬 실렌더 스모크 — 740종(신규 12종: 국내 3 + 일본 4 + 해외 5) ·
‘나만의 TOP 5’ 100g당 평균 지표 요약 줄(#t5P100, 7개국어, 빈 TOP5·0종 숨김·칼로리만) ·
v55 뽑기 100g당 배지·v54 도감 필터 요약 줄·v53 국가 평균 대비 줄·v52 국가별 100g당 평균 패널 회귀 ·
신규 12종 800×800 로컬 포스터 · 100g당 지표 518종(평균 398kcal·1,566mg) ·
모바일 360px 가로 넘침 0 · 깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v56_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["cu-cheatkey-myeolchi-kalguksu", "seven-select-squid-alive-bokkeum-myeon", "gs25-teumsae-bigim-myeon"]
NEW_JP = ["seven-premium-tomita-buta-mazesoba", "seven-premium-sumire-allstars-miso",
          "seven-premium-ninniku-shoyu-mazesoba", "maruchan-tanakashoten-karaoni-tonkotsu"]
NEW_OV = ["nongshim-bowl-noodle-chipotle-shrimp-us", "nongshim-bowl-noodle-spicy-cheese-us",
          "weilih-cup-noodle-stewed-beef-tw", "vedan-suiyuan-mala-milk-hotpot-noodle-tw",
          "weilih-cup-noodle-hot-sour-shrimp-tw"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

TOTAL = 740
P100_KCAL, P100_NA, P100_N = 398, 1566, 518

# 언어별: 국가별 100g당 평균 제목, 도감 전체 평균, 종 표기, 700종 돌파 배지, 같음 국가 평균 대비 라벨 조각, 요약 줄 라벨 쌍
D100 = {
    "ko": ("국가별 100g당 평균", "도감 전체 평균", "종", "700종 돌파", "평균 대비", ("현재", "100g당 평균"), ("TOP 5 100g당 평균", "TOP 5 중 100g당 지표")),
    "en": ("Per-100 g country averages", "Dex overall average", "items", "Past 700", "average", ("Showing", "per-100 g avg"), ("TOP 5 per-100 g avg", "of your TOP 5 with per-100 g data")),
    "zh": ("各国每100克平均", "图鉴整体平均", "种", "突破700种", "平均值相比", ("当前", "每100克平均"), ("TOP 5 每100克平均", "TOP 5 中有每100克数据的")),
    "ja": ("国別100gあたり平均", "図鑑全体の平均", "種", "700種突破", "の平均と比較", ("現在", "100gあたり平均"), ("TOP 5 100gあたり平均", "TOP 5のうち100gデータのある")),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "ค่าเฉลี่ยรวมของสมุด", "รายการ", "เกิน 700 ชนิด", "เทียบค่าเฉลี่ย", ("ขณะนี้", "เฉลี่ยต่อ 100 กรัม"), ("เฉลี่ยต่อ 100 กรัมของ TOP 5", "รายการใน TOP 5 ที่มีข้อมูลต่อ 100 กรัม")),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Trung bình toàn bộ sổ tay", "món", "Vượt 700 loại", "So với trung bình", ("Hiện có", "Trung bình mỗi 100 g"), ("Trung bình trên 100 g của TOP 5", "món trong TOP 5 có dữ liệu mỗi 100 g")),
    "es": ("Media por 100 g por país", "Media general del catálogo", "productos", "Más de 700", "Frente a la media de", ("Mostrando", "Media por 100 g"), ("Promedio por 100 g de tu TOP 5", "de tu TOP 5 con datos por 100 g")),
}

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
    page.wait_for_timeout(200)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(120)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(100)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(450)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def reset_filters(page):
    if page.locator("#filterReset").is_visible():
        page.click("#filterReset")
        page.wait_for_timeout(180)


def search(page, q):
    page.fill("#q", q)
    page.wait_for_timeout(300)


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
        check("도감 740장", n == TOTAL, n)
        check("푸터 v56", "v56" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=56 (4곳)", page.content().count("?v=56") >= 4, page.content().count("?v=56"))
        check("분포 배지 700종 돌파", page.inner_text("#distBadge").strip() == "700종 돌파", page.inner_text("#distBadge"))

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

        # ---- v56 신규 기능: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 (#t5P100) ----
        import math, re as _re
        def jsround(x):
            return int(math.floor(x + 0.5))
        def delta_txt(v, avg):
            d = jsround((v - avg) / avg * 100.0)
            if d == 0:
                return "±0%"
            return ("+" if d > 0 else "") + "%d%%" % d
        def t5_clear():
            page.click('[data-tab="top5"]')
            page.wait_for_timeout(300)
            if page.locator("#t5Clear").count() and page.locator("#t5Clear").is_visible() and page.locator("#t5Clear").is_enabled():
                page.click("#t5Clear")
                page.wait_for_timeout(250)
        def t5_add(rid):
            if not page.locator("#t5Picker").is_visible():
                page.click("#t5Add")
                page.wait_for_timeout(300)
            btn = page.locator('#t5Picker [data-t5pick="%s"]' % rid)
            btn.scroll_into_view_if_needed()
            btn.click()
            page.wait_for_timeout(220)
        def t5_close_picker():
            if page.locator("#t5PickClose").count() and page.locator("#t5PickClose").is_visible():
                page.click("#t5PickClose")
                page.wait_for_timeout(200)
        def t5_txt():
            return page.inner_text("#t5P100").replace("\n", " ").strip()
        def t5_visible():
            return page.locator("#t5P100").is_visible()

        t5_clear()
        t5_close_picker()
        check("TOP5 빈 상태: #t5P100 숨김·텍스트 없음", (not t5_visible()) and page.inner_text("#t5P100").strip() == "", page.inner_text("#t5P100"))

        # 복합(칼로리+나트륨): squid 402/1,140 + teumsae 434/1,372 → 418kcal(+5%) · 1,256mg(-20%) · 2종
        t5_add("seven-select-squid-alive-bokkeum-myeon")
        t5_add("gs25-teumsae-bigim-myeon")
        t5_close_picker()
        t = t5_txt()
        tf = t.replace(" ", "")
        check("TOP5 복합: 요약 줄 표시·라벨", t5_visible() and "TOP 5 100g당 평균" in t, t)
        check("TOP5 복합: 418kcal(+5%) · 1,256mg(-20%) · 2종 기준",
              "418kcal" in tf and "+5%" in t and "1,256mg" in tf and "-20%" in t and "TOP 5 중 100g당 지표 2종 기준" in t,
              t)
        chips_cls = page.evaluate("""() => Array.from(document.querySelectorAll('#t5P100 .dp100-d')).map(e => e.className)""")
        check("TOP5 복합: Δ 칩 클래스(up/down)", len(chips_cls) == 2 and "up" in chips_cls[0] and "down" in chips_cls[1], chips_cls)
        check("TOP5 복합: kcal·na 칩 둘 다 존재", page.locator('#t5P100 [data-t5p100="kcal"]').count() == 1 and page.locator('#t5P100 [data-t5p100="na"]').count() == 1)
        page.screenshot(path=os.path.join(SHOTS, "v56_top5_p100_ko.png"))

        # 칼로리만(나트륨 미확인 항목만): mishi-eolkeun-cup 338 + mishi-dambak-cup 331 → 335kcal(-16%)
        t5_clear()
        t5_add("mishi-eolkeun-cup")
        t5_add("mishi-dambak-cup")
        t5_close_picker()
        t = t5_txt()
        tf = t.replace(" ", "")
        check("TOP5 칼로리만: 335kcal(-16%) · 나트륨 칩 없음 · 2종 기준",
              t5_visible() and "335kcal" in tf and "-16%" in t and "mg" not in t and "·" not in t and "TOP 5 중 100g당 지표 2종 기준" in t and page.locator('#t5P100 [data-t5p100="na"]').count() == 0,
              t)

        # PER100 0종만: cu-cheatkey(미확인) + tomita(총중량 미확인) → 숨김
        t5_clear()
        t5_add("cu-cheatkey-myeolchi-kalguksu")
        t5_add("seven-premium-tomita-buta-mazesoba")
        t5_close_picker()
        check("TOP5 100g당 지표 0종: #t5P100 숨김·텍스트 없음", (not t5_visible()) and page.inner_text("#t5P100").strip() == "", page.inner_text("#t5P100"))
        # 다시 빈 TOP5
        t5_clear()
        check("TOP5 비우면 #t5P100 숨김", not t5_visible())

        # 6개 외언어: 라벨·기준 문구 번역 + 한글 누출 0 (복합 조합으로)
        t5_add("seven-select-squid-alive-bokkeum-myeon")
        t5_add("gs25-teumsae-bigim-myeon")
        t5_close_picker()
        for code in ("en", "zh", "ja", "th", "vi", "es"):
            set_lang(page, code)
            page.click('[data-tab="top5"]')
            page.wait_for_timeout(350)
            lt = t5_txt()
            lbl, base_lbl = D100[code][6]
            leak = _re.findall(r'[\uac00-\ud7a3]+', lt)
            check("%s TOP5 100g당 요약 줄 라벨·기준·Δ칩·한글 누출 0" % code,
                  t5_visible() and lbl in lt and base_lbl in lt and "418kcal" in lt.replace(" ", "") and "+5%" in lt and "-20%" in lt and not leak,
                  (lt[:140], leak[:3]))
            if code in ("en", "ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v56_top5_p100_%s.png" % code))
        set_lang(page, "ko")
        page.wait_for_timeout(150)
        t5_clear()  # 정리: TOP5 비움
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(300)

        # ---- 회귀: v55 뽑기 결과 100g당 지표 배지 (도감 평균 398kcal·1,566mg) ----
        res = page.evaluate("""() => {
            for (let i = 0; i < 150; i++) {
                document.querySelector('#pkRoll').click();
                const card = document.querySelector('#pkP100');
                if (card && card.querySelector('[data-pk100="na"]')) {
                    const k = card.querySelector('[data-pk100="kcal"] b');
                    const n = card.querySelector('[data-pk100="na"] b');
                    return {k: k ? k.innerText : null, n: n ? n.innerText : null, txt: card.innerText.replace(/\\s+/g, ' ').trim()};
                }
            }
            return null;
        }""")
        ok_pk = False
        if res and res["k"] and res["n"]:
            vk = int(res["k"].replace(",", "")); vn = int(res["n"].replace(",", ""))
            ok_pk = delta_txt(vk, P100_KCAL) in res["txt"] and delta_txt(vn, P100_NA) in res["txt"] and "100g당" in res["txt"]
        check("v55 회귀: 뽑기 100g당 배지 Δ칩(398/1,566 기준)", ok_pk, res)

        # ---- 회귀: v54 도감 필터 결과 ‘100g당 평균’ 요약 줄 ----
        check("요약 줄 #listSum 존재·기본 숨김", page.locator("#listSum").count() == 1 and not page.locator("#listSum").is_visible() and page.inner_text("#listSum").strip() == "", page.locator("#listSum").count())
        page.click('#countryChips [data-country="KR"]')
        page.wait_for_timeout(280)
        check("KR 필터 → 요약 줄 표시", page.locator("#listSum").is_visible())
        st = page.inner_text("#listSum").replace("\n", " ")
        sf = st.replace(" ", "")
        chips = page.locator('#listSum [data-lsum]').count()
        dchips = page.locator('#listSum .dp100-d').count()
        check("KR 요약 줄 내용(현재 534종 · 100g당 평균 · 384kcal · 1,345mg · -4%/-14% · 341종 기준)",
              "현재 534종" in st and "100g당 평균" in st and "384kcal" in sf and "1,345mg" in sf and "-4%" in st and "-14%" in st and "100g당 지표 341종 기준" in st and chips == 4 and dchips == 2, st)
        check("KR 요약 줄 칩 클래스 down", page.locator('#listSum .dp100-d.down').count() == 2, page.locator('#listSum .dp100-d.down').count())
        page.screenshot(path=os.path.join(SHOTS, "v56_list_summary_kr.png"))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        check("필터 초기화 → 요약 줄 숨김", not page.locator("#listSum").is_visible() and page.inner_text("#listSum").strip() == "")

        # 맵기 필터(아주 매움 32종 · 지표 16종 427kcal·1,455mg → +7% / -7%)
        page.click('#heatChips [data-heat="5"]')
        page.wait_for_timeout(300)
        st = page.inner_text("#listSum").replace("\n", " ")
        check("맵기 5 필터 요약 줄(현재 32종 · 427kcal · 1,455mg · +7%/-7% · 16종 기준)",
              "현재 32종" in st and "427kcal" in st.replace(" ", "") and "1,455mg" in st.replace(" ", "") and "+7%" in st and "-7%" in st and "100g당 지표 16종 기준" in st, st)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 검색: Jif 2종 → 440kcal · 1,334mg (+11% / -15%)
        search(page, "Jif")
        st = page.inner_text("#listSum").replace("\n", " ")
        check("검색 Jif 요약 줄(현재 2종 · 440kcal · 1,334mg · +11%/-15% · 2종 기준)",
              "현재 2종" in st and "440kcal" in st.replace(" ", "") and "1,334mg" in st.replace(" ", "") and "+11%" in st and "-15%" in st and "100g당 지표 2종 기준" in st, st)
        # 100g당 데이터 0건: 개수만, 수치 숨김
        search(page, "한일 진한 사골 떡칼국수")
        st = page.inner_text("#listSum").replace("\n", " ")
        has_num = page.locator('#listSum [data-lsum="kcal"]').count() == 0 and page.locator('#listSum [data-lsum="na"]').count() == 0 and page.locator('#listSum [data-lsum="base"]').count() == 0
        check("100g당 데이터 0건 검색 결과 요약 줄(현재 1종만 · 수치 숨김)", "현재 1종" in st and has_num and "kcal" not in st and "mg" not in st and "100g당 평균" not in st, st)
        page.click("#qClear")
        page.wait_for_timeout(250)
        check("검색 지우면 요약 줄 숨김", not page.locator("#listSum").is_visible())

        # 국가·원산 필터
        for code, cnt in [("KR", 534), ("JP", 107), ("US", 25), ("TH", 13), ("SG", 4), ("ID", 18), ("IN", 4), ("TW", 13), ("PH", 4), ("VN", 6), ("CN", 6), ("HK", 3), ("MY", 3)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 206종", imp == 206, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 3종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("cu-cheatkey-myeolchi-kalguksu", None, None, "2,100원", None, "2027.01.06", None, None),
            ("seven-select-squid-alive-bokkeum-myeon", "430", "1,220", "1,900원", "107g", "2025.10", "402", "1,140"),
            ("gs25-teumsae-bigim-myeon", "4,085", "12,920", "16,800원", "942g", "2024.04.18", "434", "1,372"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and won in t and "편의점 기준가" in t)
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f and "398" in f and "518종" in t and "1,566" in f
            else:
                ok = ok and "미확인" in t and "100g당 비교" not in t
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, kcal or "미확인", na or "-", won, pk or "-", pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 4종
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("seven-premium-tomita-buta-mazesoba", "750", "2,633", "268엔", None, "2026.12.08", None, None),
            ("seven-premium-sumire-allstars-miso", "523", "3,616", "600엔", "163g", "2026.08.02", "321", "2,218"),
            ("seven-premium-ninniku-shoyu-mazesoba", "750", "2,515", "248엔", "163g", "2027.01.06", "460", "1,543"),
            ("maruchan-tanakashoten-karaoni-tonkotsu", "494", "2,358", "248엔", "108g", "2027.01.11", "457", "2,183"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            ok = ok and kcal + "kcal" in f and na in f
            if pk:
                ok = ok and wt in f and pk in f and pn in f
            else:
                ok = ok and "100g당 비교" not in t and "미확인" in t
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, yen, rel, kcal, pk or "-", pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("nongshim-bowl-noodle-chipotle-shrimp-us", "🇺🇸 미국", "$1.99", "86g", "2026.09", "390", "1,820", "453", "2,116"),
            ("nongshim-bowl-noodle-spicy-cheese-us", "🇺🇸 미국", "$1.99", "86g", "2026.09", "380", "1,830", "442", "2,128"),
            ("weilih-cup-noodle-stewed-beef-tw", "🇹🇼 대만", "NT$20", "56g", None, "258", "1,462", "461", "2,611"),
            ("vedan-suiyuan-mala-milk-hotpot-noodle-tw", "🇹🇼 대만", "NT$39", "108g", None, "517", "2,205", "479", "2,042"),
            ("weilih-cup-noodle-hot-sour-shrimp-tw", "🇹🇼 대만", "NT$20", "58g", None, "267", "1,579", "460", "2,723"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and price in t and "현지 통화 기준" in t and wt in f
            if rel:
                ok = ok and rel in f
            ok = ok and kcal + "kcal" in f and na in f and pk in f and pn in f
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, badge, price, wt, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,566mg·518종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,566" in f and "518종" in t and "평균보다 32% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,566·518종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)

        # ---- v53 회귀: 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교 줄 ----
        def country_row(rid):
            t = open_detail(page, rid)
            box = page.locator("#sheetInner #p100Ctry")
            txt = box.inner_text().replace("\n", " ") if box.count() else ""
            chips = box.locator("[data-cp100]").count() if box.count() else 0
            names = box.evaluate("e => Array.from(e.querySelectorAll('[data-cp100]')).map(x => x.getAttribute('data-cp100'))") if box.count() else []
            close_detail(page)
            return t, txt, chips, names

        t, txt, chips, names = country_row("ottogi-light-cupnoodle-rose")
        tf = txt.replace(" ", "")
        check("KR 국가 평균 줄(🇰🇷 한국 평균 대비·384kcal·1,345mg)", "🇰🇷 한국 평균 대비" in txt and "384" in tf and "1,345" in tf and "kcal" in txt and "mg" in txt, txt)
        check("KR 국가 평균 대비 칩(-21%·+15%)", "-21%" in txt and "+15%" in txt and names == ["kcal", "na"], (txt, names))
        check("도감 전체 평균 비교 줄 그대로(398·1,566·518종)", "도감 평균 398" in t and "1,566" in t.replace(" ", "") and "518종" in t)

        t, txt, chips, names = country_row("maruchan-ganbare-jukensei-iriko-udon")
        tf = txt.replace(" ", "")
        check("JP 국가 평균 줄(🇯🇵 일본 평균 대비·424kcal·2,208mg·+4%·+5%)",
              "🇯🇵 일본 평균 대비" in txt and "424" in tf and "2,208" in tf and "+4%" in txt and "+5%" in txt, txt)

        t, txt, chips, names = country_row("nissin-cup-noodles-texas-bbq-us")
        tf = txt.replace(" ", "")
        check("US 국가 평균 줄(🇺🇸 미국 평균 대비·437kcal·1,598mg·+2%·-3%)",
              "🇺🇸 미국 평균 대비" in txt and "437" in tf and "1,598" in tf and "+2%" in txt and "-3%" in txt, txt)

        t, txt, chips, names = country_row("yamadai-sugomen-kyoto-fushimi-sakekasu-miso")
        check("나트륨 미확인 제품은 칼로리 칩만(JP 424kcal)", names == ["kcal"] and "424" in txt.replace(" ", "") and "mg" not in txt, (txt, names))

        t = open_detail(page, "hanil-jinhan-sagol-tteokkalguksu")
        has = page.locator("#sheetInner #per100").count() == 0 and page.locator("#sheetInner #p100Ctry").count() == 0
        check("한일 떡칼국수 100g당 지표·국가 평균 줄 없음", has)
        close_detail(page)

        # ---- v52 회귀: 도감 분포 카드 ‘국가별 100g당 평균 지표’ 토글 패널 ----
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(250)
        reset_filters(page)
        page.evaluate("document.querySelector('#distCard, #distTitle').scrollIntoView({block:'center'})")
        page.wait_for_timeout(200)
        tgl = page.locator('[data-distp100="1"]')
        check("국가별 100g당 평균 토글 표시", tgl.count() == 1 and page.locator("#distP100").count() == 0, tgl.count())
        tgl.click()
        page.wait_for_timeout(300)
        check("토글 클릭 → 패널 열림·aria-expanded=true", page.locator("#distP100").count() == 1 and page.locator('[data-distp100="1"]').get_attribute("aria-expanded") == "true")
        rows = page.locator("#distP100 [data-dp100row]")
        check("국가 행 13개", rows.count() == 13, rows.count())
        panel_txt = page.inner_text("#distP100")
        pf = panel_txt.replace(" ", "")
        check("도감 전체 평균 행(398kcal·1,566mg·518종)", "도감 전체 평균" in panel_txt and "398" in pf and "1,566" in pf and "518종" in panel_txt, panel_txt[:120].replace("\n", " "))
        row_txt = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace("\n", " ") for i in range(rows.count())}
        order = [page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row") for i in range(rows.count())]
        check("국가 정렬(종수 많은 순: KR·JP·US·ID·TW…)", order[:5] == ["KR", "JP", "US", "ID", "TW"] and order[-1] == "PH", order)
        kr, jp, us, idn, th_ = row_txt["KR"].replace(" ", ""), row_txt["JP"].replace(" ", ""), row_txt["US"].replace(" ", ""), row_txt["ID"].replace(" ", ""), row_txt["TH"].replace(" ", "")
        check("KR 행 341종·384kcal·1,345mg·-4%·-14%", "341종" in kr and "384" in kr and "1,345" in kr and "-4%" in kr and "-14%" in kr, row_txt["KR"])
        check("JP 행 95종·424kcal·2,208mg·+7%·+41%", "95종" in jp and "424" in jp and "2,208" in jp and "+7%" in jp and "+41%" in jp, row_txt["JP"])
        check("US 행 24종·437kcal·1,598mg·+10%·+2%", "24종" in us and "437" in us and "1,598" in us and "+10%" in us and "+2%" in us, row_txt["US"])
        check("ID 행 12종·447kcal·1,183mg·+12%·-24%", "12종" in idn and "447" in idn and "1,183" in idn and "+12%" in idn and "-24%" in idn, row_txt["ID"])
        check("TH 행 8종·431kcal·2,195mg·+8%·+40%", "8종" in th_ and "431" in th_ and "2,195" in th_ and "+8%" in th_ and "+40%" in th_, row_txt["TH"])
        page.locator("#distP100").screenshot(path=os.path.join(SHOTS, "v56_dist_p100_panel_ko.png"))
        page.locator('#distP100 [data-dp100row="JP"]').click()
        page.wait_for_timeout(350)
        check("JP 행 클릭 → 일본 필터 107종", grid_count(page) == 107, grid_count(page))
        reset_filters(page)
        page.wait_for_timeout(200)
        check("필터 초기화 후 740종", grid_count(page) == TOTAL and page.locator("#distP100").count() == 1, grid_count(page))
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(250)
        check("토글 다시 클릭 → 패널 닫힘", page.locator("#distP100").count() == 0)
        ptxt = page.inner_text("#picker .pk-pool")
        check("뽑기 기준 풀(740)", "740" in ptxt, ptxt)

        # ---- 7개국어: 분포 배지·국가 평균 대비 줄·신규 요약 줄 라벨 번역, 한글 누출 0 ----
        for code, (title, allavg, cntword, badge, ctry_lbl, sum_lbl, t5_lbl) in D100.items():
            if code == "ko":
                continue
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(350)
            reset_filters(page)
            check("%s 분포 배지 700" % code, page.inner_text("#distBadge").strip() == badge, page.inner_text("#distBadge"))
            if page.locator("#distP100").count() == 0:
                page.locator('[data-distp100="1"]').click()
                page.wait_for_timeout(280)
            body = page.inner_text("#distBody")
            rows_n = page.locator("#distP100 [data-dp100row]").count()
            leak = page.evaluate("""() => {
                const out = [];
                const b = document.querySelector('#distBody'); if (b) { const m = String(b.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const d = document.querySelector('#distBadge'); if (d) { const m = String(d.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            ok = (title in body and allavg in body and cntword in body and page.locator("#distP100").count() == 1 and rows_n == 13 and len(leak) == 0)
            check("%s 패널 제목·전체 평균·13행·한글 누출 0" % code, ok, (leak, rows_n))
            if page.locator("#distP100").count():
                page.locator('[data-distp100="1"]').click()
                page.wait_for_timeout(200)
            page.click('#countryChips [data-country="KR"]')
            page.wait_for_timeout(320)
            sum_txt = page.inner_text("#listSum").replace("\n", " ")
            sleak = page.evaluate("""() => { const el = document.querySelector('#listSum'); const m = String((el && el.innerText) || '').match(/[\\uac00-\\ud7a3]+/g); return m ? Array.from(new Set(m)).slice(0, 6) : []; }""")
            ok2 = (sum_lbl[0] in sum_txt and sum_lbl[1] in sum_txt and "341" in sum_txt.replace(" ", "") and "384" in sum_txt and "1,345" in sum_txt and len(sleak) == 0)
            check("%s 요약 줄 라벨·수치·한글 누출 0" % code, ok2, (sum_txt[:120], sleak))
            page.click("#filterReset")
            page.wait_for_timeout(220)
            for rid in ("seven-select-squid-alive-bokkeum-myeon", "seven-premium-tomita-buta-mazesoba", "weilih-cup-noodle-hot-sour-shrimp-tw"):
                t = open_detail(page, rid)
                ctry_txt = page.locator("#sheetInner #p100Ctry").inner_text() if page.locator("#sheetInner #p100Ctry").count() else ""
                dleak = page.evaluate("""() => {
                    const out = [];
                    const pick = (el) => { if (el) { const m = String(el.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); } };
                    pick(document.querySelector('#sheetInner .d-desc'));
                    pick(document.querySelector('#sheetInner #dTitle'));
                    pick(document.querySelector('#sheetInner #per100'));
                    pick(document.querySelector('#sheetInner #p100Ctry'));
                    return Array.from(new Set(out)).slice(0, 6);
                }""")
                ok3 = len(dleak) == 0 and len(t) > 40
                check("%s 신규 상세 한글 누출 0 — %s" % (code, rid), ok3, dleak)
                close_detail(page)
            set_lang(page, "ko")
            page.wait_for_timeout(150)

        # ---- 모바일(360px) 가로 넘침 0 (TOP5 100g당 요약 줄 + 도감 요약 줄 포함) ----
        mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
        mp = mctx.new_page()
        mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
        mp.on("dialog", lambda d: d.accept())
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.click('[data-tab="top5"]')
        mp.wait_for_timeout(300)
        mp.click("#t5Add")
        mp.wait_for_timeout(300)
        mp.locator('#t5Picker [data-t5pick="seven-select-squid-alive-bokkeum-myeon"]').scroll_into_view_if_needed()
        mp.click('#t5Picker [data-t5pick="seven-select-squid-alive-bokkeum-myeon"]')
        mp.wait_for_timeout(250)
        if not mp.locator("#t5Picker").is_visible():
            mp.click("#t5Add")
            mp.wait_for_timeout(300)
        mp.locator('#t5Picker [data-t5pick="gs25-teumsae-bigim-myeon"]').scroll_into_view_if_needed()
        mp.click('#t5Picker [data-t5pick="gs25-teumsae-bigim-myeon"]')
        mp.wait_for_timeout(220)
        if mp.locator("#t5PickClose").is_visible():
            mp.click("#t5PickClose")
            mp.wait_for_timeout(200)
        mob0 = mp.evaluate("""() => {
            const de = document.documentElement;
            const s = document.querySelector('#t5P100');
            const r = s ? s.getBoundingClientRect() : null;
            const kids = s ? Array.from(s.children).map(c => c.getBoundingClientRect().right) : [];
            return {sw: de.scrollWidth, iw: window.innerWidth, vis: s ? !!(s.offsetWidth || s.offsetHeight) : false,
                    lw: s ? s.scrollWidth : -1, lc: s ? s.clientWidth : -1,
                    l: r ? r.left : -1, rr: r ? r.right : -1, maxKid: kids.length ? Math.max(...kids) : -1,
                    txt: s ? (s.innerText || '').replace(/\\s+/g, ' ').trim() : ''};
        }""")
        check("모바일 360px TOP5 100g당 요약 줄 넘침 0", mob0["sw"] <= mob0["iw"] + 1 and mob0["vis"] and mob0["lw"] <= mob0["lc"] + 1 and mob0["maxKid"] <= mob0["iw"] + 1 and "418kcal" in mob0["txt"].replace(" ", "") and "+5%" in mob0["txt"], mob0)
        mp.screenshot(path=os.path.join(SHOTS, "v56_top5_p100_mobile_ko.png"))
        mp.click("#t5Clear")
        mp.wait_for_timeout(250)
        mp.click('[data-tab="dex"]')
        mp.wait_for_timeout(300)
        mp.click('#countryChips [data-country="KR"]')
        mp.wait_for_timeout(320)
        mob = mp.evaluate("""() => {
            const de = document.documentElement;
            const s = document.querySelector('#listSum');
            return {sw: de.scrollWidth, iw: window.innerWidth,
                    lw: s ? s.scrollWidth : -1, lc: s ? s.clientWidth : -1,
                    vis: s ? !!(s.offsetWidth || s.offsetHeight) : false};
        }""")
        check("모바일 360px 문서 가로 넘침 0(요약 줄)", mob["sw"] <= mob["iw"] + 1 and mob["vis"], mob)
        check("모바일 360px #listSum 가로 넘침 0", mob["lw"] <= mob["lc"] + 1 and mob["lc"] > 0, mob)
        mp.screenshot(path=os.path.join(SHOTS, "v56_list_summary_mobile_ko.png"))
        mctx.close()

        broken = page.evaluate("""() => { const o = []; document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) o.push(im.getAttribute('src')); }); return o; }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 0", len(bad_status) == 0, bad_status[:3])
        browser.close()

    print("\nSMOKE RESULT:", "PASS" if not fails else "FAIL " + str(fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
