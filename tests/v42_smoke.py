#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v42 로컬 실렌더 스모크 — 567종(+신규 12종) · 국가별 도장깨기(7개국어) ·
신규 12종 800×800 로컬 포스터 · 농심 삼계탕라면 영양정보 공개 반영 · 미보강 4종 재확인 ·
조리 타이머 유지 · 라면 올림픽 6종목 유지 · 깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v42_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["samlip-haimyeon-jang-kalguksu", "samlip-haimyeon-gwangcheon-kim-udon",
           "hanil-bon-gojang-katsuo-udon", "hanil-bon-gojang-eolkeun-yubu-udon", "hanil-jeongtong-twigim-udon",
           "ottogi-jeju-ttot-cup", "ottogi-mensarang-yubu-udon-2p", "nissin-cupnoodle-miso",
           "nissin-cupnoodle-karamiso", "maruchan-akai-kitsune-udon-higashi",
           "maruchan-midori-no-tanuki-soba-higashi", "sanyo-cupstar-shoyu"]
CAT_SIZES = {"all": 567, "soup": 366, "stir": 201, "bag": 253, "cup": 355, "named": 32}
CSTAMP_LANG = {
    "en": ("Country stamps", "countries completed"),
    "zh": ("国家制霸印章", "国已通关"),
    "ja": ("国別制覇スタンプ", "か国 制覇"),
    "th": ("สะสมตราตามประเทศ", "ประเทศ"),
    "vi": ("Bộ tem theo quốc gia", "quốc gia"),
    "es": ("Sellos por país", "países completados"),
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

        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 567장", n == 567, n)
        check("푸터 v42", "v42" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=42 (4곳 이상)", page.content().count("?v=42") >= 4, page.content().count("?v=42"))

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
        jp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("일본 필터 38종", jp == 38, jp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 70종", imp == 70, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 신규 국내 7종: 영양·가격·국가
        kr_checks = [
            ("samlip-haimyeon-jang-kalguksu", ["408kcal", "2,450", "3,800", "삼립"]),
            ("samlip-haimyeon-gwangcheon-kim-udon", ["321kcal", "1,830", "4,500", "2026.01.21"]),
            ("hanil-bon-gojang-katsuo-udon", ["220kcal", "1,500", "2,500", "한일식품"]),
            ("hanil-bon-gojang-eolkeun-yubu-udon", ["230kcal", "2,200", "2,500"]),
            ("hanil-jeongtong-twigim-udon", ["415kcal", "2,180", "3,900"]),
            ("ottogi-jeju-ttot-cup", ["430kcal", "1,560", "2,500"]),
            ("ottogi-mensarang-yubu-udon-2p", ["543", "435kcal", "2,001", "8,480"]),
        ]
        for rid, needles in kr_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = all(nd in f for nd in needles) and ("🇰🇷 한국" in t)
            check("%s 국내 상세(%s)" % (rid, "·".join(needles)), ok, t[:150].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종: 국가 배지·영양·엔화 가격
        jp_checks = [
            ("nissin-cupnoodle-miso", "385kcal", "1,926", "248엔"),
            ("nissin-cupnoodle-karamiso", "398kcal", "1,729", "236엔"),
            ("maruchan-akai-kitsune-udon-higashi", "412kcal", "2,279", "248엔"),
            ("maruchan-midori-no-tanuki-soba-higashi", "482kcal", "2,279", "248엔"),
            ("sanyo-cupstar-shoyu", "300kcal", "1,808", "236엔"),
        ]
        for rid, kcal, na, yen in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            check("%s %s·%s·%s" % (rid, kcal, na, yen),
                  "🇯🇵 일본" in t and kcal in f and na in f and yen in t, t[:140].replace("\n", " "))
            if rid == "sanyo-cupstar-shoyu":
                check("컵스타 쇼유 타이머 03:00(설명 '끓는 물에 3분')",
                      page.inner_text("#timerTime") == "03:00", page.inner_text("#timerTime"))
            if rid == "nissin-cupnoodle-miso":
                check("컵누들 미소 기본 타이머 03:00", page.inner_text("#timerTime") == "03:00", page.inner_text("#timerTime"))
            close_detail(page)

        # 장칼국수: 전자레인지 4분 타이머 / 면사랑 유부우동: 봉지 기본 04:00
        open_detail(page, "samlip-haimyeon-jang-kalguksu")
        check("장칼국수 전자레인지 타이머 04:00", page.inner_text("#timerTime") == "04:00", page.inner_text("#timerTime"))
        close_detail(page)
        open_detail(page, "ottogi-mensarang-yubu-udon-2p")
        check("면사랑 유부우동 타이머 04:00", page.inner_text("#timerTime") == "04:00", page.inner_text("#timerTime"))
        close_detail(page)

        # 기존 4종 미보강 재확인(2026-12-22): 여전히 미공개
        t = open_detail(page, "cu-deulkkae-nurungji-sujebi")
        check("CU 들깨누룽지수제비 나트륨 미공개 유지(523kcal)", "523" in t and ("확인되지 않" in t or "미확인" in t), t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "shin-heritage")
        check("신라면 문화유산 한정판 가격 미공개 유지", "40주년" in t and "공개되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "iga-hankki-nurungji-sujebi")
        check("이가 한끼 누룽지수제비 나트륨 미공개 유지(447kcal)", "447" in t and "확인되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "gs25-hyeja-jeontong-udon")
        check("GS25 혜자로운 정통우동 나트륨 미공개 유지(541kcal)", "541" in t and "확인되지 않" in t, t[:120].replace("\n", " "))
        close_detail(page)
        # 농심 삼계탕라면: 2026-12-22 영양정보 공개 반영
        t = open_detail(page, "nongshim-samgyetang")
        f = t.replace(" ", "")
        check("농심 삼계탕라면 121g·500kcal·1,780mg 공개 반영",
              "121g" in f and "500kcal" in f and "1,780" in f and "1,600" in f, t[:160].replace("\n", " "))
        close_detail(page)

        # ---- v42 핵심 기능: 국가별 도장깨기 (새 기록 상태) ----
        ctxt = page.inner_text("#collect")
        check("국가별 도장깨기 초기 상태(0/12개국·안내)",
              "국가별 도장깨기" in ctxt and "0/12개국 완주" in ctxt and "나라별 도장이 쌓여요" in ctxt,
              ctxt.replace("\n", " ")[:200])
        page.locator("#collect .cstamp").scroll_into_view_if_needed()
        page.wait_for_timeout(100)
        page.screenshot(path=os.path.join(SHOTS, "v42_ko_country_stamp_0.png"))

        # 두 번째 컨텍스트: 필리핀(1종) 완주 + 일본 1종 먹어봄 기록을 심고 확인
        ctx2 = browser.new_context(viewport={"width": 1360, "height": 1000})
        page2 = ctx2.new_page()
        errs2 = []
        page2.on("console", lambda m: errs2.append(m.text) if m.type == "error" else None)
        page2.add_init_script("""try{ localStorage.setItem('ramenDex:eaten:v1', JSON.stringify({'luckyme-pancit-canton':1,'nissin-cupnoodle-miso':1})); }catch(e){}""")
        page2.goto(url + "?lang=ko", wait_until="load")
        page2.wait_for_selector("#grid [data-open]")
        page2.wait_for_timeout(300)
        ct2 = page2.inner_text("#collect")
        check("국가별 도장깨기 기록 상태(1/12개국 완주)", "1/12개국 완주" in ct2, ct2.replace("\n", " ")[:200])
        ph_txt = page2.inner_text('#collect .cstamp-chip[data-country="PH"]')
        check("필리핀 칩 완주(done·1/1 ✓·국기·이름)",
              "🇵🇭" in ph_txt and "필리핀" in ph_txt and "1/1" in ph_txt and "✓" in ph_txt
              and "done" in (page2.get_attribute('#collect .cstamp-chip[data-country="PH"]', "class") or ""),
              ph_txt.replace("\n", " "))
        jp_txt = page2.inner_text('#collect .cstamp-chip[data-country="JP"]')
        check("일본 칩 1/38", "🇯🇵" in jp_txt and "1/38" in jp_txt, jp_txt.replace("\n", " "))
        kr_n = page2.locator('#collect .cstamp-chip[data-country="KR"]').count()
        check("한국 칩 없음(먹어본 국내 라면 0)", kr_n == 0 and "🇰🇷" not in ct2, kr_n)
        page2.locator("#collect .cstamp").scroll_into_view_if_needed()
        page2.wait_for_timeout(100)
        page2.screenshot(path=os.path.join(SHOTS, "v42_ko_country_stamp_done.png"))
        # 칩 클릭 → 해당 국가 필터로 바로 이동
        page2.click('#collect .cstamp-chip[data-country="PH"]')
        page2.wait_for_timeout(300)
        rows2 = page2.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("국가 도장 칩 클릭 → 필리핀 필터 1종", rows2 == 1, rows2)
        on_ctry = "on" in (page2.get_attribute('#countryChips [data-country="PH"]', "class") or "")
        on_stamp = "on" in (page2.get_attribute('#collect .cstamp-chip[data-country="PH"]', "class") or "")
        check("칩 클릭 후 국가 칩·도장 칩 on", on_ctry and on_stamp, "%s/%s" % (on_ctry, on_stamp))
        page2.click("#filterReset")
        page2.wait_for_timeout(200)
        check("도장 칩 오류 0", len(errs2) == 0, errs2[:2])
        # 언어 전환 시 국가별 도장깨기 라벨 번역·한글 누출 0 (기록 상태 컨텍스트에서)
        for code, (title, _sum) in CSTAMP_LANG.items():
            page2.click("#langCur")
            page2.wait_for_timeout(100)
            page2.click('#langMenu [data-lang="%s"]' % code)
            page2.wait_for_timeout(400)
            block = page2.inner_text("#collect .cstamp")
            leak = page2.evaluate("""() => { const m = String((document.querySelector('#collect .cstamp')||{}).innerText||'').match(/[\\uac00-\\ud7a3]+/g); return m ? Array.from(new Set(m)).slice(0,5) : []; }""")
            check("%s 국가별 도장깨기 라벨(%s)·한글 누출 0" % (code, title), title in block and len(leak) == 0,
                  "%s | %s" % (block.replace("\n", " ")[:120], leak))
            if code == "en":
                page2.locator("#collect .cstamp").scroll_into_view_if_needed()
                page2.wait_for_timeout(100)
                page2.screenshot(path=os.path.join(SHOTS, "v42_en_country_stamp_done.png"))
        ctx2.close()

        # 신규 12종 이름·UI 7개국어 사전 검사(한글 누출 0) — 페이지 i18n 직접 확인
        dict_chk = page.evaluate("""(ids) => {
            const ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names;
            const langs = ['zh','ja','th','vi','es'], keys = ['cstampTitle','cstampSummary','cstampHint'];
            const missing = [], leak = [];
            const H = /[\\uac00-\\ud7a3]/;
            keys.forEach(k => { if (!ui[k]) missing.push('ui:' + k); else langs.forEach(l => { if (!ui[k][l]) missing.push(k + '.' + l); else if (H.test(ui[k][l])) leak.push(k + '.' + l); }); });
            ids.forEach(id => { if (!nm[id]) missing.push('name:' + id); else langs.forEach(l => { if (!nm[id][l]) missing.push(id + '.' + l); else if (H.test(nm[id][l])) leak.push(id + '.' + l); }); });
            return { missing: missing.slice(0, 8), leak: leak.slice(0, 8) };
        }""", NEW_IDS)
        check("7개국어 사전: 신규 UI 3키·이름 12종 누락 0", len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면에서 신규 라면 상세(국내 1 + 일본 1) 한글 누출 0
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            for rid in ["samlip-haimyeon-jang-kalguksu", "nissin-cupnoodle-karamiso"]:
                open_detail(page, rid)
                leak2 = page.evaluate("""() => {
                    const out = [];
                    const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                    add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#sheetInner .seller-line'); add('#sheetInner .d-flag');
                    return Array.from(new Set(out)).slice(0, 6);
                }""")
                check("%s %s 상세 한글 누출 0" % (code, rid), len(leak2) == 0, leak2)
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
        print("  shots:", os.path.join(SHOTS, "v42_ko_country_stamp_0.png"),
              os.path.join(SHOTS, "v42_ko_country_stamp_done.png"),
              os.path.join(SHOTS, "v42_en_country_stamp_done.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
