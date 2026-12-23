#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v44 로컬 실렌더 스모크 — 591종(+신규 12종: 국내 1 + 일본 5 + 해외 6) · 빠른 컬렉션(7개국어) ·
신규 12종 800×800 로컬 포스터 · 미보강 4종 재확인 · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v44_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["pulmuone-seoul-kalguksu"]
NEW_JP = ["acecook-corn-shio-butter", "acecook-asari-shoyu-butter", "seven-premium-sendai-karamiso",
          "myojo-ippei-chan-yakisoba", "acecook-supercup-tonkotsu"]
NEW_OV = ["unipresident-manhan-tsaoshao-beef", "unipresident-laotan-suancai-beef",
          "luckyme-pancit-canton-chilimansi", "popmie-ayam-bawang",
          "waiwai-tom-yum-shrimp", "maggi-kari"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
QC_IDS = ["new", "light", "lowna", "value", "hot", "micro", "import"]
QC_COUNTS = [123, 162, 179, 97, 30, 41, 87]
CAT_SIZES = {"all": 591, "soup": 386, "stir": 205, "bag": 259, "cup": 373, "named": 32}
QC_LANG = {
    "en": ("Quick collections", "New in 2026", "Extra hot"),
    "zh": ("快捷合集", "2026新品", "超辣"),
    "ja": ("クイックコレクション", "2026新作", "激辛"),
    "th": ("คอลเลกชันด่วน", "ใหม่ปี 2026", "เผ็ดจัด"),
    "vi": ("Bộ sưu tập nhanh", "Hàng mới 2026", "Rất cay"),
    "es": ("Colecciones rápidas", "Novedades 2026", "Muy picante"),
}
UI_KEYS = ["qcLbl", "qcNew", "qcLight", "qcLowNa", "qcValue", "qcHot", "qcMicro", "qcImport", "qcApplied", "qcHint"]
BRAND_KEYS = ["통일", "팝미", "와이와이", "마기"]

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
        check("도감 591장", n == 591, n)
        check("푸터 v44", "v44" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=44 (4곳 이상)", page.content().count("?v=44") >= 4, page.content().count("?v=44"))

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

        # 국가·원산 필터
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = grid_count(page)
        check("일본 필터 49종", jp == 49, jp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 87종", imp == 87, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 신규 국내 1종: 영양·가격·국가·출시일
        t = open_detail(page, "pulmuone-seoul-kalguksu")
        f = t.replace(" ", "")
        check("로스팅 서울칼국수 상세(330kcal·1,620·1,363·5,450·2026.12.15)",
              all(x in f for x in ["330kcal", "1,620", "1,363", "5,450", "2026.12.15"]) and "🇰🇷 한국" in t,
              t[:150].replace("\n", " "))
        close_detail(page)

        # 신규 일본 5종: 국가 배지·영양·엔화 가격
        jp_checks = [
            ("acecook-corn-shio-butter", "271kcal", "1,258", "187엔", "03:00"),
            ("acecook-asari-shoyu-butter", "266kcal", "1,454", "187엔", "03:00"),
            ("seven-premium-sendai-karamiso", "446kcal", "2,240", "224엔", "03:00"),
            ("myojo-ippei-chan-yakisoba", "584kcal", "1,847", "252엔", "04:00"),
            ("acecook-supercup-tonkotsu", "501kcal", "2,476", "266엔", "03:00"),
        ]
        for rid, kcal, na, yen, tm in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal in f and na in f and yen in t and page.inner_text("#timerTime") == tm
            check("%s %s·%s·%s·타이머 %s" % (rid, kcal, na, yen, tm), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 신규 해외 6종: 국가 배지·영양·현지 가격
        ov_checks = [
            ("unipresident-manhan-tsaoshao-beef", "🇹🇼 대만", "572kcal", "2,132", "NT$42"),
            ("unipresident-laotan-suancai-beef", "🇨🇳 중국", "514kcal", "2,490", "10.9"),
            ("luckyme-pancit-canton-chilimansi", "🇵🇭 필리핀", "361kcal", "1,069", "₱14.75"),
            ("popmie-ayam-bawang", "🇮🇩 인도네시아", "330kcal", "1,320", "Rp 4,390"),
            ("waiwai-tom-yum-shrimp", "🇹🇭 태국", "288kcal", "1,800", "A$0.85"),
            ("maggi-kari", "🇲🇾 말레이시아", "343kcal", "1,254", "RM4.59"),
        ]
        for rid, badge, kcal, na, price in ov_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and kcal in f and na in f and price in t
            check("%s %s·%s·%s·%s" % (rid, badge, kcal, na, price), ok, t[:140].replace("\n", " "))
            close_detail(page)

        # 기존 4종 미보강 재확인(2026-12-23): 여전히 미공개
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

        # ---- v44 핵심 기능: 빠른 컬렉션 ----
        page.locator("#qcoll").scroll_into_view_if_needed()
        check("빠른 컬렉션 라벨", page.inner_text("#qcLbl") == "빠른 컬렉션", page.inner_text("#qcLbl"))
        chips = page.eval_on_selector_all("#qcChips [data-qc]", "e => e.map(x => x.dataset.qc)")
        check("빠른 컬렉션 7칩", chips == QC_IDS, chips)
        counts = page.eval_on_selector_all("#qcChips [data-qc]", "e => e.map(x => Number((x.querySelector('.chip-n')||{}).textContent||0))")
        check("빠른 컬렉션 칩별 종수", counts == QC_COUNTS, counts)
        page.screenshot(path=os.path.join(SHOTS, "v44_ko_qcoll.png"))

        page.click('#qcChips [data-qc="new"]')
        page.wait_for_timeout(250)
        check("2026 신상 → 123종", grid_count(page) == 123, grid_count(page))
        check("2026 신상 칩 on·출시 필터 동기화",
              page.get_attribute('#qcChips [data-qc="new"]', "aria-pressed") == "true"
              and "on" in (page.get_attribute('#freshChips [data-fresh="2026"]', "class") or ""),
              page.get_attribute('#freshChips [data-fresh="2026"]', "class"))
        # 다른 필터가 켜져 있어도 컬렉션이 초기화하고 그 테마만
        page.click('#brandChips [data-brand="농심"]')
        page.wait_for_timeout(180)
        page.click('#qcChips [data-qc="light"]')
        page.wait_for_timeout(250)
        check("가벼운 한 끼 → 162종(브랜드 필터 해제)", grid_count(page) == 162, grid_count(page))
        check("가벼운 한 끼 칩 on·이전 칩 off",
              page.get_attribute('#qcChips [data-qc="light"]', "aria-pressed") == "true"
              and page.get_attribute('#qcChips [data-qc="new"]', "aria-pressed") == "false")
        # 다시 누르면 해제
        page.click('#qcChips [data-qc="light"]')
        page.wait_for_timeout(250)
        check("컬렉션 다시 누르면 해제 → 591종", grid_count(page) == 591, grid_count(page))
        # 나머지 테마 개수·행 수 일치
        for qid, qcnt in [("lowna", 179), ("value", 97), ("hot", 30), ("micro", 41), ("import", 87)]:
            page.click('#qcChips [data-qc="%s"]' % qid)
            page.wait_for_timeout(220)
            ok = grid_count(page) == qcnt and page.get_attribute('#qcChips [data-qc="%s"]' % qid, "aria-pressed") == "true"
            check("빠른 컬렉션 %s → %d종" % (qid, qcnt), ok, grid_count(page))
            page.click('#qcChips [data-qc="%s"]' % qid)
            page.wait_for_timeout(220)
        check("모든 컬렉션 해제 후 591종", grid_count(page) == 591, grid_count(page))
        # 수입 컬렉션은 원산 필터와 동기화
        page.click('#qcChips [data-qc="import"]')
        page.wait_for_timeout(220)
        check("수입·해외 칩 on·원산 필터 동기화",
              page.get_attribute('#qcChips [data-qc="import"]', "aria-pressed") == "true"
              and "on" in (page.get_attribute('#originChips [data-origin="import"]', "class") or ""))
        page.click('#qcChips [data-qc="import"]')
        page.wait_for_timeout(220)

        # 7개국어 사전 검사(UI 10키·이름 12종·브랜드 4곳) — 한글 누출 0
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
        check("7개국어 사전: 신규 UI 10키·이름 12종·브랜드 4곳 누락 0", len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면: 빠른 컬렉션 라벨·신규 상세 한글 누출 0
        for code, (lbl, new_lbl, hot_lbl) in QC_LANG.items():
            set_lang(page, code)
            page.locator("#qcoll").scroll_into_view_if_needed()
            qt = page.inner_text("#qcoll")
            leak = page.evaluate("""() => {
                const el = document.querySelector('#qcoll');
                const m = String(el ? el.innerText : '').match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            ok = lbl in qt and new_lbl in qt and hot_lbl in qt and len(leak) == 0
            check("%s 빠른 컬렉션 라벨·한글 누출 0" % code, ok, "%s | %s" % (qt.replace("\n", " ")[:110], leak))
            # 컬렉션 클릭 후 토스트에도 한글 누출 0
            page.click('#qcChips [data-qc="new"]')
            page.wait_for_timeout(250)
            leak2 = page.evaluate("""() => {
                const el = document.querySelector('#toast');
                const m = String(el ? el.innerText : '').match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            check("%s 빠른 컬렉션 토스트 한글 누출 0" % code, len(leak2) == 0, leak2)
            page.click('#qcChips [data-qc="new"]')
            page.wait_for_timeout(200)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v44_en_qcoll.png"))
        # 신규 상세 6개 언어 한글 누출 0 (국내 1 + 일본 1 + 해외 2)
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            for rid in ["pulmuone-seoul-kalguksu", "acecook-corn-shio-butter",
                        "unipresident-manhan-tsaoshao-beef", "luckyme-pancit-canton-chilimansi"]:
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
        print("  shots:", os.path.join(SHOTS, "v44_ko_qcoll.png"), os.path.join(SHOTS, "v44_en_qcoll.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
