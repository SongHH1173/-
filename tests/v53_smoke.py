#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v53 로컬 실렌더 스모크 — 702종(신규 13종: 국내 3 + 일본 5 + 해외 5) ·
700종 돌파 배지(7개국어) · 상세 시트 100g당 비교 ‘같은 국가 평균 대비’ 줄(v52 distP100List 재사용, 7개국어) ·
v52 국가별 100g당 평균 패널 회귀 · 신규 13종 800×800 로컬 포스터 · 100g당 지표 490종(평균 398kcal·1,554mg) ·
모바일 360px 가로 넘침 0 · 깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v53_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-light-cupnoodle-rose", "ottogi-light-cupnoodle-jjimdak", "hanil-jinhan-sagol-tteokkalguksu"]
NEW_JP = ["maruchan-ganbare-jukensei-iriko-udon", "maruchan-ganbare-jukensei-iriko-shoyu",
          "acecook-tatelong-wakame-bancho-ninniku-shoyu", "sanyo-hotate-biyori-hotate-chowder-noodle",
          "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio"]
NEW_OV = ["nissin-cup-noodles-texas-bbq-us", "nissin-cup-noodles-lemon-pepper-wings-us",
          "maruchan-gold-spicy-creamy-chicken-us", "unipresident-dabutie-bianjiang-mayouji-tw",
          "indomie-hype-abis-nyemek-banglahdese-kari-id"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

# 언어별: 국가별 100g당 평균 제목, 도감 전체 평균, 종 표기, 700종 돌파 배지, 같은 국가 평균 대비 라벨 조각
D100 = {
    "ko": ("국가별 100g당 평균", "도감 전체 평균", "종", "700종 돌파", "평균 대비"),
    "en": ("Per-100 g country averages", "Dex overall average", "items", "Past 700", "average"),
    "zh": ("各国每100克平均", "图鉴整体平均", "种", "突破700种", "平均值相比"),
    "ja": ("国別100gあたり平均", "図鑑全体の平均", "種", "700種突破", "の平均と比較"),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "ค่าเฉลี่ยรวมของสมุด", "รายการ", "เกิน 700 ชนิด", "เทียบค่าเฉลี่ย"),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Trung bình toàn bộ sổ tay", "món", "Vượt 700 loại", "So với trung bình"),
    "es": ("Media por 100 g por país", "Media general del catálogo", "productos", "Más de 700", "Frente a la media de"),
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
        check("도감 702장", n == 702, n)
        check("푸터 v53", "v53" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=53 (4곳)", page.content().count("?v=53") >= 4, page.content().count("?v=53"))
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

        # 국가·원산 필터
        for code, cnt in [("KR", 525), ("JP", 93), ("US", 20), ("TH", 11), ("SG", 4), ("ID", 16), ("IN", 4), ("TW", 7), ("PH", 4), ("VN", 6), ("CN", 6), ("HK", 3), ("MY", 3)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 177종", imp == 177, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 3종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("ottogi-light-cupnoodle-rose", "155", "790", "1,680원", "51g", "2026.05.18", "304", "1,549"),
            ("ottogi-light-cupnoodle-jjimdak", "135", "500", "1,680원", "45g", "2026.05.18", "300", "1,111"),
            ("hanil-jinhan-sagol-tteokkalguksu", None, None, "4,700원", None, "2026.12.20", None, None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and won in t and "편의점 기준가" in t)
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f and "398" in f and "490종" in t and "1,554" in f
            else:
                ok = ok and ("100g당 비교" not in t)
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, kcal or "-", na or "-", won, pk, pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("maruchan-ganbare-jukensei-iriko-udon", "335", "1,769", "248엔", "76g", "2027.01.01", "441", "2,328"),
            ("maruchan-ganbare-jukensei-iriko-shoyu", "291", "2,004", "248엔", "92g", "2027.01.01", "316", "2,178"),
            ("acecook-tatelong-wakame-bancho-ninniku-shoyu", "373", "2,751", "298엔", "97g", "2026.12.21", "385", "2,836"),
            ("sanyo-hotate-biyori-hotate-chowder-noodle", "432", "2,201", "288엔", "99g", "2026.12.01", "436", "2,223"),
            ("sanyo-sapporo-ichiban-ramen-hisui-jidori-shio", "427", "2,240", "288엔", "92g", "2026.11.03", "464", "2,435"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f
            check("%s 상세(%s·%s·%skcal·%s·100g %s/%s)" % (rid, yen, rel, kcal, na, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("nissin-cup-noodles-texas-bbq-us", "🇺🇸 미국", "$1.18", "85g", "2026.06.09", "380", "1,320", "447", "1,553"),
            ("nissin-cup-noodles-lemon-pepper-wings-us", "🇺🇸 미국", "$1.18", "85g", "2026.01.21", "380", "1,230", "447", "1,447"),
            ("maruchan-gold-spicy-creamy-chicken-us", "🇺🇸 미국", "$2.40", "94.6g", None, "360", "1,720", "381", "1,818"),
            ("unipresident-dabutie-bianjiang-mayouji-tw", "🇹🇼 대만", "NT$89", "204g", None, "573", "2,077", "281", "1,018"),
            ("indomie-hype-abis-nyemek-banglahdese-kari-id", "🇮🇩 인도네시아", "Rp 3,200", "80g", "2025.06.01", "380", "1,010", "475", "1,263"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and price.replace(" ", "") in f and "현지 통화 기준" in t
            if wt:
                ok = ok and wt in f
            if rel:
                ok = ok and rel in f
            ok = ok and kcal + "kcal" in f and na in f and pk in f and pn in f
            check("%s 상세(%s·%s·%skcal·%s·100g %s/%s)" % (rid, badge, price, kcal, na, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,554mg·490종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,554" in f and "490종" in t and "평균보다 33% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,554·490종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)

        # ---- v53 신규 기능: 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교 줄 ----
        def country_row(rid):
            t = open_detail(page, rid)
            box = page.locator("#sheetInner #p100Ctry")
            txt = box.inner_text().replace("\n", " ") if box.count() else ""
            chips = box.locator("[data-cp100]").count() if box.count() else 0
            names = box.evaluate("e => Array.from(e.querySelectorAll('[data-cp100]')).map(x => x.getAttribute('data-cp100'))") if box.count() else []
            close_detail(page)
            return t, txt, chips, names

        # 한국: 로제 304kcal·1,549mg vs 한국 평균 386·1,351 → -21% / +15%
        t, txt, chips, names = country_row("ottogi-light-cupnoodle-rose")
        tf = txt.replace(" ", "")
        check("KR 국가 평균 줄(🇰🇷 한국 평균 대비·386kcal·1,351mg)", "🇰🇷 한국 평균 대비" in txt and "386" in tf and "1,351" in tf and "kcal" in txt and "mg" in txt, txt)
        check("KR 국가 평균 대비 칩(-21%·+15%)", "-21%" in txt and "+15%" in txt and names == ["kcal", "na"], (txt, names))
        check("도감 전체 평균 비교 줄 그대로(398·1,554·490종)", "도감 평균 398" in t and "1,554" in t.replace(" ", "") and "490종" in t)
        page.screenshot(path=os.path.join(SHOTS, "v53_detail_country_ko.png"))

        # 일본: 우동 441kcal·2,328mg vs 일본 평균 425·2,219 → +4% / +5%
        t, txt, chips, names = country_row("maruchan-ganbare-jukensei-iriko-udon")
        tf = txt.replace(" ", "")
        check("JP 국가 평균 줄(🇯🇵 일본 평균 대비·425kcal·2,219mg·+4%·+5%)",
              "🇯🇵 일본 평균 대비" in txt and "425" in tf and "2,219" in tf and "+4%" in txt and "+5%" in txt, txt)

        # 미국: 텍사스 BBQ 447kcal·1,553mg vs 미국 평균 438·1,591 → +2% / -2%
        t, txt, chips, names = country_row("nissin-cup-noodles-texas-bbq-us")
        tf = txt.replace(" ", "")
        check("US 국가 평균 줄(🇺🇸 미국 평균 대비·438kcal·1,591mg·+2%·-2%)",
              "🇺🇸 미국 평균 대비" in txt and "438" in tf and "1,591" in tf and "+2%" in txt and "-2%" in txt, txt)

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
        check("도감 전체 평균 행(398kcal·1,554mg·490종)", "도감 전체 평균" in panel_txt and "398" in pf and "1,554" in pf and "490종" in panel_txt, panel_txt[:120].replace("\n", " "))
        row_txt = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace("\n", " ") for i in range(rows.count())}
        order = [page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row") for i in range(rows.count())]
        check("국가 정렬(종수 많은 순: KR·JP·US·ID·TH…)", order[:5] == ["KR", "JP", "US", "ID", "TH"] and order[-1] == "PH", order)
        kr, jp, us, idn, th_ = row_txt["KR"].replace(" ", ""), row_txt["JP"].replace(" ", ""), row_txt["US"].replace(" ", ""), row_txt["ID"].replace(" ", ""), row_txt["TH"].replace(" ", "")
        check("KR 행 333종·386kcal·1,351mg·-3%·-13%", "333종" in kr and "386" in kr and "1,351" in kr and "-3%" in kr and "-13%" in kr, row_txt["KR"])
        check("JP 행 84종·425kcal·2,219mg·+7%·+43%", "84종" in jp and "425" in jp and "2,219" in jp and "+7%" in jp and "+43%" in jp, row_txt["JP"])
        check("US 행 19종·438kcal·1,591mg·+10%·+2%", "19종" in us and "438" in us and "1,591" in us and "+10%" in us and "+2%" in us, row_txt["US"])
        check("ID 행 12종·447kcal·1,183mg·+12%·-24%", "12종" in idn and "447" in idn and "1,183" in idn and "+12%" in idn and "-24%" in idn, row_txt["ID"])
        check("TH 행 8종·431kcal·2,195mg·+8%·+41%", "8종" in th_ and "431" in th_ and "2,195" in th_ and "+8%" in th_ and "+41%" in th_, row_txt["TH"])
        page.locator("#distP100").screenshot(path=os.path.join(SHOTS, "v53_dist_p100_panel_ko.png"))
        page.locator('#distP100 [data-dp100row="JP"]').click()
        page.wait_for_timeout(350)
        check("JP 행 클릭 → 일본 필터 93종", grid_count(page) == 93, grid_count(page))
        reset_filters(page)
        page.wait_for_timeout(200)
        check("필터 초기화 후 702종", grid_count(page) == 702 and page.locator("#distP100").count() == 1, grid_count(page))
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(250)
        check("토글 다시 클릭 → 패널 닫힘", page.locator("#distP100").count() == 0)
        ptxt = page.inner_text("#picker .pk-pool")
        check("뽑기 기준 풀(702)", "702" in ptxt, ptxt)

        # ---- 7개국어: 700 배지·국가 평균 대비 줄 라벨 번역, 한글 누출 0 ----
        for code, (title, allavg, cntword, badge, ctry_lbl) in D100.items():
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
            # 신규 상세: 국가 평균 줄 라벨 번역 + (#per100 전체) 한글 누출 0
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(200)
            for rid in ("ottogi-light-cupnoodle-rose", "maruchan-ganbare-jukensei-iriko-udon", "indomie-hype-abis-nyemek-banglahdese-kari-id"):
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
                ok2 = len(dleak) == 0 and len(t) > 40 and (ctry_lbl in ctry_txt or rid == "indomie-hype-abis-nyemek-banglahdese-kari-id")
                if rid == "indomie-hype-abis-nyemek-banglahdese-kari-id":
                    ok2 = ok2 and ctry_lbl in ctry_txt
                check("%s 신규 상세 국가 평균 줄·한글 누출 0 — %s" % (code, rid), ok2, (dleak, ctry_txt[:80]))
                if code in ("en", "ja", "es") and rid == "ottogi-light-cupnoodle-rose":
                    page.screenshot(path=os.path.join(SHOTS, "v53_detail_country_%s.png" % code))
                close_detail(page)
            set_lang(page, "ko")
            page.wait_for_timeout(150)
            if page.locator("#distP100").count():
                page.locator('[data-distp100="1"]').click()
                page.wait_for_timeout(200)

        # ---- 모바일(360px) 가로 넘침 0 (상세 시트 국가 평균 줄 포함) ----
        mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
        mp = mctx.new_page()
        mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("document.querySelector('#grid [data-open=\"ottogi-light-cupnoodle-rose\"]').click()")
        mp.wait_for_timeout(350)
        mob = mp.evaluate("""() => {
            const de = document.documentElement;
            const p = document.querySelector('#sheetInner #per100');
            const c = document.querySelector('#sheetInner #p100Ctry');
            return {sw: de.scrollWidth, iw: window.innerWidth,
                    pw: p ? p.scrollWidth : -1, pc: p ? p.clientWidth : -1,
                    cw: c ? c.scrollWidth : -1, cc: c ? c.clientWidth : -1};
        }""")
        check("모바일 360px 문서 가로 넘침 0(상세 시트)", mob["sw"] <= mob["iw"] + 1, mob)
        check("모바일 360px #per100·국가 평균 줄 가로 넘침 0", mob["pw"] <= mob["pc"] + 1 and mob["cw"] <= mob["cc"] + 1 and mob["cw"] > 0, mob)
        mp.screenshot(path=os.path.join(SHOTS, "v53_detail_country_mobile_ko.png"))
        mp.evaluate("document.querySelector('#sheetInner .d-close').click()")
        mp.wait_for_timeout(200)
        mp.evaluate("document.querySelector('#distTitle').scrollIntoView({block:'center'})")
        mp.wait_for_timeout(200)
        mp.locator('[data-distp100="1"]').click()
        mp.wait_for_timeout(300)
        mob2 = mp.evaluate("""() => {
            const de = document.documentElement;
            const p = document.querySelector('#distP100');
            return {sw: de.scrollWidth, iw: window.innerWidth, pw: p ? p.scrollWidth : -1, pc: p ? p.clientWidth : -1};
        }""")
        check("모바일 360px 분포 패널 가로 넘침 0", mob2["sw"] <= mob2["iw"] + 1 and mob2["pw"] <= mob2["pc"] + 1, mob2)
        mp.screenshot(path=os.path.join(SHOTS, "v53_dist_p100_mobile_ko.png"))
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
