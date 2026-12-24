#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v46 로컬 실렌더 스모크 — 615종(신규 12종: 국내 2 + 일본 4 + 해외 6) ·
상세 시트 100g당 비교 지표(도감 평균 395kcal·1,514mg, 423종 기준, 7개국어) ·
신규 12종 800×800 로컬 포스터 · 미보강 7종 재확인 · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v46_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["cu-miseong-haejang-pollock", "cu-miseong-haejang-eomuk"]
NEW_JP = ["seven-premium-hakata-motsunabe-ramen", "nissin-mao-daimaou-miso",
          "myojo-megami-sapporo-black-shoyu", "sanyo-goma-mania-tantanmen"]
NEW_OV = ["nissin-cupnoodles-spicy-birria-beef-us", "nissin-cupnoodles-spicy-jalapeno-chicken-us",
          "nissin-geki-kimcheese-in", "nissin-geki-truffcarbo-in",
          "luckyme-pancit-canton-original-barbecue", "luckyme-pancit-canton-extra-hot-chili-cheese"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
CAT_SIZES = {"all": 615, "soup": 405, "stir": 210, "bag": 266, "cup": 390, "named": 32}
P100_LANG = {
    "en": ("Per 100 g", "Calories / 100 g", "Sodium / 100 g", "Dex average"),
    "zh": ("每100克对比", "热量 / 100g", "钠 / 100g", "图鉴平均"),
    "ja": ("100gあたり比較", "カロリー / 100g", "ナトリウム / 100g", "図鑑平均"),
    "th": ("เปรียบเทียบต่อ 100 กรัม", "แคลอรี / 100 กรัม", "โซเดียม / 100 กรัม", "ค่าเฉลี่ยในสารบัญ"),
    "vi": ("So sánh mỗi 100 g", "Calo / 100 g", "Natri / 100 g", "Trung bình trong danh mục"),
    "es": ("Por 100 g", "Calorías / 100 g", "Sodio / 100 g", "Media del catálogo"),
}
UI_KEYS = ["p100Title", "p100Kcal", "p100Na", "p100Avg", "p100Low", "p100High", "p100Same", "p100Note"]
BRAND_KEYS = ["미성"]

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
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]') || document.querySelector('[data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(200)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(120)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(100)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(400)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def main():
    httpd, url = serve()
    errors, failed, bad_status = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1360, "height": 1000},
                                  permissions=["clipboard-read", "clipboard-write"])
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = grid_count(page)
        check("도감 615장", n == 615, n)
        check("푸터 v46", "v46" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=46 (4곳 이상)", page.content().count("?v=46") >= 4, page.content().count("?v=46"))
        check("분포 배지 600종 돌파 유지", "600종 돌파" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

        # 신규 12종 카드·로컬 포스터·800×800 실측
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

        # 국가·원산 필터 (JP 59 · US 3 · IN 3 · PH 4 · 수입·해외 107 · 국가 칩 13개국+전체)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = grid_count(page)
        check("일본 필터 59종", jp == 59, jp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#countryChips [data-country="US"]')
        page.wait_for_timeout(300)
        check("미국 필터 3종", grid_count(page) == 3, grid_count(page))
        check("미국 국가 칩 라벨 🇺🇸 미국", "🇺🇸 미국" in page.inner_text('#countryChips [data-country="US"]'))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#countryChips [data-country="IN"]')
        page.wait_for_timeout(300)
        check("인도 필터 3종", grid_count(page) == 3, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#countryChips [data-country="PH"]')
        page.wait_for_timeout(300)
        check("필리핀 필터 4종", grid_count(page) == 4, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 107종", imp == 107, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        ctry_chips = page.eval_on_selector_all("#countryChips [data-country]", "e => e.map(x => x.dataset.country)")
        check("국가 필터 칩 13개국+전체", len(ctry_chips) == 14 and "US" in ctry_chips, ctry_chips)

        # 신규 국내 2종: 가격·설명·출시일 (영양 미공개 → 1일 기준치·100g당 지표 없음)
        for rid in NEW_KR:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇰🇷 한국" in t and "1,800" in f and "해장" in t and "2026.12.21" in f
            ok_no = page.locator("#sheetInner #per100").count() == 0
            check("%s 상세(1,800·해장·2026.12.21·100g 지표 없음)" % rid, ok and ok_no,
                  t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 일본 4종: 국가 배지·영양·엔화 가격·타이머
        jp_checks = [
            ("seven-premium-hakata-motsunabe-ramen", "462kcal", "2,751", "248엔", "05:00"),
            ("nissin-mao-daimaou-miso", "426kcal", "2,476", "368엔", "05:00"),
            ("myojo-megami-sapporo-black-shoyu", "376kcal", "2,672", "300엔", "05:00"),
            ("sanyo-goma-mania-tantanmen", "523kcal", "2,044", "278엔", "03:00"),
        ]
        for rid, kcal, na, yen, tm in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal in f and na in f and yen in t and page.inner_text("#timerTime") == tm
            check("%s %s·%s·%s·타이머 %s" % (rid, kcal, na, yen, tm), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 해외 6종: 국가 배지·영양·현지 가격
        ov_checks = [
            ("nissin-cupnoodles-spicy-birria-beef-us", "🇺🇸 미국", "290kcal", "1,210", "$1.19"),
            ("nissin-cupnoodles-spicy-jalapeno-chicken-us", "🇺🇸 미국", "290kcal", "1,200", "2분 15초"),
            ("nissin-geki-kimcheese-in", "🇮🇳 인도", "574kcal", "3,028", "₹102"),
            ("nissin-geki-truffcarbo-in", "🇮🇳 인도", "585kcal", "2,404", "₹102"),
            ("luckyme-pancit-canton-original-barbecue", "🇵🇭 필리핀", "324kcal", "80g", "₱16.81"),
            ("luckyme-pancit-canton-extra-hot-chili-cheese", "🇵🇭 필리핀", "80g", "한정판", "₱16.81"),
        ]
        for rid, badge, kcal, na, price in ov_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and kcal in f and na in f and price in t
            check("%s %s·%s·%s·%s" % (rid, badge, kcal, na, price), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # ---- v46 핵심 기능: 상세 시트 100g당 비교 지표 ----
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("100g당 비교" in t and "355" in f and "395" in f and "2,063" in f and "1,514" in f
              and "평균보다 10% 낮음" in t and "평균보다 36% 높음" in t and "423종" in t)
        check("상세 100g당 지표 — 마왕 대마왕 미소(355kcal·2,063mg, 평균 395·1,514)", ok, t[-260:].replace("\n", " "))
        page.screenshot(path=os.path.join(SHOTS, "v46_ko_per100.png"))
        close_detail(page)
        t = open_detail(page, "nissin-cupnoodles-spicy-birria-beef-us")
        f = t.replace(" ", "")
        check("상세 100g당 지표 — 미국 비리아 비프(453kcal·1,891mg)", "453" in f and "1,891" in f, "")
        close_detail(page)
        t = open_detail(page, "nissin-geki-kimcheese-in")
        f = t.replace(" ", "")
        check("상세 100g당 지표 — 인도 김치즈(442kcal·2,329mg)", "442" in f and "2,329" in f, "")
        close_detail(page)
        t = open_detail(page, "luckyme-pancit-canton-original-barbecue")
        f = t.replace(" ", "")
        check("상세 100g당 지표 — 필리핀 오리지널+바베큐(405kcal, 나트륨 줄 없음)",
              "405" in f and "100g당 비교" in t and page.locator('#sheetInner [data-p100="na"]').count() == 0, "")
        close_detail(page)
        t = open_detail(page, "luckyme-pancit-canton-extra-hot-chili-cheese")
        check("상세 100g당 지표 — 필리핀 칠리+치즈(열량 미확인 → 지표 없음)",
              page.locator("#sheetInner #per100").count() == 0, "")
        close_detail(page)

        # 기존 미보강 7종 재확인(2026-12-24 저녁): 여전히 미공개 + 삼양라면 소컵 박스 컷 유지
        t = open_detail(page, "cu-deulkkae-nurungji-sujebi")
        check("CU 들깨누룽지수제비 나트륨 미공개 유지(523kcal)", "523" in t, t[:100].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "shin-heritage")
        check("신라면 문화유산 한정판 가격 미공개 유지", "40주년" in t and "공개되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "iga-hankki-nurungji-sujebi")
        check("이가 한끼 누룽지수제비 나트륨 미공개 유지(447kcal)", "447" in t, t[:100].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "gs25-hyeja-jeontong-udon")
        check("GS25 혜자로운 정통우동 나트륨 미공개 유지(541kcal)", "541" in t, t[:100].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "cu-cheatkey-fried-udon")
        check("CU 치트키 튀김폭탄 튀김우동 중량·열량·나트륨 미공개 유지", "2,200" in t and "공개되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "hanil-jinhan-gogi-jjamppong")
        check("한일 진한 고기짬뽕 중량·열량·나트륨 미공개 유지", "5,900" in t and "공개되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "nissin-demae-iccho-big-cup-sesame-oil")
        check("닛신 출전일정 빅컵 참기름 가격 미공개 유지", "445" in t and "가격" in t, t[:100].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "samyang-ramyun-small-cup")
        check("삼양라면 소컵 기존 박스 컷 유지(단품 컷 미확보)", "6입" in t or "1,590" in t, t[:140].replace("\n", " "))
        close_detail(page)

        # ---- v45 기능 유지: 도감 분포 확장(맵기 5단계 · 국가별 13개국 막대) ----
        page.locator("#distCard").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        heats = page.locator('#distBody [data-dbar^="heat-"]').count()
        ctries = page.locator('#distBody [data-dbar^="country-"]').count()
        check("분포 막대 5(맵기)+13(국가)", heats == 5 and ctries == 13, (heats, ctries))
        hcounts = page.eval_on_selector_all('#distBody [data-dbar^="heat-"] .dist-bar-n', "e => e.map(x => Number(x.textContent))")
        check("맵기 5단계 막대 합 615", sum(hcounts) == 615 and hcounts == [178, 120, 180, 107, 30], hcounts)
        cc = page.evaluate("""() => {
            const out = {};
            document.querySelectorAll('#distBody [data-dbar^="country-"]').forEach(b => {
                out[b.dataset.dbar.replace('country-', '')] = [b.querySelector('.dist-bar-lbl').textContent.trim(), Number(b.querySelector('.dist-bar-n').textContent)];
            });
            return out;
        }""")
        check("국가별 막대 KR 508 · JP 59 · US 3 · IN 3 · PH 4",
              cc.get("KR", ["", 0])[1] == 508 and cc.get("JP", ["", 0])[1] == 59
              and cc.get("US", ["", 0])[1] == 3 and cc.get("IN", ["", 0])[1] == 3 and cc.get("PH", ["", 0])[1] == 4, cc)
        page.screenshot(path=os.path.join(SHOTS, "v46_ko_dist.png"))

        page.click('#distBody [data-dbar="heat-5"]')
        page.wait_for_timeout(300)
        check("맵기 막대 클릭 → 아주 매움 30종", grid_count(page) == 30, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        page.click('#distBody [data-dbar="country-US"]')
        page.wait_for_timeout(300)
        check("국가 막대 클릭 → 미국 3종", grid_count(page) == 3, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("필터 초기화 후 615종", grid_count(page) == 615, grid_count(page))

        # 7개국어 사전 검사(UI 8키·이름 12종·브랜드 1곳) — 한글 누출 0
        dict_chk = page.evaluate("""(arg) => {
            const ids = arg.ids, keys = arg.keys, brands = arg.brands;
            const ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands;
            const langs = ['zh','ja','th','vi','es'], H = /[\\uac00-\\ud7a3]/;
            const missing = [], leak = [];
            keys.forEach(k => { if (!ui[k]) missing.push('ui:' + k); else langs.forEach(l => { if (!ui[k][l]) missing.push(k + '.' + l); else if (H.test(ui[k][l])) leak.push(k + '.' + l); }); });
            ids.forEach(id => { if (!nm[id]) missing.push('name:' + id); else langs.forEach(l => { if (!nm[id][l]) missing.push(id + '.' + l); else if (H.test(nm[id][l])) leak.push(id + '.' + l); }); });
            brands.forEach(b => { if (!br[b]) missing.push('brand:' + b); else langs.forEach(l => { if (!br[b][l]) missing.push(b + '.' + l); else if (H.test(br[b][l])) leak.push(b + '.' + l); }); });
            return { missing: missing.slice(0, 8), leak: leak.slice(0, 8) };
        }""", {"ids": NEW_IDS, "keys": UI_KEYS, "brands": BRAND_KEYS})
        check("7개국어 사전: 신규 UI 8키·이름 12종·브랜드 1곳 누락 0", len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면: 100g당 지표 라벨·한글 누출 0 + 신규 상세 한글 누출 0
        for code, (t1, t2, t3, t4) in P100_LANG.items():
            set_lang(page, code)
            t = open_detail(page, "nissin-mao-daimaou-miso")
            seg = page.inner_text("#sheetInner #per100") if page.locator("#sheetInner #per100").count() else ""
            leak = page.evaluate("""() => {
                const s = (document.querySelector('#sheetInner #per100') || {}).innerText || '';
                const m = s.match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            ok = t1 in seg and t2 in seg and t3 in seg and t4 in seg and len(leak) == 0
            check("%s 100g당 지표 라벨·한글 누출 0" % code, ok, "%s | %s" % (seg.replace("\n", " ")[:120], leak))
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v46_en_per100.png"))
            close_detail(page)
            for rid in ["cu-miseong-haejang-pollock", "nissin-mao-daimaou-miso", "nissin-geki-kimcheese-in",
                        "nissin-cupnoodles-spicy-birria-beef-us", "luckyme-pancit-canton-original-barbecue"]:
                open_detail(page, rid)
                leak3 = page.evaluate("""() => {
                    const out = [];
                    const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                    add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#sheetInner .seller-line'); add('#sheetInner .d-flag'); add('#sheetInner #per100');
                    return Array.from(new Set(out)).slice(0, 6);
                }""")
                check("%s %s 상세 한글 누출 0" % (code, rid), len(leak3) == 0, leak3)
                close_detail(page)
        set_lang(page, "ko")

        # 라면 올림픽 6종목 구조·수치 유지
        page.click('[data-tab="olympics"]')
        page.wait_for_selector('#olyCats [data-olycat="named"]')
        cats = page.eval_on_selector_all("#olyCats [data-olycat]", "e => e.map(x => x.dataset.olycat)")
        check("올림픽 6종목 유지", cats == ["all", "soup", "stir", "bag", "cup", "named"], cats)
        for cid, cnt in CAT_SIZES.items():
            t = page.inner_text('#olyCats [data-olycat="%s"]' % cid)
            check("올림픽 %s = %d종" % (cid, cnt), str(cnt) in t, t.replace("\n", " "))
        page.click('#olyCats [data-olycat="named"]')
        page.wait_for_selector("#olyModes .oly-mode")
        check("네임드 베스트 32 유지", "베스트 32" in page.inner_text("#olyModes") and "인기 32" in page.inner_text("#olyModes"))
        page.click('[data-tab="dex"]')
        page.wait_for_selector("#grid [data-open]")

        broken = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) out.push(im.getAttribute('src')); });
            return out;
        }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        print("  shots:", os.path.join(SHOTS, "v46_ko_per100.png"), os.path.join(SHOTS, "v46_en_per100.png"), os.path.join(SHOTS, "v46_ko_dist.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
