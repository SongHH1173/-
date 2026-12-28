#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v55 로컬 실렌더 스모크 — 728종(신규 13종: 국내 3 + 일본 5 + 해외 5) ·
도감 필터 결과 ‘100g당 평균’ 요약 줄(7개국어, 전체 평균 대비 ±% 칩·지표 종수·0건이면 수치 숨김) ·
‘오늘 뭐 먹지?’ 뽑기 결과 100g당 지표 배지 · v53 같은 국가 평균 대비 줄 회귀 · v52 국가별 100g당 평균 패널 회귀 · 신규 13종 800×800 로컬 포스터 ·
100g당 지표 508종(평균 397kcal·1,556mg) · 모바일 360px 가로 넘침 0 · 깨진 이미지 0 · 콘솔/요청 오류 0 ·
비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v55_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-jinhan-jang-kaljebi-2p", "mishi-mapssa-cup", "ottogi-cupnoodle-jjasullang"]
NEW_JP = ["famima-yasai-tantanmen", "seven-premium-rayu-niku-soba", "ikemori-kuro-kakumei-soba",
          "famima-junren-kaori-shoyu-ramen", "lawson-kitsune-udon-150"]
NEW_OV = ["kingcar-kavalan-whisky-beef-noodle-tw", "vedan-shuangxiangpao-scallion-beef-noodle-tw",
          "popmie-goreng-cabe-ijo-cup-id", "cj-ohya-mi-goreng-ayam-pedas-id",
          "weilih-supiaoxiang-coriander-radish-noodle-tw"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

# 언어별: 국가별 100g당 평균 제목, 도감 전체 평균, 종 표기, 700종 돌파 배지, 같은 국가 평균 대비 라벨 조각, 요약 줄 라벨 쌍
D100 = {
    "ko": ("국가별 100g당 평균", "도감 전체 평균", "종", "700종 돌파", "평균 대비", ("현재", "100g당 평균")),
    "en": ("Per-100 g country averages", "Dex overall average", "items", "Past 700", "average", ("Showing", "per-100 g avg")),
    "zh": ("各国每100克平均", "图鉴整体平均", "种", "突破700种", "平均值相比", ("当前", "每100克平均")),
    "ja": ("国別100gあたり平均", "図鑑全体の平均", "種", "700種突破", "の平均と比較", ("現在", "100gあたり平均")),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "ค่าเฉลี่ยรวมของสมุด", "รายการ", "เกิน 700 ชนิด", "เทียบค่าเฉลี่ย", ("ขณะนี้", "เฉลี่ยต่อ 100 กรัม")),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Trung bình toàn bộ sổ tay", "món", "Vượt 700 loại", "So với trung bình", ("Hiện có", "Trung bình mỗi 100 g")),
    "es": ("Media por 100 g por país", "Media general del catálogo", "productos", "Más de 700", "Frente a la media de", ("Mostrando", "Media por 100 g")),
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
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = grid_count(page)
        check("도감 728장", n == 728, n)
        check("푸터 v55", "v55" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=55 (4곳)", page.content().count("?v=55") >= 4, page.content().count("?v=55"))
        check("분포 배지 700종 돌파", page.inner_text("#distBadge").strip() == "700종 돌파", page.inner_text("#distBadge"))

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

        # ---- v55 신규 기능: ‘오늘 뭐 먹지?’ 뽑기 결과 카드 100g당 지표 배지(도감 평균 397kcal·1,556mg) ----
        import math, re as _re
        def jsround(x):
            return int(math.floor(x + 0.5))
        def delta_txt(v, avg):
            d = jsround((v - avg) / avg * 100.0)
            if d == 0:
                return "±0%"
            return ("+" if d > 0 else "") + "%d%%" % d
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(350)
        res = page.evaluate("""() => {
            const out = {both: null, onlyK: null, none: null, bad: []};
            const segs = document.querySelectorAll('[data-pk]');
            for (const s of segs) { if (s.getAttribute('data-pkv') === 'any' && !s.classList.contains('on')) s.click(); }
            for (const t of ['unseen','recent','micro','lowNa','value','light','p100kcal','p100na']) {
                const b = document.querySelector('[data-pktoggle="' + t + '"]');
                if (b && b.getAttribute('aria-pressed') === 'true') b.click();
            }
            for (let i = 0; i < 150; i++) {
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
                    else if (nh) { if (!out.both) out.both = {id: pid, txt: txt, cls: card.className}; }
                    else { if (!out.onlyK) out.onlyK = {id: pid, txt: txt}; }
                }
                if (out.both && out.onlyK && out.none) break;
            }
            return out;
        }""")
        check("뽑기 배지 세 경우(복합/칼로리만/없음) 존재", bool(res["both"]) and bool(res["onlyK"]) and bool(res["none"]) and not res["bad"], res)
        bt = res["both"]["txt"] if res["both"] else ""
        mk = _re.search(r'([\d,]+) kcal\s*([+-]?\d+%|±0%)', bt)
        mn = _re.search(r'([\d,]+) mg\s*([+-]?\d+%|±0%)', bt)
        ok_b = bool(mk) and bool(mn) and "100g당" in bt
        if ok_b:
            vk, dk = int(mk.group(1).replace(",", "")), mk.group(2)
            vn, dn = int(mn.group(1).replace(",", "")), mn.group(2)
            ok_b = dk == delta_txt(vk, 397) and dn == delta_txt(vn, 1556) and res["both"]["cls"].strip() == "pk-p100"
        check("뽑기 배지 복합 항목(100g당 kcal·mg + 도감 평균 대비 ±% 칩)", ok_b, bt)
        ot = res["onlyK"]["txt"] if res["onlyK"] else ""
        check("나트륨 미확인 항목은 칼로리만(칼로리 칩만, mg 없음)", "kcal" in ot and "mg" not in ot and "100g당" in ot, ot)
        page.evaluate("""() => { const c = document.querySelector('#pkP100'); if (c) c.scrollIntoView({block: 'center'}); }""")
        page.wait_for_timeout(200)
        page.screenshot(path=os.path.join(SHOTS, "v55_pick_badge_ko.png"), full_page=False)
        # v50 토글 연결: 저칼로리 토글 켜면 배지 강조(hi)·kcal 칩 data-pk100on
        page.click('[data-pktoggle="p100kcal"]')
        page.wait_for_timeout(220)
        hi = page.evaluate("""() => {
            for (let i = 0; i < 60; i++) {
                document.querySelector('#pkRoll').click();
                const c = document.querySelector('#pkP100');
                if (c) { const k = c.querySelector('[data-pk100="kcal"]'); return {cls: c.className, on: k ? k.getAttribute('data-pk100on') : null, txt: c.innerText.replace(/\\s+/g, ' ').trim()}; }
            }
            return null;
        }""")
        check("v50 저칼로리 토글 켜면 배지 강조(.hi)·kcal 칩 표시", bool(hi) and "hi" in hi["cls"] and hi["on"] == "1", hi)
        page.click('[data-pktoggle="p100kcal"]')
        page.wait_for_timeout(200)
        # 6개 외언어: 배지 라벨 번역·한글 누출 0
        BL = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code, lbl in BL.items():
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(300)
            b = page.evaluate("""() => {
                for (let i = 0; i < 80; i++) {
                    document.querySelector('#pkRoll').click();
                    const c = document.querySelector('#pkP100');
                    if (c) return {txt: c.innerText.replace(/\\s+/g, ' ').trim(), html: c.outerHTML};
                }
                return null;
            }""")
            leak = _re.findall(r'[\uac00-\ud7a3]+', (b or {}).get("txt", ""))
            check("%s 뽑기 배지 라벨 번역·한글 누출 0" % code, bool(b) and lbl in b["txt"] and not leak, (b["txt"] if b else None, leak[:3]))
            set_lang(page, "ko")
            page.wait_for_timeout(150)

        # ---- 회귀: v54 도감 필터 결과 ‘100g당 평균’ 요약 줄 ----
        check("요약 줄 #listSum 존재·기본 숨김", page.locator("#listSum").count() == 1 and not page.locator("#listSum").is_visible() and page.inner_text("#listSum").strip() == "", page.locator("#listSum").count())
        page.click('#countryChips [data-country="KR"]')
        page.wait_for_timeout(280)
        check("KR 필터 → 요약 줄 표시", page.locator("#listSum").is_visible())
        st = page.inner_text("#listSum").replace("\n", " ")
        sf = st.replace(" ", "")
        chips = page.locator('#listSum [data-lsum]').count()
        dchips = page.locator('#listSum .dp100-d').count()
        check("KR 요약 줄 내용(현재 531종 · 100g당 평균 · 384kcal · 1,345mg · -3%/-14% · 339종 기준)",
              "현재 531종" in st and "100g당 평균" in st and "384kcal" in sf and "1,345mg" in sf and "-3%" in st and "-14%" in st and "100g당 지표 339종 기준" in st and chips == 4 and dchips == 2, st)
        check("KR 요약 줄 칩 클래스 down", page.locator('#listSum .dp100-d.down').count() == 2, page.locator('#listSum .dp100-d.down').count())
        page.screenshot(path=os.path.join(SHOTS, "v55_list_summary_kr.png"))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        check("필터 초기화 → 요약 줄 숨김", not page.locator("#listSum").is_visible() and page.inner_text("#listSum").strip() == "")

        # 맵기 필터(아주 매움 31종 · 지표 15종 430kcal·1,469mg → +8% / -5%)
        page.click('#heatChips [data-heat="5"]')
        page.wait_for_timeout(300)
        st = page.inner_text("#listSum").replace("\n", " ")
        check("맵기 5 필터 요약 줄(현재 32종 · 427kcal · 1,455mg · +8%/-6% · 16종 기준)",
              "현재 32종" in st and "427kcal" in st.replace(" ", "") and "1,455mg" in st.replace(" ", "") and "+8%" in st and "-6%" in st and "100g당 지표 16종 기준" in st, st)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 검색: Jif 2종 → 440kcal · 1,334mg (+11% / -14%)
        search(page, "Jif")
        st = page.inner_text("#listSum").replace("\n", " ")
        check("검색 Jif 요약 줄(현재 2종 · 440kcal · 1,334mg · +11%/-14% · 2종 기준)",
              "현재 2종" in st and "440kcal" in st.replace(" ", "") and "1,334mg" in st.replace(" ", "") and "+11%" in st and "-14%" in st and "100g당 지표 2종 기준" in st, st)
        # 100g당 데이터 0건: 개수만, 수치 숨김
        search(page, "한일 진한 사골 떡칼국수")
        st = page.inner_text("#listSum").replace("\n", " ")
        has_num = page.locator('#listSum [data-lsum="kcal"]').count() == 0 and page.locator('#listSum [data-lsum="na"]').count() == 0 and page.locator('#listSum [data-lsum="base"]').count() == 0
        check("100g당 데이터 0건 검색 결과 요약 줄(현재 1종만 · 수치 숨김)", "현재 1종" in st and has_num and "kcal" not in st and "mg" not in st and "100g당 평균" not in st, st)
        page.click("#qClear")
        page.wait_for_timeout(250)
        check("검색 지우면 요약 줄 숨김", not page.locator("#listSum").is_visible())

        # 국가·원산 필터
        for code, cnt in [("KR", 531), ("JP", 103), ("US", 23), ("TH", 13), ("SG", 4), ("ID", 18), ("IN", 4), ("TW", 10), ("PH", 4), ("VN", 6), ("CN", 6), ("HK", 3), ("MY", 3)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 197종", imp == 197, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 3종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("ottogi-jinhan-jang-kaljebi-2p", "600", "2,246", "8,980원", "467g", None, "257", "962"),
            ("mishi-mapssa-cup", "495", "1,570", "2,800원", "126g", "2024.11.06", "393", "1,246"),
            ("ottogi-cupnoodle-jjasullang", "165", "370", "1,680원", "41g", "2026.05.12", "402", "902"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and won in t and "편의점 기준가" in t)
            ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f and "397" in f and "508종" in t and "1,556" in f
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·100g %s/%s·508종 평균)" % (rid, kcal, na, won, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("famima-yasai-tantanmen", "332", "2,319", "221엔", "91g", "2026.12.08", "365", "2,548"),
            ("seven-premium-rayu-niku-soba", "315", "1,533", "168엔", "67g", "2026.12.08", "470", "2,288"),
            ("ikemori-kuro-kakumei-soba", "312", "2,122", "330엔", "107g", "2026.11.20", "292", "1,983"),
            ("famima-junren-kaori-shoyu-ramen", "454", "2,555", "267엔", "104g", "2026.11.24", "437", "2,457"),
            ("lawson-kitsune-udon-150", "440", "1,808", "179엔", "101g", "2026.11.24", "436", "1,790"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, yen, rel, kcal, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("kingcar-kavalan-whisky-beef-noodle-tw", "🇹🇼 대만", "NT$99", "203g", "2026.12.10", "535", "2,298", "264", "1,132"),
            ("vedan-shuangxiangpao-scallion-beef-noodle-tw", "🇹🇼 대만", "NT$35", None, "2026.10.28", None, None, None, None),
            ("popmie-goreng-cabe-ijo-cup-id", "🇮🇩 인도네시아", "Rp 6,500", "75g", "2026.12", None, None, None, None),
            ("cj-ohya-mi-goreng-ayam-pedas-id", "🇮🇩 인도네시아", "Rp 5,700", "75g", "2026.12", None, None, None, None),
            ("weilih-supiaoxiang-coriander-radish-noodle-tw", "🇹🇼 대만", None, "80g", "2026.11.17", None, None, None, None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t
            if price:
                ok = ok and price in t and "현지 통화 기준" in t
            if wt:
                ok = ok and wt in f
            if rel:
                ok = ok and rel in f
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and pk in f and pn in f
            else:
                ok = ok and ("100g당 비교" not in t) and "미확인" in t
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, badge, price or "-", wt or "-", pk or "-", pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,554mg·499종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "397" in f and "1,556" in f and "508종" in t and "평균보다 33% 높음" in t)
        check("100g당 지표 평균 갱신(397·1,556·508종)", ok, t[-220:].replace("\n", " "))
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

        # 한국: 로제 304kcal·1,549mg vs 한국 평균 384·1,348 → -21% / +15%
        t, txt, chips, names = country_row("ottogi-light-cupnoodle-rose")
        tf = txt.replace(" ", "")
        check("KR 국가 평균 줄(🇰🇷 한국 평균 대비·384kcal·1,345mg)", "🇰🇷 한국 평균 대비" in txt and "384" in tf and "1,345" in tf and "kcal" in txt and "mg" in txt, txt)
        check("KR 국가 평균 대비 칩(-21%·+15%)", "-21%" in txt and "+15%" in txt and names == ["kcal", "na"], (txt, names))
        check("도감 전체 평균 비교 줄 그대로(397·1,556·508종)", "도감 평균 397" in t and "1,556" in t.replace(" ", "") and "508종" in t)

        # 일본: 우동 441kcal·2,328mg vs 일본 평균 426·2,216 → +4% / +5%
        t, txt, chips, names = country_row("maruchan-ganbare-jukensei-iriko-udon")
        tf = txt.replace(" ", "")
        check("JP 국가 평균 줄(🇯🇵 일본 평균 대비·425kcal·2,216mg·+4%·+5%)",
              "🇯🇵 일본 평균 대비" in txt and "425" in tf and "2,216" in tf and "+4%" in txt and "+5%" in txt, txt)

        # 미국: 텍사스 BBQ 447kcal·1,553mg vs 미국 평균 436·1,551 → +3% / ±0%
        t, txt, chips, names = country_row("nissin-cup-noodles-texas-bbq-us")
        tf = txt.replace(" ", "")
        check("US 국가 평균 줄(🇺🇸 미국 평균 대비·436kcal·1,551mg·+3%·±0%)",
              "🇺🇸 미국 평균 대비" in txt and "436" in tf and "1,551" in tf and "+3%" in txt and "±0%" in txt, txt)

        # 나트륨 값이 없는 제품은 칼로리만 비교
        t, txt, chips, names = country_row("yamadai-sugomen-kyoto-fushimi-sakekasu-miso")
        check("나트륨 미확인 제품은 칼로리 칩만(JP 425kcal)", names == ["kcal"] and "425" in txt.replace(" ", "") and "mg" not in txt, (txt, names))

        # 100g당 지표 없는 제품(한일 떡칼국수)은 국가 비교 줄도 없음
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
        check("도감 전체 평균 행(397kcal·1,556mg·508종)", "도감 전체 평균" in panel_txt and "397" in pf and "1,556" in pf and "508종" in panel_txt, panel_txt[:120].replace("\n", " "))
        row_txt = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace("\n", " ") for i in range(rows.count())}
        order = [page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row") for i in range(rows.count())]
        check("국가 정렬(종수 많은 순: KR·JP·US·ID·TH…)", order[:5] == ["KR", "JP", "US", "ID", "TH"] and order[-1] == "PH", order)
        kr, jp, us, idn, th_ = row_txt["KR"].replace(" ", ""), row_txt["JP"].replace(" ", ""), row_txt["US"].replace(" ", ""), row_txt["ID"].replace(" ", ""), row_txt["TH"].replace(" ", "")
        check("KR 행 339종·384kcal·1,345mg·-3%·-14%", "339종" in kr and "384" in kr and "1,345" in kr and "-3%" in kr and "-14%" in kr, row_txt["KR"])
        check("JP 행 92종·425kcal·2,216mg·+7%·+42%", "92종" in jp and "425" in jp and "2,216" in jp and "+7%" in jp and "+42%" in jp, row_txt["JP"])
        check("US 행 22종·436kcal·1,551mg·+10%·±0%", "22종" in us and "436" in us and "1,551" in us and "+10%" in us and "±0%" in us, row_txt["US"])
        check("ID 행 12종·447kcal·1,183mg·+13%·-24%", "12종" in idn and "447" in idn and "1,183" in idn and "+13%" in idn and "-24%" in idn, row_txt["ID"])
        check("TH 행 8종·431kcal·2,195mg·+9%·+41%", "8종" in th_ and "431" in th_ and "2,195" in th_ and "+9%" in th_ and "+41%" in th_, row_txt["TH"])
        page.locator("#distP100").screenshot(path=os.path.join(SHOTS, "v55_dist_p100_panel_ko.png"))
        page.locator('#distP100 [data-dp100row="JP"]').click()
        page.wait_for_timeout(350)
        check("JP 행 클릭 → 일본 필터 103종", grid_count(page) == 103, grid_count(page))
        reset_filters(page)
        page.wait_for_timeout(200)
        check("필터 초기화 후 728종", grid_count(page) == 728 and page.locator("#distP100").count() == 1, grid_count(page))
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(250)
        check("토글 다시 클릭 → 패널 닫힘", page.locator("#distP100").count() == 0)
        ptxt = page.inner_text("#picker .pk-pool")
        check("뽑기 기준 풀(728)", "728" in ptxt, ptxt)

        # ---- 7개국어: 분포 배지·국가 평균 대비 줄·신규 요약 줄 라벨 번역, 한글 누출 0 ----
        for code, (title, allavg, cntword, badge, ctry_lbl, sum_lbl) in D100.items():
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
            # 신규 요약 줄: KR 필터 라벨 번역 + 한글 누출 0
            page.click('#countryChips [data-country="KR"]')
            page.wait_for_timeout(320)
            sum_txt = page.inner_text("#listSum").replace("\n", " ")
            sleak = page.evaluate("""() => { const el = document.querySelector('#listSum'); const m = String((el && el.innerText) || '').match(/[\\uac00-\\ud7a3]+/g); return m ? Array.from(new Set(m)).slice(0, 6) : []; }""")
            ok2 = (sum_lbl[0] in sum_txt and sum_lbl[1] in sum_txt and "339" in sum_txt.replace(" ", "") and "384" in sum_txt and "1,345" in sum_txt and len(sleak) == 0)
            check("%s 요약 줄 라벨·수치·한글 누출 0" % code, ok2, (sum_txt[:120], sleak))
            if code in ("en", "ja", "th", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v55_list_summary_kr_%s.png" % code))
            page.click("#filterReset")
            page.wait_for_timeout(220)
            # 신규 상세: 이름·설명·국가 평균 줄 한글 누출 0
            for rid in ("famima-yasai-tantanmen", "kingcar-kavalan-whisky-beef-noodle-tw", "weilih-supiaoxiang-coriander-radish-noodle-tw"):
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

        # ---- 모바일(360px) 가로 넘침 0 (요약 줄 포함) ----
        mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
        mp = mctx.new_page()
        mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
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
        mp.screenshot(path=os.path.join(SHOTS, "v55_list_summary_mobile_ko.png"))
        # 100g당 데이터 없는 목록(검색 1종) 모바일
        mp.fill("#q", "한일 진한 사골 떡칼국수")
        mp.wait_for_timeout(300)
        mob2 = mp.evaluate("""() => { const de = document.documentElement; const s = document.querySelector('#listSum'); return {sw: de.scrollWidth, iw: window.innerWidth, lw: s ? s.scrollWidth : -1, lc: s ? s.clientWidth : -1, t: s ? (s.innerText||'').trim() : ''}; }""")
        check("모바일 360px 0건 요약 줄 넘침 0·내용", mob2["sw"] <= mob2["iw"] + 1 and mob2["lw"] <= mob2["lc"] + 1 and "현재 1종" in mob2["t"], mob2)
        # v55 모바일(360px): 뽑기 결과 카드 100g당 배지 가로 넘침 0
        mp.click('[data-tab="dex"]')
        mp.wait_for_timeout(320)
        mb = mp.evaluate("""() => {
            for (let i = 0; i < 80; i++) {
                document.querySelector('#pkRoll').click();
                const c = document.querySelector('#pkP100');
                if (c) {
                    const r = c.getBoundingClientRect();
                    const de = document.documentElement;
                    return {sw: de.scrollWidth, iw: window.innerWidth, l: r.left, rr: r.right, w: r.width, txt: c.innerText.replace(/\\s+/g, ' ').trim()};
                }
            }
            return null;
        }""")
        check("모바일 360px 뽑기 배지 가로 넘침 0", bool(mb) and mb["sw"] <= mb["iw"] + 1 and mb["l"] >= 0 and mb["rr"] <= mb["iw"] + 1, mb)
        mp.evaluate("""() => { const c = document.querySelector('#pkP100'); if (c) c.scrollIntoView({block: 'center'}); }""")
        mp.wait_for_timeout(200)
        mp.screenshot(path=os.path.join(SHOTS, "v55_pick_badge_mobile_ko.png"))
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
