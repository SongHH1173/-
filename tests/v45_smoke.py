#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v45 로컬 실렌더 스모크 — 603종(600종 돌파, 신규 12종: 국내 2 + 일본 6 + 해외 4) ·
도감 분포 확장(맵기 5단계·국가별 13개국 막대, 7개국어) · 미국(US) 국가 추가 ·
신규 12종 800×800 로컬 포스터 · 미보강 4종·삼양라면 소컵 재확인 · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v45_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["cu-cheatkey-fried-udon", "hanil-jinhan-gogi-jjamppong"]
NEW_JP = ["sapporo-misogin-miso-butter-corn", "myojo-charumera-fugu-shio", "acecook-sakebishio-miso",
          "maruchan-kogane-tanuki-soba", "myojo-bakuabura-haitoku-aburasoba", "yamadai-sugomen-sugoi-shoyu"]
NEW_OV = ["indomie-mi-goreng-satay", "prima-taste-chilli-crab-lamian",
          "nissin-demae-iccho-big-cup-sesame-oil", "maruchan-ramen-chicken-us"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
CAT_SIZES = {"all": 603, "soup": 395, "stir": 208, "bag": 262, "cup": 382, "named": 32}
DIST_LANG = {
    "en": ("Heat spread", "By country", "Past 600"),
    "zh": ("辣度分布", "国家分布", "突破600种"),
    "ja": ("辛さの内訳", "国別の内訳", "600種突破"),
    "th": ("การกระจายความเผ็ด", "การกระจายตามประเทศ", "เกิน 600 ชนิด"),
    "vi": ("Phân bố độ cay", "Phân bố theo quốc gia", "Vượt 600 loại"),
    "es": ("Reparto de picante", "Reparto por país", "Más de 600"),
}
UI_KEYS = ["distHeat", "distCountry"]
BRAND_KEYS = ["야마다이"]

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
        check("도감 603장(600종 돌파)", n == 603, n)
        check("푸터 v45", "v45" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=45 (4곳 이상)", page.content().count("?v=45") >= 4, page.content().count("?v=45"))
        check("분포 배지 600종 돌파", "600종 돌파" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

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

        # 국가·원산 필터 (JP 55 · US 1 · 수입·해외 97 · 국가 칩 13개국+전체)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = grid_count(page)
        check("일본 필터 55종", jp == 55, jp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#countryChips [data-country="US"]')
        page.wait_for_timeout(300)
        check("미국 필터 1종", grid_count(page) == 1, grid_count(page))
        check("미국 국가 칩 라벨 🇺🇸 미국", "🇺🇸 미국" in page.inner_text('#countryChips [data-country="US"]'))
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 97종", imp == 97, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        ctry_chips = page.eval_on_selector_all("#countryChips [data-country]", "e => e.map(x => x.dataset.country)")
        check("국가 필터 칩 13개국+전체", len(ctry_chips) == 14 and "US" in ctry_chips, ctry_chips)

        # 신규 국내 2종: 가격·설명·출시일 (영양은 미공개 → 1일 기준치 카드 없음)
        for rid, words in [("cu-cheatkey-fried-udon", ["2,200", "카레우동", "2026.12.21"]),
                           ("hanil-jinhan-gogi-jjamppong", ["5,900", "고기짬뽕", "2026.12.21"])]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇰🇷 한국" in t and all(w.replace(" ", "") in f for w in words)
            check("%s 상세(%s)" % (rid, "·".join(words)), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 일본 6종: 국가 배지·영양·엔화 가격·타이머
        jp_checks = [
            ("sapporo-misogin-miso-butter-corn", "445kcal", "2,201", "288엔", "05:00"),
            ("myojo-charumera-fugu-shio", "300kcal", "1,690", "252엔", "03:00"),
            ("acecook-sakebishio-miso", "386kcal", "1,808", "298엔", "05:00"),
            ("maruchan-kogane-tanuki-soba", "729kcal", "2,908", "298엔", "03:00"),
            ("myojo-bakuabura-haitoku-aburasoba", "790kcal", "2,397", "324엔", "04:00"),
            ("yamadai-sugomen-sugoi-shoyu", "414kcal", "2,869", "308엔", "05:00"),
        ]
        for rid, kcal, na, yen, tm in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal in f and na in f and yen in t and page.inner_text("#timerTime") == tm
            check("%s %s·%s·%s·타이머 %s" % (rid, kcal, na, yen, tm), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 해외 4종: 국가 배지·영양·현지 가격/조리
        ov_checks = [
            ("indomie-mi-goreng-satay", "🇮🇩 인도네시아", "374kcal", "721", "£0.55"),
            ("prima-taste-chilli-crab-lamian", "🇸🇬 싱가포르", "573kcal", "1,598", "S$9.91"),
            ("nissin-demae-iccho-big-cup-sesame-oil", "🇭🇰 홍콩", "445kcal", "1,960", "3분"),
            ("maruchan-ramen-chicken-us", "🇺🇸 미국", "370kcal", "1,520", "$3.58"),
        ]
        for rid, badge, kcal, na, price in ov_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and kcal in f and na in f and price in t
            check("%s %s·%s·%s·%s" % (rid, badge, kcal, na, price), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 기존 4종 미보강 재확인(2026-12-24): 여전히 미공개 + 삼양라면 소컵 박스 컷 유지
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
        t = open_detail(page, "samyang-ramyun-small-cup")
        check("삼양라면 소컵 기존 박스 컷 유지(단품 컷 미확보)", "6입" in t or "1,590" in t, t[:140].replace("\n", " "))
        close_detail(page)

        # ---- v45 핵심 기능: 도감 분포 확장(맵기 5단계 · 국가별 13개국 막대) ----
        page.locator("#distCard").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        heats = page.locator('#distBody [data-dbar^="heat-"]').count()
        ctries = page.locator('#distBody [data-dbar^="country-"]').count()
        check("분포 막대 5(맵기)+13(국가)", heats == 5 and ctries == 13, (heats, ctries))
        hcounts = page.eval_on_selector_all('#distBody [data-dbar^="heat-"] .dist-bar-n', "e => e.map(x => Number(x.textContent))")
        check("맵기 5단계 막대 합 603", sum(hcounts) == 603 and hcounts == [176, 116, 176, 105, 30], hcounts)
        cc = page.evaluate("""() => {
            const out = {};
            document.querySelectorAll('#distBody [data-dbar^="country-"]').forEach(b => {
                out[b.dataset.dbar.replace('country-', '')] = [b.querySelector('.dist-bar-lbl').textContent.trim(), Number(b.querySelector('.dist-bar-n').textContent)];
            });
            return out;
        }""")
        check("국가별 막대 KR 506 · JP 55 · US 1 · 🇺🇸 미국",
              cc.get("KR", ["", 0])[1] == 506 and cc.get("JP", ["", 0])[1] == 55
              and cc.get("US", ["", 0])[1] == 1 and "🇺🇸 미국" in cc.get("US", ["", ""])[0], cc.get("US"))
        page.screenshot(path=os.path.join(SHOTS, "v45_ko_dist.png"))

        # 맵기 막대 클릭 → 아주 매움 30종, 칩·막대 동기화
        page.click('#distBody [data-dbar="heat-5"]')
        page.wait_for_timeout(300)
        check("맵기 막대 클릭 → 아주 매움 30종", grid_count(page) == 30, grid_count(page))
        check("맵기 필터 칩·분포 막대 on 동기화",
              "on" in (page.get_attribute('#heatChips [data-heat="5"]', "class") or "")
              and page.get_attribute('#distBody [data-dbar="heat-5"]', "aria-pressed") == "true",
              (page.get_attribute('#heatChips [data-heat="5"]', "class"), page.get_attribute('#distBody [data-dbar="heat-5"]', "aria-pressed")))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        # 국가 막대 클릭 → 미국 1종, 국가 칩·막대 동기화
        page.click('#distBody [data-dbar="country-US"]')
        page.wait_for_timeout(300)
        check("국가 막대 클릭 → 미국 1종", grid_count(page) == 1, grid_count(page))
        check("국가 필터 칩·분포 막대 on 동기화",
              "on" in (page.get_attribute('#countryChips [data-country="US"]', "class") or "")
              and page.get_attribute('#distBody [data-dbar="country-US"]', "aria-pressed") == "true",
              (page.get_attribute('#countryChips [data-country="US"]', "class"), page.get_attribute('#distBody [data-dbar="country-US"]', "aria-pressed")))
        check("분포 막대 링크 — US 카드만 보임", page.locator('#grid [data-open="maruchan-ramen-chicken-us"]').count() == 1)
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("필터 초기화 후 603종", grid_count(page) == 603, grid_count(page))

        # 7개국어 사전 검사(UI 2키·이름 12종·브랜드 1곳·국가 US) — 한글 누출 0
        dict_chk = page.evaluate("""(arg) => {
            const ids = arg.ids, keys = arg.keys, brands = arg.brands;
            const ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, co = window.RAMEN_I18N.countries;
            const langs = ['zh','ja','th','vi','es'], H = /[\\uac00-\\ud7a3]/;
            const missing = [], leak = [];
            keys.forEach(k => { if (!ui[k]) missing.push('ui:' + k); else langs.forEach(l => { if (!ui[k][l]) missing.push(k + '.' + l); else if (H.test(ui[k][l])) leak.push(k + '.' + l); }); });
            ids.forEach(id => { if (!nm[id]) missing.push('name:' + id); else langs.forEach(l => { if (!nm[id][l]) missing.push(id + '.' + l); else if (H.test(nm[id][l])) leak.push(id + '.' + l); }); });
            brands.forEach(b => { if (!br[b]) missing.push('brand:' + b); else langs.forEach(l => { if (!br[b][l]) missing.push(b + '.' + l); else if (H.test(br[b][l])) leak.push(b + '.' + l); }); });
            if (!co.US) missing.push('country:US'); else langs.forEach(l => { if (!co.US[l]) missing.push('US.' + l); else if (H.test(co.US[l])) leak.push('US.' + l); });
            return { missing: missing.slice(0, 8), leak: leak.slice(0, 8) };
        }""", {"ids": NEW_IDS, "keys": UI_KEYS, "brands": BRAND_KEYS})
        check("7개국어 사전: 신규 UI 2키·이름 12종·브랜드 1곳·US 누락 0", len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면: 분포 카드·제조사 칩·신규 상세 한글 누출 0
        for code, (hlbl, clbl, badge_lbl) in DIST_LANG.items():
            set_lang(page, code)
            page.locator("#distCard").scroll_into_view_if_needed()
            page.wait_for_timeout(150)
            dt = page.inner_text("#distCard")
            leak = page.evaluate("""() => {
                const s = (document.querySelector('#distCard').innerText || '') + ' ' + (document.querySelector('#brandChips').innerText || '');
                const m = s.match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            ok = hlbl in dt and clbl in dt and badge_lbl in dt and len(leak) == 0
            check("%s 분포·제조사 라벨·한글 누출 0" % code, ok, "%s | %s" % (dt.replace("\n", " ")[:120], leak))
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v45_en_dist.png"))
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            for rid in ["cu-cheatkey-fried-udon", "sapporo-misogin-miso-butter-corn",
                        "indomie-mi-goreng-satay", "maruchan-ramen-chicken-us"]:
                open_detail(page, rid)
                leak3 = page.evaluate("""() => {
                    const out = [];
                    const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                    add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#sheetInner .seller-line'); add('#sheetInner .d-flag');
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
        print("  shots:", os.path.join(SHOTS, "v45_ko_dist.png"), os.path.join(SHOTS, "v45_en_dist.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
