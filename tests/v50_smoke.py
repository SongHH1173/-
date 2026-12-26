#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v50 로컬 실렌더 스모크 — 663종(신규 12종: 국내 2 + 일본 5 + 해외 5) ·
‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글(7개국어) · 650종 돌파 배지 ·
신규 12종 800×800 로컬 포스터 · 100g당 지표 461종(평균 398kcal·1,544mg) ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v50_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-cupnoodle-tomyum-rice-noodle", "cu-heyroo-ramyeon-deuktem"]
NEW_JP = ["nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "myojo-wakashachiya-koku-uma-curry-udon",
          "acecook-konshin-ippin-tokusei-wantan-miso-oomori", "maruchan-qtta-kankoku-rose-cream",
          "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka"]
NEW_OV = ["nongshim-kpdh-shin-ramyun-zoey-us", "nongshim-kpdh-zoey-burger-hero-us",
          "cj-ohya-mi-goreng-creamy-pedas-id", "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id",
          "taiwan-ttl-guai-five-spice-teppan-dry-noodle"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

# 언어별: 100g당 저칼로리 토글, 100g당 저나트륨 토글, 650종 돌파 배지
PK_LBL = {
    "ko": ("100g당 저칼로리", "100g당 저나트륨", "650종 돌파"),
    "en": ("Low kcal per 100 g", "Low sodium per 100 g", "Past 650"),
    "zh": ("每100克低热量", "每100克低钠", "突破650种"),
    "ja": ("100gあたり低カロリー", "100gあたり低ナトリウム", "650種突破"),
    "th": ("แคลอรีต่ำต่อ 100 กรัม", "โซเดียมต่ำต่อ 100 กรัม", "เกิน 650 ชนิด"),
    "vi": ("Ít calo trên 100 g", "Ít natri trên 100 g", "Vượt 650 loại"),
    "es": ("Bajo en calorías por 100 g", "Bajo en sodio por 100 g", "Más de 650"),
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
    page.wait_for_timeout(450)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def pool_text(page):
    return page.inner_text("#picker .pk-pool")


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
        check("도감 663장", n == 663, n)
        check("푸터 v50", "v50" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=50 (4곳)", page.content().count("?v=50") >= 4, page.content().count("?v=50"))
        check("분포 배지 650종 돌파", page.inner_text("#distBadge").strip() == "650종 돌파", page.inner_text("#distBadge"))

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

        # 국가·원산 필터
        for code, cnt in [("KR", 516), ("JP", 78), ("US", 13), ("TH", 10), ("SG", 4), ("ID", 12), ("IN", 4), ("TW", 5), ("PH", 4)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 147종", imp == 147, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 2종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("ottogi-cupnoodle-tomyum-rice-noodle", "145", "750", "1,580원", "44g", "", "330", "1,705"),
            ("cu-heyroo-ramyeon-deuktem", "465", "1,850", "480원", "110g", "2021.04.22", "423", "1,682"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and kcal + "kcal" in f and na in f and won in t and "편의점 기준가" in t
                  and wt in f and "전기밥솥" not in t)
            ok = ok and pk in f and pn in f and "398" in f and "1,544" in f and "461종" in t
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·%s·100g %s/%s)" % (rid, kcal, na, won, wt, pk, pn), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종 (2027-01 신제품)
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "735", "2,397", "348엔", "166g", "2027.01.04", "443", "1,444"),
            ("myojo-wakashachiya-koku-uma-curry-udon", None, None, "358엔", "117g", "2027.01.11", None, None),
            ("acecook-konshin-ippin-tokusei-wantan-miso-oomori", None, None, "308엔", None, "2027.01.18", None, None),
            ("maruchan-qtta-kankoku-rose-cream", None, None, "236엔", "77g", "2027.01.11", None, None),
            ("maruchan-shinjun-ya-honjo-kinjiki-tori-chuka", None, None, "298엔", "109g", "2027.01.04", None, None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            if kcal:
                ok = ok and kcal + "kcal" in f and na in f and pk in f and pn in f
            if wt:
                ok = ok and wt in f
            check("%s 상세(%s·%s%s)" % (rid, yen, rel, ("·%skcal·%s·100g %s/%s" % (kcal, na, pk, pn)) if kcal else "") , ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("nongshim-kpdh-shin-ramyun-zoey-us", "🇺🇸 미국", "$1.68", "75g", "", "300", "1,200", "400", "1,600"),
            ("nongshim-kpdh-zoey-burger-hero-us", "🇺🇸 미국", "$3.49", "95g", "", None, "1,530", None, None),
            ("cj-ohya-mi-goreng-creamy-pedas-id", "🇮🇩 인도네시아", "Rp 5,700", "75g", "2026.12", None, None, None, None),
            ("cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id", "🇮🇩 인도네시아", "Rp 4,800", "67g", "2026.12", None, None, None, None),
            ("taiwan-ttl-guai-five-spice-teppan-dry-noodle", "🇹🇼 대만", "NT$49", None, "2026.11", None, None, None, None),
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
            elif na:
                ok = ok and na in f
            check("%s 상세(%s·%s%s)" % (rid, badge, price, ("·%skcal·%s" % (kcal, na)) if kcal else ""), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,544mg·461종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,544" in f and "461종" in t and "평균보다 34% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,544·461종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "ottogi-cupnoodle-tomyum-rice-noodle")
        f = t.replace(" ", "")
        check("컵누들 똠얌꿍 100g당 지표(330kcal·1,705mg)", "330" in f and "1,705" in f, "")
        close_detail(page)

        # ---- v50 신규 기능: ‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글 ----
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(300)
        if page.locator("#filterReset").is_visible():
            page.click("#filterReset")
            page.wait_for_timeout(200)
        base_pool = pool_text(page)
        check("뽑기 기준 풀(663)", "663" in base_pool, base_pool)
        kt = page.locator('[data-pktoggle="p100kcal"]')
        nt = page.locator('[data-pktoggle="p100na"]')
        check("100g당 토글 2개 표시", kt.count() == 1 and nt.count() == 1, (kt.count(), nt.count()))
        check("토글 라벨 ko", "100g당 저칼로리" in kt.inner_text() and "350kcal" in kt.inner_text() and "100g당 저나트륨" in nt.inner_text() and "1,200mg" in nt.inner_text(), (kt.inner_text(), nt.inner_text()))
        kt.click()
        page.wait_for_timeout(250)
        k_pool = pool_text(page)
        check("100g당 저칼로리 풀 79종", "79" in k_pool, k_pool)
        check("저칼로리 토글 눌림", page.get_attribute('[data-pktoggle="p100kcal"]', "aria-pressed") == "true")
        nt.click()
        page.wait_for_timeout(250)
        both_pool = pool_text(page)
        check("두 토글 함께 43종", "43" in both_pool, both_pool)
        page.click("#pkRoll")
        page.wait_for_timeout(300)
        pk_html = page.inner_text("#picker")
        check("뽑힌 카드에 100g당 수치 표시", "kcal / 100 g" in pk_html and "mg / 100 g" in pk_html, pk_html[:160].replace("\n", " "))
        page.screenshot(path=os.path.join(SHOTS, "v50_picker_p100_ko.png"))
        kt.click()
        page.wait_for_timeout(200)
        check("저나트륨만 풀 129종", "129" in pool_text(page) and "kcal / 100 g" not in page.inner_text("#picker"), pool_text(page))
        nt.click()
        page.wait_for_timeout(200)
        check("토글 해제 시 풀 복귀", pool_text(page) == base_pool, pool_text(page))
        check("토글 해제 시 100g당 표시 제거", "kcal / 100 g" not in page.inner_text("#picker"))

        # ---- 6개 언어: 토글 라벨·배지·신규 상세 한글 누출 0 ----
        for code, (l1, l2, badge) in PK_LBL.items():
            if code == "ko":
                continue
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(300)
            kt = page.locator('[data-pktoggle="p100kcal"]')
            nt = page.locator('[data-pktoggle="p100na"]')
            pt = pk_html_lang = page.inner_text("#picker")
            leak = page.evaluate("""() => {
                const out = [];
                const m = String(document.querySelector('#picker').innerText||'').match(/[\\uac00-\\ud7a3]+/g);
                if (m) out.push(...m);
                const b = String(document.querySelector('#distBadge').innerText||'').match(/[\\uac00-\\ud7a3]+/g);
                if (b) out.push(...b);
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            ok = l1 in pt and l2 in pt and l1 in kt.inner_text() and l2 in nt.inner_text()
            ok = ok and page.inner_text("#distBadge").strip() == badge and len(leak) == 0
            check("%s 토글 라벨·650 배지·한글 누출 0" % code, ok, (leak, page.inner_text("#distBadge")))
            if code in ("ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v50_picker_%s.png" % code))
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(250)
            t = open_detail(page, "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu")
            dleak = page.evaluate("""() => {
                const out = [];
                const d = document.querySelector('#sheetInner .d-desc'); if (d) { const m = String(d.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const n = document.querySelector('#sheetInner #dTitle'); if (n) { const m = String(n.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const p = document.querySelector('#sheetInner #per100'); if (p) { const m = String(p.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 신규 상세 한글 누출 0" % code, len(dleak) == 0 and "735" in t, dleak)
            close_detail(page)
            set_lang(page, "ko")
            page.wait_for_timeout(150)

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
