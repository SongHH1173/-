#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v51 로컬 실렌더 스모크 — 676종(신규 13종: 국내 3 + 일본 5 + 해외 5) ·
내 수집 통계 요약 모달의 100g당 평균 지표(도감 평균 대비 증감·복사 텍스트·7개국어) ·
신규 13종 800×800 로컬 포스터 · 100g당 지표 468종(평균 398kcal·1,546mg) ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v51_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-deep-carbonara-jin-jjamppong", "samyang-maepteng-cool-spicy-bibim-kimchi",
          "ottogi-jin-ramen-slightly-spicy-big-cup"]
NEW_JP = ["acecook-otoriyose-nippon-hanasaki-crab-shoyu", "acecook-otoriyose-nippon-ise-ebi-miso",
          "acecook-otoriyose-nippon-oma-tuna-shio", "acecook-supercup-1-5-shibire-tantanmen",
          "myojo-ippei-chan-omori-kohaku-mayo"]
NEW_OV = ["nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "nissin-cup-noodles-wings-garlic-parmesan-us",
          "mie-sedaap-cup-goreng-pedas-dinamit-id", "cj-ohya-mi-kuah-ayam-bawang-id",
          "haohao-premium-mi-tron-sa-te-tom-tac-vn"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

# 언어별: 100g당 저칼로리 토글, 100g당 저나트륨 토글, 650종 돌파 배지, 통계 100g당 평균 제목
PK_LBL = {
    "ko": ("100g당 저칼로리", "100g당 저나트륨", "650종 돌파", "먹어본 100g당 평균"),
    "en": ("Low kcal per 100 g", "Low sodium per 100 g", "Past 650", "Your per-100 g average"),
    "zh": ("每100克低热量", "每100克低钠", "突破650种", "吃过的每100克平均"),
    "ja": ("100gあたり低カロリー", "100gあたり低ナトリウム", "650種突破", "食べた100gあたり平均"),
    "th": ("แคลอรีต่ำต่อ 100 กรัม", "โซเดียมต่ำต่อ 100 กรัม", "เกิน 650 ชนิด", "ค่าเฉลี่ยต่อ 100 กรัมที่เคยกิน"),
    "vi": ("Ít calo trên 100 g", "Ít natri trên 100 g", "Vượt 650 loại", "Trung bình mỗi 100 g đã ăn"),
    "es": ("Bajo en calorías por 100 g", "Bajo en sodio por 100 g", "Más de 650", "Media por 100 g de lo probado"),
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


def open_stats(page):
    page.click('#collect [data-stats="1"]')
    page.wait_for_timeout(250)


def stats_html(page):
    return page.evaluate("""() => { const m = document.getElementById('statsModal'); return m ? String(m.querySelector('.stats-card').innerHTML) : ''; }""")


def stats_text(page):
    return page.evaluate("""() => { const m = document.getElementById('statsModal'); return m ? String(m.querySelector('#statsP100') ? m.querySelector('#statsP100').innerText : '') : ''; }""")


def stats_share(page):
    return page.evaluate("""() => { const t = document.getElementById('statsShare'); return t ? String(t.value || '') : ''; }""")


def close_stats(page):
    page.click('#statsModal [data-statsclose]')
    page.wait_for_timeout(150)


def stats_leak(page):
    return page.evaluate("""() => {
        const m = document.getElementById('statsModal'); if (!m) return ['NO_MODAL'];
        const out = [];
        const a = String(m.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (a) out.push(...a);
        const t = document.getElementById('statsShare'); if (t) { const b = String(t.value || '').match(/[\\uac00-\\ud7a3]+/g); if (b) out.push(...b); }
        return Array.from(new Set(out)).slice(0, 6);
    }""")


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
        check("도감 676장", n == 676, n)
        check("푸터 v51", "v51" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=51 (4곳)", page.content().count("?v=51") >= 4, page.content().count("?v=51"))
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
        for code, cnt in [("KR", 519), ("JP", 83), ("US", 15), ("TH", 10), ("SG", 4), ("ID", 14), ("IN", 4), ("TW", 5), ("PH", 4), ("VN", 6)]:
            page.click('#countryChips [data-country="%s"]' % code) if page.locator('#countryChips [data-country="%s"]' % code).count() else None
            page.wait_for_timeout(250)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(180)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(280)
        imp = grid_count(page)
        check("수입·해외 필터 157종", imp == 157, imp)
        page.click("#filterReset")
        page.wait_for_timeout(200)

        # 신규 국내 3종
        for rid, kcal, na, won, wt, rel, pk, pn in [
            ("ottogi-deep-carbonara-jin-jjamppong", "505", "1,460", "2,000원", "110g", "2026.10.14", "459", "1,327"),
            ("samyang-maepteng-cool-spicy-bibim-kimchi", "545", "1,220", "1,400원", "134g", "2025.03.27", "407", "910"),
            ("ottogi-jin-ramen-slightly-spicy-big-cup", "495", None, "1,600원", "110g", "", "450", None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = ("🇰🇷 한국" in t and kcal + "kcal" in f and won in t and "편의점 기준가" in t
                  and wt in f and pk in f and "398" in f and "468종" in t)
            if na:
                ok = ok and na in f and pn in f and "1,546" in f
            if rel:
                ok = ok and rel in f
            check("%s 상세(%s·%s·%s·%s·100g %s/%s)" % (rid, kcal, na or "-", won, wt, pk, pn or "-"), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen, wt, rel, pk, pn in [
            ("acecook-otoriyose-nippon-hanasaki-crab-shoyu", "268", "1,572", "255엔", "63g", "2027.01.04", "425", "2,495"),
            ("acecook-otoriyose-nippon-ise-ebi-miso", "268", "1,572", "255엔", "63g", "2027.01.04", "425", "2,495"),
            ("acecook-otoriyose-nippon-oma-tuna-shio", "250", None, "255엔", None, "2027.01.04", None, None),
            ("acecook-supercup-1-5-shibire-tantanmen", None, None, "298엔", None, "2027.01.11", None, None),
            ("myojo-ippei-chan-omori-kohaku-mayo", None, None, "368엔", "179g", "2026.12.28", None, None),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and yen in t and "현지 통화 기준" in t and rel in f
            if kcal:
                ok = ok and kcal + "kcal" in f
            if na:
                ok = ok and na in f and pk in f and pn in f
            if wt:
                ok = ok and wt in f
            check("%s 상세(%s·%s%s)" % (rid, yen, rel, ("·%skcal·%s·100g %s/%s" % (kcal, na, pk, pn)) if kcal else ""), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, price, wt, rel, kcal, na, pk, pn in [
            ("nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "🇺🇸 미국", "$1.18", "85g", "2026.01.21", "380", "1,180", "447", "1,388"),
            ("nissin-cup-noodles-wings-garlic-parmesan-us", "🇺🇸 미국", "$1.18", "85g", "2026.01.21", "380", "1,130", "447", "1,329"),
            ("mie-sedaap-cup-goreng-pedas-dinamit-id", "🇮🇩 인도네시아", "Rp 5,700", "83g", "2026.11", None, None, None, None),
            ("cj-ohya-mi-kuah-ayam-bawang-id", "🇮🇩 인도네시아", "Rp 4,800", "68g", "2026.12", None, None, None, None),
            ("haohao-premium-mi-tron-sa-te-tom-tac-vn", "🇻🇳 베트남", "7,000₫", "87g", "", None, None, None, None),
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
            check("%s 상세(%s·%s%s)" % (rid, badge, price, ("·%skcal·%s" % (kcal, na)) if kcal else ""), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표 평균 갱신 (398kcal·1,546mg·468종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,546" in f and "468종" in t and "평균보다 33% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,546·468종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)

        # ---- v51 신규 기능: 내 수집 통계 요약 모달의 100g당 평균 지표 ----
        page.click("#collect") if page.locator("#collect [data-stats='1']").count() == 0 else None
        page.wait_for_timeout(150)
        open_stats(page)
        sh = stats_html(page)
        stt = stats_text(page)
        check("통계 모달 100g당 평균 블록 표시", 'id="statsP100"' in sh and "먹어본 100g당 평균" in sh, stt[:120].replace("\n", " "))
        check("먹어본 데이터 없을 때 안내 문구", "100g당 정보가 있는 라면을 먹어보면" in sh and "kcal" not in stt, stt[:160].replace("\n", " "))
        page.screenshot(path=os.path.join(SHOTS, "v51_stats_p100_empty.png"))
        close_stats(page)

        # K1을 먹어봄으로 표시 → 459kcal·1,327mg, 도감 평균 398·1,546 대비 +15%·-14%
        open_detail(page, "ottogi-deep-carbonara-jin-jjamppong")
        page.click('#sheetInner [data-eat="ottogi-deep-carbonara-jin-jjamppong"]')
        page.wait_for_timeout(150)
        close_detail(page)
        open_stats(page)
        stt = stats_text(page)
        sh = stats_share(page)
        f = stt.replace(" ", "")
        check("통계 100g당 평균(1종: 459kcal·1,327mg)", "459" in f and "1,327" in f and "1종 기준" in stt, stt.replace("\n", " ")[:220])
        check("도감 평균(398kcal·1,546mg) 대비 증감 표시", "398kcal" in f and "1,546mg" in f and "평균보다 15% 높음" in stt and "평균보다 14% 낮음" in stt, stt.replace("\n", " ")[:260])
        check("통계 100g당 평균 468종 기준 안내", "468종" in stt, stt.replace("\n", " ")[-120:])
        check("복사 텍스트에 100g당 평균 줄", "먹어본 100g당 평균:" in sh and "459 kcal (평균보다 15% 높음)" in sh
              and "1,327 mg (평균보다 14% 낮음)" in sh and "1종 기준" in sh, sh[-260:].replace("\n", " | "))
        page.screenshot(path=os.path.join(SHOTS, "v51_stats_p100_ko.png"))
        close_stats(page)

        # 100g당 값이 있는 두 번째 라면(에이스콕 NIPPON 꽃게 425/2,495) 추가 → 평균 442 / 1,911
        open_detail(page, "acecook-otoriyose-nippon-hanasaki-crab-shoyu")
        page.click('#sheetInner [data-eat="acecook-otoriyose-nippon-hanasaki-crab-shoyu"]')
        page.wait_for_timeout(150)
        close_detail(page)
        open_stats(page)
        stt = stats_text(page)
        f = stt.replace(" ", "")
        check("통계 100g당 평균 2종(442kcal·1,911mg)", "442" in f and "1,911" in f and "2종 기준" in stt, stt.replace("\n", " ")[:220])
        check("2종 평균 증감(칼로리 +11%·나트륨 +24%)", "평균보다 11% 높음" in stt and "평균보다 24% 높음" in stt, stt.replace("\n", " ")[:260])
        close_stats(page)

        # ---- v50 기능 유지 확인: ‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글 ----
        page.click('[data-tab="dex"]')
        page.wait_for_timeout(300)
        if page.locator("#filterReset").is_visible():
            page.click("#filterReset")
            page.wait_for_timeout(200)
        base_pool = pool_text(page)
        check("뽑기 기준 풀(676)", "676" in base_pool, base_pool)
        kt = page.locator('[data-pktoggle="p100kcal"]')
        nt = page.locator('[data-pktoggle="p100na"]')
        check("100g당 토글 2개 표시", kt.count() == 1 and nt.count() == 1, (kt.count(), nt.count()))
        kt.click()
        page.wait_for_timeout(250)
        check("100g당 저칼로리 풀 79종", "79" in pool_text(page), pool_text(page))
        nt.click()
        page.wait_for_timeout(250)
        check("두 토글 함께 43종", "43" in pool_text(page), pool_text(page))
        kt.click()
        page.wait_for_timeout(200)
        check("저나트륨만 풀 130종", "130" in pool_text(page), pool_text(page))
        nt.click()
        page.wait_for_timeout(200)
        check("토글 해제 시 풀 복귀", pool_text(page) == base_pool, pool_text(page))

        # ---- 7개국어: 토글 라벨·650 배지·통계 100g당 평균 라벨·신규 상세 한글 누출 0 ----
        for code, (l1, l2, badge, p100title) in PK_LBL.items():
            if code == "ko":
                continue
            set_lang(page, code)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(300)
            kt = page.locator('[data-pktoggle="p100kcal"]')
            nt = page.locator('[data-pktoggle="p100na"]')
            pt = page.inner_text("#picker")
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
            # 통계 모달 100g당 평균 제목·한글 누출 0
            open_stats(page)
            sh = stats_html(page)
            lk = stats_leak(page)
            check("%s 통계 100g당 평균 제목·한글 누출 0" % code, p100title in sh and len(lk) == 0, lk)
            if code in ("ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v51_stats_%s.png" % code))
            close_stats(page)
            page.click('[data-tab="dex"]')
            page.wait_for_timeout(250)
            t = open_detail(page, "ottogi-deep-carbonara-jin-jjamppong")
            dleak = page.evaluate("""() => {
                const out = [];
                const d = document.querySelector('#sheetInner .d-desc'); if (d) { const m = String(d.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const n = document.querySelector('#sheetInner #dTitle'); if (n) { const m = String(n.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const p = document.querySelector('#sheetInner #per100'); if (p) { const m = String(p.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 신규 상세 한글 누출 0" % code, len(dleak) == 0 and "505" in t, dleak)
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
