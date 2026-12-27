#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v52 로컬 실렌더 스모크 — 689종(신규 13종: 국내 3 + 일본 5 + 해외 5) ·
도감 분포 카드 ‘국가별 100g당 평균 지표’ 토글 패널(국가별 집계·도감 평균 대비 ±%·국가 필터 연동·7개국어·모바일 가로 넘침 0) ·
신규 13종 800×800 로컬 포스터 · 100g당 지표 478종(평균 398kcal·1,547mg) ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v52_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["hanil-gangneung-soondubu-udon", "hanil-paju-chicken-kalguksu", "ottogi-jin-ramen-slightly-spicy-small-cup"]
NEW_JP = ["yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "yamadai-sugomen-chiba-takeoka-shoyu",
          "maruchan-zubaan-ninniku-uma-buta-shoyu", "maruka-peyoung-paella-yakisoba",
          "sugakiya-shioramen-shinka-ao-togarashi-shio"]
NEW_OV = ["maruchan-saucy-noods-sweet-cheese-us", "maruchan-saucy-noods-spicy-chicken-us",
          "indomie-hype-abis-nyemek-jogja-rendang-id", "mama-spicy-chicken-korean-sauce-th",
          "unipresident-ramendo-tokunou-tonkotsu-tw"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

# 언어별: 국가별 100g당 평균 제목, 도감 전체 평균, 종 표기, 650종 돌파 배지
D100 = {
    "ko": ("국가별 100g당 평균", "도감 전체 평균", "종", "650종 돌파"),
    "en": ("Per-100 g country averages", "Dex overall average", "items", "Past 650"),
    "zh": ("各国每100克平均", "图鉴整体平均", "种", "突破650种"),
    "ja": ("国別100gあたり平均", "図鑑全体の平均", "種", "650種突破"),
    "th": ("ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "ค่าเฉลี่ยรวมของสมุด", "รายการ", "เกิน 650 ชนิด"),
    "vi": ("Trung bình mỗi 100 g theo quốc gia", "Trung bình toàn bộ sổ tay", "món", "Vượt 650 loại"),
    "es": ("Media por 100 g por país", "Media general del catálogo", "productos", "Más de 650"),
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
        check("도감 689장", n == 689, n)
        check("푸터 v52", "v52" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=52 (4곳)", page.content().count("?v=52") >= 4, page.content().count("?v=52"))
        check("분포 배지 650종 돌파", page.inner_text("#distBadge").strip() == "650종 돌파", page.inner_text("#distBadge"))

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
        for code, cnt in [("KR", 522), ("JP", 88), ("US", 17), ("TH", 11), ("SG", 4), ("ID", 15), ("IN", 4), ("TW", 6), ("PH", 4), ("VN", 6), ("CN", 6), ("HK", 3), ("MY", 3)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 167종", imp == 167, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 3종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("hanil-gangneung-soondubu-udon", None, None, "4,800원", None, "2026.12.23", None, None),
            ("hanil-paju-chicken-kalguksu", None, None, "4,800원", None, "2026.12.23", None, None),
            ("ottogi-jin-ramen-slightly-spicy-small-cup", "280", "1,220", "1,300원", "65g", "2026.06.03", "431", "1,877"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and won in t and "편의점 기준가" in t)
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and wt in f and pk in f and pn in f and "398" in f and "478종" in t and "1,547" in f
            else:
                ok = ok and ("%/100g" not in f) and ("100g당 비교" not in t)
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·100g %s/%s)" % (rid, kcal or "-", na or "-", won, pk, pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "372", None, "278엔", "118g", "2027.01.18", "315", None),
            ("yamadai-sugomen-chiba-takeoka-shoyu", "308", None, "278엔", "111g", "2027.01.25", "277", None),
            ("maruchan-zubaan-ninniku-uma-buta-shoyu", "466", "2,672", "432엔", "129g", "2027.01.11", "361", "2,071"),
            ("maruka-peyoung-paella-yakisoba", "505", "1,297", "250엔", "108g", "2026.11.02", "468", "1,201"),
            ("sugakiya-shioramen-shinka-ao-togarashi-shio", "382", "2,515", "336엔", "109g", "2026.12.07", "350", "2,307"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            if kcal:
                ok = ok and kcal + "kcal" in f and wt in f and pk in f
            if na:
                ok = ok and na in f and pn in f
            else:
                ok = ok and "나트륨" in f  # 설명에 미확인 문구
            check("%s 상세(%s·%s·%skcal·%s·100g %s/%s)" % (rid, yen, rel, kcal, na or "-", pk, pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("maruchan-saucy-noods-sweet-cheese-us", "🇺🇸 미국", "$1.99", "91.6g", None, "410", "1,000", "448", "1,092"),
            ("maruchan-saucy-noods-spicy-chicken-us", "🇺🇸 미국", "$1.99", "93.6g", "2026.01.15", "410", "1,100", "438", "1,175"),
            ("indomie-hype-abis-nyemek-jogja-rendang-id", "🇮🇩 인도네시아", "Rp 3,500", "84g", "2025.12.15", "390", "1,030", "464", "1,226"),
            ("mama-spicy-chicken-korean-sauce-th", "🇹🇭 태국", "฿7", "60g", "2026.06", None, None, None, None),
            ("unipresident-ramendo-tokunou-tonkotsu-tw", "🇹🇼 대만", "NT$49", "81g", "2026.02.04", "355", "1,737", "438", "2,144"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and price.replace(" ", "") in f and "현지 통화 기준" in t
            if wt:
                ok = ok and wt in f
            if rel:
                ok = ok and rel in f
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and pk in f and pn in f
            check("%s 상세(%s·%s%s)" % (rid, badge, price, ("·%skcal·%s·100g %s/%s" % (kcal, na, pk, pn)) if kcal else ""), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,547mg·478종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,547" in f and "478종" in t and "평균보다 33% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,547·478종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)

        # ---- v52 신규 기능: 도감 분포 카드 ‘국가별 100g당 평균 지표’ 토글 패널 ----
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(250)
        reset_filters(page)
        page.evaluate("document.querySelector('#distCard, #distTitle').scrollIntoView({block:'center'})")
        page.wait_for_timeout(200)
        tgl = page.locator('[data-distp100="1"]')
        check("국가별 100g당 평균 토글 표시", tgl.count() == 1 and page.locator("#distP100").count() == 0, tgl.count())
        check("토글 제목 '국가별 100g당 평균'", tgl.count() == 1 and "국가별 100g당 평균" in tgl.inner_text() and tgl.get_attribute("aria-expanded") == "false", tgl.inner_text() if tgl.count() else "")
        tgl.click()
        page.wait_for_timeout(300)
        check("토글 클릭 → 패널 열림·aria-expanded=true", page.locator("#distP100").count() == 1 and page.locator('[data-distp100="1"]').get_attribute("aria-expanded") == "true")
        rows = page.locator("#distP100 [data-dp100row]")
        check("국가 행 13개", rows.count() == 13, rows.count())
        panel_txt = page.inner_text("#distP100")
        pf = panel_txt.replace(" ", "")
        check("도감 전체 평균 행(398kcal·1,547mg·478종)", "도감 전체 평균" in panel_txt and "398" in pf and "1,547" in pf and "478종" in panel_txt, panel_txt[:120].replace("\n", " "))
        row_txt = {page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row"): page.locator("#distP100 [data-dp100row]").nth(i).inner_text().replace("\n", " ") for i in range(rows.count())}
        order = [page.locator("#distP100 [data-dp100row]").nth(i).get_attribute("data-dp100row") for i in range(rows.count())]
        check("국가 정렬(종수 많은 순: KR·JP·US·ID·TH…)", order[:5] == ["KR", "JP", "US", "ID", "TH"] and order[-1] == "PH", order)
        kr, jp, us, idn, th_ = row_txt["KR"].replace(" ", ""), row_txt["JP"].replace(" ", ""), row_txt["US"].replace(" ", ""), row_txt["ID"].replace(" ", ""), row_txt["TH"].replace(" ", "")
        check("KR 행 331종·386kcal·1,351mg·-3%·-13%", "331종" in kr and "386" in kr and "1,351" in kr and "-3%" in kr and "-13%" in kr, row_txt["KR"])
        check("JP 행 79종·426kcal·2,207mg·+7%·+43%", "79종" in jp and "426" in jp and "2,207" in jp and "+7%" in jp and "+43%" in jp, row_txt["JP"])
        check("US 행 16종·441kcal·1,588mg·+11%·+3%", "16종" in us and "441" in us and "1,588" in us and "+11%" in us and "+3%" in us, row_txt["US"])
        check("ID 행 11종·444kcal·1,175mg·+12%·-24%", "11종" in idn and "444" in idn and "1,175" in idn and "+12%" in idn and "-24%" in idn, row_txt["ID"])
        check("TH 행 8종·431kcal·2,195mg·+8%·+42%", "8종" in th_ and "431" in th_ and "2,195" in th_ and "+8%" in th_ and "+42%" in th_, row_txt["TH"])
        check("±% 색 구분 클래스(up/down)", page.locator("#distP100 .dp100-d.up").count() >= 5 and page.locator("#distP100 .dp100-d.down").count() >= 3,
              (page.locator("#distP100 .dp100-d.up").count(), page.locator("#distP100 .dp100-d.down").count()))
        page.screenshot(path=os.path.join(SHOTS, "v52_dist_p100_ko.png"), full_page=False)
        page.locator("#distP100").screenshot(path=os.path.join(SHOTS, "v52_dist_p100_panel_ko.png"))

        # 국가 행 클릭 → 국가 필터 적용·패널 유지·행 켜짐
        page.locator('#distP100 [data-dp100row="JP"]').click()
        page.wait_for_timeout(350)
        got = grid_count(page)
        check("JP 행 클릭 → 일본 필터 88종", got == 88, got)
        check("국가 칩 동기화(JP on)", "on" in (page.locator('#countryChips [data-country="JP"]').get_attribute("class") or ""))
        check("패널 열린 채 유지·JP 행 켜짐", page.locator("#distP100").count() == 1 and page.locator('#distP100 [data-dp100row="JP"]').get_attribute("aria-pressed") == "true"
              and "on" in (page.locator('#distP100 [data-dp100row="JP"]').get_attribute("class") or ""))
        page.evaluate("document.querySelector('#distP100').scrollIntoView({block:'nearest'})")
        page.wait_for_timeout(150)
        page.screenshot(path=os.path.join(SHOTS, "v52_dist_p100_filtered_ko.png"))
        reset_filters(page)
        page.wait_for_timeout(200)
        check("필터 초기화 후 689종", grid_count(page) == 689 and page.locator("#distP100").count() == 1, grid_count(page))

        # 토글 다시 누르면 닫힘
        page.locator('[data-distp100="1"]').click()
        page.wait_for_timeout(250)
        check("토글 다시 클릭 → 패널 닫힘", page.locator("#distP100").count() == 0 and page.locator('[data-distp100="1"]').get_attribute("aria-expanded") == "false")

        # 오늘 뭐 먹지? 풀 689 확인(v50 토글 유지)
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(250)
        ptxt = page.inner_text("#picker .pk-pool")
        check("뽑기 기준 풀(689)", "689" in ptxt, ptxt)

        # ---- 7개국어: 패널 제목·전체 평균·행 이름 번역, 한글 누출 0 ----
        for code, (title, allavg, cntword, badge) in D100.items():
            if code == "ko":
                continue
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(350)
            reset_filters(page)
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
            ok = (title in body and allavg in body and cntword in body and page.locator("#distP100").count() == 1 and rows_n == 13
                  and page.inner_text("#distBadge").strip() == badge and len(leak) == 0)
            check("%s 패널 제목·전체 평균·13행·650 배지·한글 누출 0" % code, ok, (leak, page.inner_text("#distBadge"), rows_n))
            if code in ("en", "ja", "es"):
                page.locator("#distP100").screenshot(path=os.path.join(SHOTS, "v52_dist_p100_panel_%s.png" % code))
            # 신규 상세(일본·해외) 한글 누출 0
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(200)
            for rid in ("yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "indomie-hype-abis-nyemek-jogja-rendang-id", "ottogi-jin-ramen-slightly-spicy-small-cup"):
                t = open_detail(page, rid)
                dleak = page.evaluate("""() => {
                    const out = [];
                    const pick = (el) => { if (el) { const m = String(el.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); } };
                    pick(document.querySelector('#sheetInner .d-desc'));
                    pick(document.querySelector('#sheetInner #dTitle'));
                    pick(document.querySelector('#sheetInner #per100'));
                    return Array.from(new Set(out)).slice(0, 6);
                }""")
                check("%s 신규 상세 한글 누출 0 — %s" % (code, rid), len(dleak) == 0 and len(t) > 40, dleak)
                close_detail(page)
            set_lang(page, "ko")
            page.wait_for_timeout(150)
            if page.locator("#distP100").count():
                page.locator('[data-distp100="1"]').click()
                page.wait_for_timeout(200)

        # ---- 모바일(360px) 가로 넘침 0 ----
        mctx = browser.new_context(viewport={"width": 360, "height": 780}, device_scale_factor=2)
        mp = mctx.new_page()
        mp.on("console", lambda m: errors.append("mobile: " + m.text) if m.type == "error" else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("document.querySelector('#distTitle').scrollIntoView({block:'center'})")
        mp.wait_for_timeout(200)
        mp.locator('[data-distp100="1"]').click()
        mp.wait_for_timeout(300)
        mob = mp.evaluate("""() => {
            const de = document.documentElement;
            const rows = Array.from(document.querySelectorAll('#distP100 .dp100-row')).map(r => [r.getAttribute('data-dp100row') || 'base', r.scrollWidth, r.clientWidth]);
            const p = document.querySelector('#distP100');
            return {sw: de.scrollWidth, iw: window.innerWidth, pw: p ? p.scrollWidth : -1, pc: p ? p.clientWidth : -1,
                    bad: rows.filter(r => r[1] > r[2] + 1).map(r => r[0]), n: rows.length};
        }""")
        check("모바일 360px 문서 가로 넘침 0", mob["sw"] <= mob["iw"] + 1, mob)
        check("모바일 360px 패널·행 가로 넘침 0", mob["pw"] <= mob["pc"] + 1 and len(mob["bad"]) == 0 and mob["n"] == 14, mob)
        mp.screenshot(path=os.path.join(SHOTS, "v52_dist_p100_mobile_ko.png"))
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
