#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v47 로컬 실렌더 스모크 — 627종(신규 12종: 국내 2 + 일본 4 + 해외 6) ·
해외 통화별 가격 표시(日元·달러·루피·루피아·바트·대만달러, 7개국어) ·
상세 시트 100g당 비교 지표(도감 평균 396kcal·1,526mg, 435종 기준) ·
신규 12종 800×800 로컬 포스터 · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v47_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["nongshim-kaguri-bag", "ottogi-snackmyeon-bigcup"]
NEW_JP = ["acecook-wakame-ramen-goma-shoyu", "sanyo-cupstar-miso",
          "nissin-donbei-tempura-soba-east", "sanyo-cupstar-curry-udon"]
NEW_OV = ["nissin-cupnoodles-protein-hot-spicy-chicken-us", "nissin-cupnoodles-vampire-noodles-us",
          "indomie-goreng-cabe-ijo", "maggi-korean-bbq-chicken-in",
          "mama-cup-creamy-tom-yum-kung", "unipresident-laiyike-shrimp-fishcake"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
CAT_SIZES = {"all": 627, "soup": 415, "stir": 212, "bag": 269, "cup": 399, "named": 32}
P100_LANG = {
    "en": ("Per 100 g", "Calories / 100 g", "Sodium / 100 g", "Dex average"),
    "zh": ("每100克对比", "热量 / 100g", "钠 / 100g", "图鉴平均"),
    "ja": ("100gあたり比較", "カロリー / 100g", "ナトリウム / 100g", "図鑑平均"),
    "th": ("เปรียบเทียบต่อ 100 กรัม", "แคลอรี / 100 กรัม", "โซเดียม / 100 กรัม", "ค่าเฉลี่ยในสารบัญ"),
    "vi": ("So sánh mỗi 100 g", "Calo / 100 g", "Natri / 100 g", "Trung bình trong danh mục"),
    "es": ("Por 100 g", "Calorías / 100 g", "Sodio / 100 g", "Media del catálogo"),
}
UI_KEYS = ["priceLocal", "priceLocalNote"]
CUR_LANG = {
    "en": "In local currency", "zh": "按当地货币标示", "ja": "現地通貨表示",
    "th": "แสดงเป็นสกุลเงินท้องถิ่น", "vi": "Hiển thị theo tiền tệ địa phương", "es": "En moneda local",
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
        check("도감 627장", n == 627, n)
        check("푸터 v47", "v47" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=47 (4곳)", page.content().count("?v=47") >= 4, page.content().count("?v=47"))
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

        # 국가·원산 필터 (JP 63 · US 5 · IN 4 · PH 4 · TW 4 · TH 7 · ID 10 · 수입·해외 117 · 국가 칩 13개국+전체)
        for code, cnt in [("JP", 63), ("US", 5), ("IN", 4), ("PH", 4), ("TW", 4), ("TH", 7), ("ID", 10)]:
            page.click('#countryChips [data-country="%s"]' % code)
            page.wait_for_timeout(280)
            check("%s 국가 필터 %d종" % (code, cnt), grid_count(page) == cnt, grid_count(page))
            page.click("#filterReset")
            page.wait_for_timeout(200)
        check("미국 국가 칩 라벨 🇺🇸 미국", "🇺🇸 미국" in page.inner_text('#countryChips [data-country="US"]'))
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 117종", imp == 117, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        ctry_chips = page.eval_on_selector_all("#countryChips [data-country]", "e => e.map(x => x.dataset.country)")
        check("국가 필터 칩 13개국+전체", len(ctry_chips) == 14 and "US" in ctry_chips, ctry_chips)

        # 신규 국내 2종
        kr_checks = [
            ("nongshim-kaguri-bag", "530", "1,600", "1,245원", "2022.02.25"),
            ("ottogi-snackmyeon-bigcup", "390", "1,750", "1,380원", "2013.05"),
        ]
        for rid, kcal, na, won, dt in kr_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇰🇷 한국" in t and kcal in f and na in f and won in t and dt in f and "편의점 기준가" in t
            check("%s 상세(%s·%s·%s·%s)" % (rid, kcal, na, won, dt), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 일본 4종: 국가 배지·영양·현지 엔화(¥ 표시가 원화로 바뀌지 않음)
        jp_checks = [
            ("acecook-wakame-ramen-goma-shoyu", "329kcal", "2,279", "255엔"),
            ("sanyo-cupstar-miso", "371kcal", "1,847", "236엔"),
            ("nissin-donbei-tempura-soba-east", "491kcal", "2,083", "248엔"),
            ("sanyo-cupstar-curry-udon", "362kcal", "1,769", "236엔"),
        ]
        for rid, kcal, na, yen in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal in f and na in f and yen in t and "현지 통화 기준" in t and (yen.replace("엔", "원") not in f)
            check("%s %s·%s·%s·현지 통화" % (rid, kcal, na, yen), ok, t[:160].replace("\n", " "))
            close_detail(page)

        # 신규 해외 6종
        ov_checks = [
            ("nissin-cupnoodles-protein-hot-spicy-chicken-us", "🇺🇸 미국", "320kcal", "1,520", "$1.33"),
            ("nissin-cupnoodles-vampire-noodles-us", "🇺🇸 미국", "360kcal", "960", "$1.18"),
            ("indomie-goreng-cabe-ijo", "🇮🇩 인도네시아", "410kcal", "830", "Rp 3,560"),
            ("maggi-korean-bbq-chicken-in", "🇮🇳 인도", "302kcal", "773", "₹57"),
            ("mama-cup-creamy-tom-yum-kung", "🇹🇭 태국", "270kcal", "1,800", "฿14"),
            ("unipresident-laiyike-shrimp-fishcake", "🇹🇼 대만", "292kcal", "1,419", "NT$25"),
        ]
        for rid, badge, kcal, na, price in ov_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and kcal in f and na in f and price.replace(" ", "") in f and "현지 통화 기준" in t
            check("%s %s·%s·%s·%s" % (rid, badge, kcal, na, price), ok, t[:160].replace("\n", " "))
            close_detail(page)

        # ---- v47 핵심 기능: 해외 통화별 가격 표시 ----
        t = open_detail(page, "sanyo-kuzefuku-wafu-curry-udon")
        f = t.replace(" ", "")
        check("기존 일본 엔화 항목: 248엔 표시(248원 아님)·현지 통화 안내",
              "248엔" in t and "248원" not in t and "현지 통화 기준" in t and "현지 통화로 표시" in t,
              t[:160].replace("\n", " "))
        page.screenshot(path=os.path.join(SHOTS, "v47_ko_yen.png"))
        close_detail(page)
        jp_card = page.inner_text('#grid [data-open="sanyo-kuzefuku-wafu-curry-udon"]')
        check("일본 엔화 항목 카드에 원화 최저가 없음", "원" not in jp_card, jp_card.replace("\n", " ")[:80])
        t = open_detail(page, "indomie-migoreng")
        f = t.replace(" ", "")
        check("한국에서 원화로 파는 인도미 미고랭은 696원 유지", "696원" in t and "Rp" not in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "nongshim-kaguri-bag")
        check("국내 신규 카구리 원화 표시·편의점 기준가", "1,245원" in t and "편의점 기준가" in t, "")
        close_detail(page)
        # 가격대 필터: 저가(1,000원 이하) 86종, 엔화 항목 제외·원화 수입 라면 포함
        page.click('#priceBandChips [data-pband="low"]')
        page.wait_for_timeout(300)
        low_n = grid_count(page)
        low_html = page.inner_html("#grid")
        check("가격대 저가 필터 86종", low_n == 86, low_n)
        check("가격대 저가에 엔화 항목 없음·원화 인도미 있음",
              'data-open="sanyo-kuzefuku-wafu-curry-udon"' not in low_html and 'data-open="indomie-migoreng"' in low_html, "")
        page.click('#priceBandChips [data-pband="all"]')
        page.wait_for_timeout(240)

        # ---- v46 기능 유지: 상세 100g당 비교 지표 (새 평균 396kcal·1,526mg·435종) ----
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("100g당 비교" in t and "355" in f and "396" in f and "2,063" in f and "1,526" in f
              and "평균보다 10% 낮음" in t and "평균보다 35% 높음" in t and "435종" in t)
        check("100g당 지표 — 마왕 대마왕 미소(355·2,063, 평균 396·1,526·435종)", ok, t[-260:].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "nongshim-kaguri-bag")
        f = t.replace(" ", "")
        check("100g당 지표 — 카구리(424kcal·1,280mg)", "424" in f and "1,280" in f, "")
        close_detail(page)
        t = open_detail(page, "nissin-cupnoodles-vampire-noodles-us")
        f = t.replace(" ", "")
        check("100g당 지표 — 뱀파이어 누들(462kcal·1,231mg)", "462" in f and "1,231" in f, "")
        close_detail(page)
        t = open_detail(page, "maggi-korean-bbq-chicken-in")
        f = t.replace(" ", "")
        check("100g당 지표 — 매기 코리안 BBQ(336kcal·859mg)", "336" in f and "859" in f, "")
        close_detail(page)

        # 미보강 항목 재확인(2026-12-25): 여전히 미공개
        for rid, needle, label in [
            ("cu-miseong-haejang-pollock", "1,800", "CU 미성 해장한컵 북어맛 영양 미공개 유지"),
            ("cu-cheatkey-fried-udon", "2,200", "CU 치트키 튀김폭탄 튀김우동 영양 미공개 유지"),
            ("hanil-jinhan-gogi-jjamppong", "5,900", "한일 진한 고기짬뽕 영양 미공개 유지"),
            ("cu-deulkkae-nurungji-sujebi", "523", "CU 들깨누룽지수제비 나트륨 미공개 유지"),
            ("iga-hankki-nurungji-sujebi", "447", "이가 한끼 누룽지수제비 나트륨 미공개 유지"),
            ("gs25-hyeja-jeontong-udon", "541", "GS25 혜자로운 정통우동 나트륨 미공개 유지"),
            ("shin-heritage", "40주년", "신라면 문화유산 한정판 가격 미공개 유지"),
            ("nissin-demae-iccho-big-cup-sesame-oil", "445", "닛신 출전일정 빅컵 참기름 가격 미공개 유지"),
        ]:
            t = open_detail(page, rid)
            check(label, needle in t, t[:100].replace("\n", " "))
            close_detail(page)

        # ---- v45 기능 유지: 도감 분포 확장(맵기 5단계 · 국가별 13개국 막대) ----
        page.locator("#distCard").scroll_into_view_if_needed()
        page.wait_for_timeout(200)
        heats = page.locator('#distBody [data-dbar^="heat-"]').count()
        ctries = page.locator('#distBody [data-dbar^="country-"]').count()
        check("분포 막대 5(맵기)+13(국가)", heats == 5 and ctries == 13, (heats, ctries))
        hcounts = page.eval_on_selector_all('#distBody [data-dbar^="heat-"] .dist-bar-n', "e => e.map(x => Number(x.textContent))")
        check("맵기 5단계 막대 합 627", sum(hcounts) == 627 and hcounts == [183, 122, 181, 111, 30], hcounts)
        cc = page.evaluate("""() => {
            const out = {};
            document.querySelectorAll('#distBody [data-dbar^="country-"]').forEach(b => {
                out[b.dataset.dbar.replace('country-', '')] = [b.querySelector('.dist-bar-lbl').textContent.trim(), Number(b.querySelector('.dist-bar-n').textContent)];
            });
            return out;
        }""")
        check("국가별 막대 KR 510 · JP 63 · US 5 · IN 4 · PH 4",
              cc.get("KR", ["", 0])[1] == 510 and cc.get("JP", ["", 0])[1] == 63
              and cc.get("US", ["", 0])[1] == 5 and cc.get("IN", ["", 0])[1] == 4 and cc.get("PH", ["", 0])[1] == 4, cc)
        page.screenshot(path=os.path.join(SHOTS, "v47_ko_dist.png"))
        page.click('#distBody [data-dbar="heat-5"]')
        page.wait_for_timeout(300)
        check("맵기 막대 클릭 → 아주 매움 30종", grid_count(page) == 30, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        page.click('#distBody [data-dbar="country-US"]')
        page.wait_for_timeout(300)
        check("국가 막대 클릭 → 미국 5종", grid_count(page) == 5, grid_count(page))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("필터 초기화 후 627종", grid_count(page) == 627, grid_count(page))

        # 7개국어 사전 검사(UI 2키·이름 12종) — 한글 누출 0
        dict_chk = page.evaluate("""(arg) => {
            const ids = arg.ids, keys = arg.keys;
            const ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names;
            const langs = ['zh','ja','th','vi','es'], H = /[\\uac00-\\ud7a3]/;
            const missing = [], leak = [];
            keys.forEach(k => { if (!ui[k]) missing.push('ui:' + k); else langs.forEach(l => { if (!ui[k][l]) missing.push(k + '.' + l); else if (H.test(ui[k][l])) leak.push(k + '.' + l); }); });
            ids.forEach(id => { if (!nm[id]) missing.push('name:' + id); else langs.forEach(l => { if (!nm[id][l]) missing.push(id + '.' + l); else if (H.test(nm[id][l])) leak.push(id + '.' + l); }); });
            return { missing: missing.slice(0, 8), leak: leak.slice(0, 8), uiN: Object.keys(ui).length };
        }""", {"ids": NEW_IDS, "keys": UI_KEYS})
        check("7개국어 사전: 신규 UI 2키·이름 12종 누락 0 (UI %d키)" % dict_chk["uiN"], len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면: 100g당 지표 라벨·현지 통화 라벨·한글 누출 0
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
            close_detail(page)
            open_detail(page, "sanyo-kuzefuku-wafu-curry-udon")
            cur_seg = page.inner_text("#sheetInner .price-card")
            leakc = page.evaluate("""() => {
                const s = (document.querySelector('#sheetInner .price-card') || {}).innerText || '';
                const m = s.match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            cur_ok = CUR_LANG[code] in cur_seg and "¥248" in cur_seg and "248원" not in cur_seg and len(leakc) == 0
            check("%s 통화 표시 라벨·¥248·한글 누출 0" % code, cur_ok, "%s | %s" % (cur_seg.replace("\n", " ")[:110], leakc))
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v47_en_yen.png"))
            close_detail(page)
            for rid in NEW_IDS:
                open_detail(page, rid)
                leak3 = page.evaluate("""() => {
                    const out = [];
                    const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                    add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#sheetInner .seller-line'); add('#sheetInner .d-flag'); add('#sheetInner #per100'); add('#sheetInner .price-card');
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
        print("  shots:", os.path.join(SHOTS, "v47_ko_yen.png"), os.path.join(SHOTS, "v47_en_yen.png"), os.path.join(SHOTS, "v47_ko_dist.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
