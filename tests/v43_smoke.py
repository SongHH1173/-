#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v43 로컬 실렌더 스모크 — 579종(+신규 12종: 국내 6 + 일본 6) · 내 수집 통계 요약(7개국어) ·
신규 12종 800×800 로컬 포스터 · 미보강 4종 재확인 · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v43_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["baekje-myeolchi-rice-noodle", "baekje-pagomtang-rice-noodle",
           "samyang-buldak-bokkeumtang-bigcup", "nongshim-shin-black-bigbowl",
           "samyang-ramyun-small-cup", "ottogi-yeol-bigcup",
           "sanyo-kuzefuku-wafu-curry-udon", "acecook-fm-peperon-tamago-mazesoba",
           "acecook-fm-tantan-mazesoba", "seven-onion-gratin-noodle",
           "myojo-shinasobaya-kake-shoyu-ramen", "myojo-charumera-shoten-taidashi-shoyu"]
CAT_SIZES = {"all": 579, "soup": 376, "stir": 203, "bag": 253, "cup": 367, "named": 32}
STATS_LANG = {
    "en": ("My collection stats", "My stats", "Ramen tried", "Copy stats as text"),
    "zh": ("我的收集统计", "收集统计", "吃过的拉面", "复制统计文本"),
    "ja": ("マイ収集統計", "収集統計", "食べたラーメン", "統計テキストをコピー"),
    "th": ("สถิติสะสมของฉัน", "สถิติสะสม", "บะหมี่ที่เคยกิน", "คัดลอกข้อความสถิติ"),
    "vi": ("Thống kê bộ sưu tập", "Thống kê", "Mì đã ăn", "Sao chép thống kê"),
    "es": ("Mis estadísticas", "Estadísticas", "Ramen probados", "Copiar estadísticas"),
}
UI_KEYS = ["statsBtn", "statsTitle", "statsSub", "statsEaten", "statsFav", "statsBrandDone", "statsCountryDone",
           "statsTopCat", "statsTopForm", "statsAvgHeat", "statsAvgKcal", "statsRecent", "statsNone", "statsNeed",
           "statsCopy", "statsCopied", "statsCopyFail", "statsShareHead", "statsBrandLine", "statsCountryLine"]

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
        check("도감 579장", n == 579, n)
        check("푸터 v43", "v43" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=43 (4곳 이상)", page.content().count("?v=43") >= 4, page.content().count("?v=43"))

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
        check("일본 필터 44종", jp == 44, jp)
        page.click("#filterReset")
        page.wait_for_timeout(220)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 76종", imp == 76, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 신규 국내 6종: 영양·가격·국가
        kr_checks = [
            ("baekje-myeolchi-rice-noodle", ["320kcal", "1,870", "1,590", "백제"]),
            ("baekje-pagomtang-rice-noodle", ["335kcal", "1,600", "1,590"]),
            ("samyang-buldak-bokkeumtang-bigcup", ["465kcal", "1,500", "1,550", "2023.05"]),
            ("nongshim-shin-black-bigbowl", ["445kcal", "1,530", "1,680", "2011년"]),
            ("samyang-ramyun-small-cup", ["295kcal", "1,160", "780"]),
            ("ottogi-yeol-bigcup", ["460kcal", "1,520", "1,300"]),
        ]
        for rid, needles in kr_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = all(nd in f for nd in needles) and ("🇰🇷 한국" in t)
            check("%s 국내 상세(%s)" % (rid, "·".join(needles)), ok, t[:150].replace("\n", " "))
            close_detail(page)

        # 신규 일본 6종: 국가 배지·영양·엔화 가격
        jp_checks = [
            ("sanyo-kuzefuku-wafu-curry-udon", "281kcal", "1,651", "248엔"),
            ("acecook-fm-peperon-tamago-mazesoba", "443kcal", "1,415", "278엔"),
            ("acecook-fm-tantan-mazesoba", "424kcal", "1,808", "278엔"),
            ("seven-onion-gratin-noodle", "288kcal", "1,651", "181엔"),
            ("myojo-shinasobaya-kake-shoyu-ramen", "405kcal", "2,515", "288엔"),
            ("myojo-charumera-shoten-taidashi-shoyu", "291kcal", "1,493", "252엔"),
        ]
        for rid, kcal, na, yen in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            check("%s %s·%s·%s" % (rid, kcal, na, yen),
                  "🇯🇵 일본" in t and kcal in f and na in f and yen in t, t[:140].replace("\n", " "))
            close_detail(page)

        # 타이머 유지: 지나소바야 5분 / 페페론 4분 / 久世福 카레우동 3분
        for rid, tm in [("myojo-shinasobaya-kake-shoyu-ramen", "05:00"),
                        ("acecook-fm-peperon-tamago-mazesoba", "04:00"),
                        ("sanyo-kuzefuku-wafu-curry-udon", "03:00")]:
            open_detail(page, rid)
            check("%s 타이머 %s" % (rid, tm), page.inner_text("#timerTime") == tm, page.inner_text("#timerTime"))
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

        # ---- v43 핵심 기능: 내 수집 통계 요약 (초기 상태) ----
        ctxt = page.inner_text("#collect")
        check("수집 통계 버튼 표시", "수집 통계" in ctxt, ctxt.replace("\n", " ")[:120])
        page.locator("#collect").scroll_into_view_if_needed()
        page.click('#collect [data-stats="1"]')
        page.wait_for_timeout(250)
        check("수집 통계 모달 열림", page.locator("#statsModal.open").count() == 1)
        mt = page.inner_text("#statsModal")
        check("초기 상태: 0/579종·안내 문구",
              "내 수집 통계" in mt and "0/579종 먹어봄 · 0%" in mt and "먹어봤어요(✓)를 표시하면 통계가 쌓여요" in mt,
              mt.replace("\n", " ")[:160])
        page.screenshot(path=os.path.join(SHOTS, "v43_ko_stats_empty.png"))
        page.click("#statsModal [data-statsclose]")
        page.wait_for_timeout(150)

        # ---- 두 번째 컨텍스트: 기록 상태에서 통계 모달·복사·최근 본 칩 ----
        ctx2 = browser.new_context(viewport={"width": 1360, "height": 1000},
                                   permissions=["clipboard-read", "clipboard-write"])
        page2 = ctx2.new_page()
        errs2 = []
        page2.on("console", lambda m: errs2.append(m.text) if m.type == "error" else None)
        page2.add_init_script("""try{
          localStorage.setItem('ramenDex:eaten:v1', JSON.stringify({'baekje-myeolchi-rice-noodle':1,'nissin-cupnoodle-miso':1,'luckyme-pancit-canton':1}));
          localStorage.setItem('ramenDex:fav:v1', JSON.stringify({'shin':1,'jin-spicy':1}));
        }catch(e){}""")
        page2.goto(url + "?lang=ko", wait_until="load")
        page2.wait_for_selector("#grid [data-open]")
        page2.wait_for_timeout(300)
        # 최근 본 라면 하나 만들기
        open_detail(page2, "sanyo-kuzefuku-wafu-curry-udon")
        close_detail(page2)
        page2.locator("#collect").scroll_into_view_if_needed()
        page2.click('#collect [data-stats="1"]')
        page2.wait_for_timeout(250)
        mt2 = page2.inner_text("#statsModal")
        f2 = mt2.replace(" ", "")
        check("기록 상태: 3/579종·1%·찜 2", "3/579종 먹어봄 · 1%" in mt2 and "찜한 라면\n2" in mt2, mt2.replace("\n", " ")[:220])
        check("기록 상태: 완주 제조사 1/53·완주 나라 1/12",
              "완주한 제조사\n1/53" in mt2 and "완주한 나라\n1/12" in mt2, mt2.replace("\n", " ")[:260])
        check("기록 상태: 가장 많이 먹은 분류 국물·형태 컵",
              "가장 많이 먹은 분류\n국물 2" in mt2 and "가장 많이 먹은 형태\n컵" in mt2, mt2.replace("\n", " ")[:300])
        check("기록 상태: 평균 맵기·평균 열량 표시", "평균 맵기" in mt2 and "/5" in mt2 and "kcal" in mt2, mt2.replace("\n", " ")[-180:])
        check("최근 본 라면 칩 표시", "최근 본 라면" in mt2 and "구제후쿠상점" in mt2, mt2.replace("\n", " ")[-180:])
        ta_val = page2.eval_on_selector("#statsShare", "e => e.value")
        check("공유 텍스트: 헤더·먹어본·제조사/국가·분류·최근 기록",
              "🍜 내 라면 수집 통계" in ta_val and "3/579종 먹어봄 · 1%" in ta_val and "제조사 완주 1/53" in ta_val
              and "국가 완주 1/12" in ta_val and "가장 많이 먹은 분류: 국물" in ta_val and "최근 본 라면:" in ta_val,
              ta_val.replace("\n", " | ")[:260])
        page2.screenshot(path=os.path.join(SHOTS, "v43_ko_stats_record.png"))
        # 복사 버튼 → 클립보드·토스트
        page2.click("#statsModal [data-statscopy]")
        page2.wait_for_timeout(250)
        clip = page2.evaluate("() => navigator.clipboard.readText()")
        check("통계 텍스트 복사: 클립보드 내용", "🍜 내 라면 수집 통계" in clip and "3/579종 먹어봄" in clip, clip[:120])
        check("통계 텍스트 복사: 토스트·메시지", "수집 통계를 복사했어요" in page2.inner_text("#toast"), page2.inner_text("#toast"))
        # 최근 본 라면 칩 → 상세 열림
        page2.click("#statsModal [data-statsrec]")
        page2.wait_for_timeout(250)
        check("최근 본 칩 클릭 → 상세 열림",
              "구제후쿠상점" in page2.inner_text("#sheetInner #dTitle") and page2.locator("#statsModal.open").count() == 0,
              page2.inner_text("#sheetInner #dTitle"))
        close_detail(page2)
        # 6개 언어: 모달 라벨 번역·한글 누출 0
        for code, (title, btn, eaten, copy) in STATS_LANG.items():
            set_lang(page2, code)
            ctxt_l = page2.inner_text("#collect")
            page2.click('#collect [data-stats="1"]')
            page2.wait_for_timeout(250)
            mt_l = page2.inner_text("#statsModal")
            leak = page2.evaluate("""() => {
                const el = document.querySelector('#statsModal');
                const m = String(el ? el.innerText : '').match(/[\\uac00-\\ud7a3]+/g);
                return m ? Array.from(new Set(m)).slice(0, 5) : [];
            }""")
            ok = title in mt_l and eaten in mt_l and copy in mt_l and btn in ctxt_l and len(leak) == 0
            check("%s 수집 통계 라벨·한글 누출 0" % code, ok,
                  "%s | %s" % (mt_l.replace("\n", " ")[:110], leak))
            if code == "en":
                page2.screenshot(path=os.path.join(SHOTS, "v43_en_stats_record.png"))
            page2.click("#statsModal [data-statsclose]")
            page2.wait_for_timeout(100)
            if code in ("en", "ja"):
                rid = "baekje-myeolchi-rice-noodle" if code == "en" else "seven-onion-gratin-noodle"
                open_detail(page2, rid)
                lk = page2.evaluate("""() => {
                    const out = [];
                    const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                    add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points');
                    return Array.from(new Set(out)).slice(0, 6);
                }""")
                check("%s %s 상세 한글 누출 0" % (code, rid), len(lk) == 0, lk)
                close_detail(page2)
        set_lang(page2, "ko")
        check("수집 통계 기록 상태 오류 0", len(errs2) == 0, errs2[:2])
        ctx2.close()

        # 7개국어 사전 검사(UI 20키·이름 12종) — 한글 누출 0
        dict_chk = page.evaluate("""(arg) => {
            const ids = arg.ids, keys = arg.keys;
            const ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names;
            const langs = ['zh','ja','th','vi','es'], H = /[\\uac00-\\ud7a3]/;
            const missing = [], leak = [];
            keys.forEach(k => { if (!ui[k]) missing.push('ui:' + k); else langs.forEach(l => { if (!ui[k][l]) missing.push(k + '.' + l); else if (H.test(ui[k][l])) leak.push(k + '.' + l); }); });
            ids.forEach(id => { if (!nm[id]) missing.push('name:' + id); else langs.forEach(l => { if (!nm[id][l]) missing.push(id + '.' + l); else if (H.test(nm[id][l])) leak.push(id + '.' + l); }); });
            return { missing: missing.slice(0, 8), leak: leak.slice(0, 8) };
        }""", {"ids": NEW_IDS, "keys": UI_KEYS})
        check("7개국어 사전: 신규 UI 20키·이름 12종 누락 0", len(dict_chk["missing"]) == 0, dict_chk["missing"])
        check("7개국어 사전: 한글 누출 0", len(dict_chk["leak"]) == 0, dict_chk["leak"])

        # 비한국어 화면에서 신규 상세(국내 1 + 일본 1) 한글 누출 0
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            for rid in ["baekje-myeolchi-rice-noodle", "seven-onion-gratin-noodle"]:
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
        print("  shots:", os.path.join(SHOTS, "v43_ko_stats_empty.png"),
              os.path.join(SHOTS, "v43_ko_stats_record.png"),
              os.path.join(SHOTS, "v43_en_stats_record.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
