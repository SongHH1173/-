#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v40 로컬 실렌더 스모크 — 543종(+신규 10종) · 2종 비교 확장(원산지·주요 판매처·조리 방식·결과 복사, 7개국어) ·
신규 10종 800×800 로컬 포스터 · 기존 2종 재확인 날짜 · 라면 올림픽 6종목 유지 · 콘솔 오류 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v40_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading
from urllib.parse import unquote

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["hanil-pocha-bajirak-kalguksu", "hanil-mala-flat-noodle-bokki", "iga-hankki-nurungji-sujebi",
           "gs25-hyeja-jeontong-udon", "gs25-real-deep-kalguksu", "seven-jp-chiikawa-haidoku-ramen",
           "nissin-saikyo-donbei-kamodashi-soba", "nissin-sapporo-ichimaru-ginger-miso",
           "nissin-cupnoodle-winter-milk-seafood", "samyang-buldak-truffle"]
CAT_SIZES = {"all": 543, "soup": 342, "stir": 201, "bag": 252, "cup": 332, "named": 32}
CMP_LANG = {
    "ko": ("원산지", "주요 판매처", "조리 방식", "비교 결과 복사"),
    "en": ("Origin", "Retailers", "How to cook", "Copy comparison"),
    "zh": ("产地", "主要销售渠道", "食用方法", "复制比较结果"),
    "ja": ("原産地", "主な販売店", "調理方法", "比較結果をコピー"),
    "th": ("แหล่งผลิต", "ช่องทางจำหน่ายหลัก", "วิธีปรุง", "คัดลอกผลเปรียบเทียบ"),
    "vi": ("Xuất xứ", "Nơi bán chính", "Cách chế biến", "Sao chép kết quả so sánh"),
    "es": ("Origen", "Dónde comprarlo", "Modo de preparación", "Copiar comparación"),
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
    page.wait_for_timeout(220)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(120)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(450)


def open_cmp(page):
    page.wait_for_selector("#cmpTray [data-cmpopen]")
    page.click("#cmpTray [data-cmpopen]")
    page.wait_for_selector("#cmpModal.open .cmp-table")
    page.wait_for_timeout(150)


def close_cmp(page):
    page.click("#cmpModal [data-cmpclose]")
    page.wait_for_timeout(150)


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
        check("도감 543장", n == 543, n)
        check("푸터 v40", "v40" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=40 (4곳 이상)", page.content().count("?v=40") >= 4, page.content().count("?v=40"))

        # 신규 10종 카드·로컬 포스터
        grid_html = page.inner_html("#grid")
        for rid in NEW_IDS:
            ok_card = page.locator('#grid [data-open="%s"]' % rid).count() == 1
            ok_src = ('src="images/%s.jpg"' % rid) in grid_html
            check("신규 카드·로컬 포스터 %s" % rid, ok_card and ok_src)
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)

        # 신규 10종 포스터 800×800 실측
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
        check("신규 10종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가·원산 필터
        if page.is_visible("#filterReset"):
            page.click("#filterReset")
            page.wait_for_timeout(250)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("일본 필터 23종", jp == 23, jp)
        page.click("#filterReset")
        page.wait_for_timeout(250)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 55종", imp == 55, imp)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 신규 국내 5종: 영양·가격·판매처 배지·지도
        txt = open_detail(page, "hanil-pocha-bajirak-kalguksu")
        check("한일 포차바지락칼국수 365kcal·2,200mg", "365kcal" in txt.replace(" ", "") and "2,200" in txt, txt[:200])
        check("한일 포차바지락칼국수 5,500원", "5,500" in txt, txt[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("한일 포차 CU 배지", badges == ["CU"], badges)
        mhref = page.get_attribute("#sheetInner .seller-map", "href")
        check("CU 네이버지도 링크", mhref and "map.naver.com/p/search/CU" in mhref, mhref)
        close_detail(page)

        txt = open_detail(page, "hanil-mala-flat-noodle-bokki")
        check("한일 마라납작면볶이 530kcal·2,211mg", "530kcal" in txt.replace(" ", "") and "2,211" in txt, txt[:200])
        check("한일 마라납작면볶이 5,500원·CU", "5,500" in txt, txt[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("한일 마라 CU 배지", badges == ["CU"], badges)
        close_detail(page)

        txt = open_detail(page, "iga-hankki-nurungji-sujebi")
        check("이가 누룽지수제비 447kcal·나트륨 미확인", "447kcal" in txt.replace(" ", "") and "확인되지 않았다" in txt, txt[:220])
        check("이가 누룽지수제비 전자레인지 태그", "전자레인지" in page.inner_text("#sheetInner"), page.inner_text("#sheetInner")[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("이가 누룽지 CU 배지", badges == ["CU"], badges)
        close_detail(page)

        txt = open_detail(page, "gs25-hyeja-jeontong-udon")
        check("GS25 혜자 정통우동 541kcal·3,900원", "541kcal" in txt.replace(" ", "") and "3,900" in txt, txt[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("GS25 혜자 우동 GS25 배지", badges == ["GS25"], badges)
        mhref = page.get_attribute("#sheetInner .seller-map", "href")
        check("GS25 네이버지도 링크", mhref and "map.naver.com/p/search/GS25" in mhref, mhref)
        close_detail(page)

        txt = open_detail(page, "gs25-real-deep-kalguksu")
        check("리얼프라이스 칼국수 342kcal·1,780mg", "342kcal" in txt.replace(" ", "") and "1,780" in txt, txt[:200])
        check("리얼프라이스 칼국수 2,900원·전자레인지 3분", "2,900" in txt and "전자레인지 3분" in page.inner_text("#sheetInner"), txt[:220])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("리얼프라이스 칼국수 GS25 배지", badges == ["GS25"], badges)
        close_detail(page)

        # 신규 해외·수출 5종
        txt = open_detail(page, "seven-jp-chiikawa-haidoku-ramen")
        check("세븐일레븐 재팬 배덕 라멘 🇯🇵·431kcal·1,847mg·460엔", "🇯🇵 일본" in txt and "431kcal" in txt.replace(" ", "") and "1,847" in txt and "460엔" in txt, txt[:260])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("배덕 라멘 세븐일레븐 배지", badges == ["세븐일레븐"], badges)
        close_detail(page)

        txt = open_detail(page, "nissin-saikyo-donbei-kamodashi-soba")
        check("닛신 최강 돈베이 카모다시 423kcal·2,122mg·309엔", "🇯🇵 일본" in txt and "423kcal" in txt.replace(" ", "") and "2,122" in txt and "309엔" in txt, txt[:260])
        close_detail(page)

        txt = open_detail(page, "nissin-sapporo-ichimaru-ginger-miso")
        check("닛신 이치마루 쇼가미소 383kcal·2,201mg·308엔", "🇯🇵 일본" in txt and "383kcal" in txt.replace(" ", "") and "2,201" in txt and "308엔" in txt, txt[:260])
        close_detail(page)

        txt = open_detail(page, "nissin-cupnoodle-winter-milk-seafood")
        check("닛신 컵누들 겨울 밀크 씨푸드 393kcal·1,493mg·248엔", "🇯🇵 일본" in txt and "393kcal" in txt.replace(" ", "") and "1,493" in txt and "248엔" in txt, txt[:260])
        close_detail(page)

        txt = open_detail(page, "samyang-buldak-truffle")
        check("삼양 불닭 트러플 🇰🇷·520kcal·1,490mg·7.48달러", "🇰🇷 한국" in txt and "520kcal" in txt.replace(" ", "") and "1,490" in txt and "7.48달러" in txt, txt[:260])
        close_detail(page)

        # 기존 2종 재확인 날짜 보강 확인
        txt = open_detail(page, "cu-deulkkae-nurungji-sujebi")
        check("CU 들깨누룽지수제비 12-21 재확인", "12월 21일까지" in txt and "523" in txt, txt[:220])
        close_detail(page)
        txt = open_detail(page, "shin-heritage")
        check("신라면 문화유산 한정판 12-21 재확인", "12월 21일까지" in txt and "40주년" in txt, txt[:220])
        close_detail(page)

        # ---- v40 핵심 기능: 2종 비교 확장 ----
        page.evaluate("""() => { const c = document.querySelector('#grid [data-cmp="shin"]'); if (c) c.click(); }""")
        page.wait_for_timeout(200)
        page.evaluate("""() => { const c = document.querySelector('#grid [data-cmp="hanil-pocha-bajirak-kalguksu"]'); if (c) c.click(); }""")
        page.wait_for_timeout(300)
        tray_txt = page.inner_text("#cmpTray")
        check("비교 트레이 2/2", "2/2" in tray_txt, tray_txt.replace("\n", " ")[:100])
        open_cmp(page)
        card = page.inner_text("#cmpModal .cmp-card")
        check("비교 모달 열림", page.is_visible("#cmpModal.open .cmp-table"))
        check("비교 원산지 행", "원산지" in card and "🇰🇷 한국" in card, card[:200])
        check("비교 주요 판매처 행 (대형마트·온라인 | CU)", "주요 판매처" in card and "대형마트·온라인" in card and "CU" in card, card[:260])
        check("비교 조리 방식 행", "조리 방식" in card and "봉지 · 끓는 물에 조리" in card and "컵 · 뜨거운 물 3~5분" in card, card[:300])
        check("비교 복사 버튼", page.locator("#cmpModal [data-cmpcopy]").count() == 1 and "비교 결과 복사" in page.inner_text("#cmpModal [data-cmpcopy]"))
        page.screenshot(path=os.path.join(SHOTS, "v40_ko_compare.png"))
        page.click("#cmpModal [data-cmpcopy]")
        page.wait_for_timeout(350)
        toast = page.inner_text("#toast")
        check("비교 복사 토스트", "복사" in toast, toast)
        clip = page.evaluate("() => navigator.clipboard.readText()")
        check("클립보드 비교 텍스트", ("2종 비교" in clip) and ("원산지:" in clip) and ("주요 판매처:" in clip) and ("조리 방식:" in clip) and ("| CU" in clip) and ("우세 항목" in clip), clip[:260].replace("\n", " / "))
        close_cmp(page)

        # 7개국어 비교 모달: 라벨 번역 + 한글 누출 0 + 복사 버튼 라벨
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            open_cmp(page)
            labels = CMP_LANG[code]
            ctext = page.inner_text("#cmpModal .cmp-card")
            check(code + " 비교 행·복사 버튼 번역", all(x in ctext for x in labels[:3]) and labels[3] in page.inner_text("#cmpModal [data-cmpcopy]"),
                  ctext.replace("\n", " ")[:160])
            leak = page.evaluate("""() => { const m = String(document.querySelector('#cmpModal .cmp-card').innerText || '').match(/[\\uac00-\\ud7a3]+/g); return m ? Array.from(new Set(m)).slice(0, 6) : []; }""")
            check(code + " 비교 모달 한글 누출 0", len(leak) == 0, leak)
            if code == "en":
                page.click("#cmpModal [data-cmpcopy]")
                page.wait_for_timeout(300)
                eclip = page.evaluate("() => navigator.clipboard.readText()")
                check("영어 비교 복사 텍스트", ("Origin:" in eclip) and ("Retailers:" in eclip) and ("How to cook:" in eclip) and not any('\uac00' <= ch <= '\ud7a3' for ch in eclip), eclip[:200].replace("\n", " / "))
                page.screenshot(path=os.path.join(SHOTS, "v40_en_compare.png"))
            close_cmp(page)
        set_lang(page, "ko")
        page.click("#cmpTray [data-cmpclear]")
        page.wait_for_timeout(200)

        # 신규 항목 중 하나를 비한국어 6개 언어로 열어 설명·포인트 한글 누출 0
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            open_detail(page, "samyang-buldak-truffle")
            leak = page.evaluate("""() => {
                const out = [];
                const d = document.querySelector('#sheetInner .d-desc');
                if (d) { const m = String(d.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const p = document.querySelector('#sheetInner .points');
                if (p) { const m = String(p.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const t = document.querySelector('#sheetInner #dTitle');
                if (t) { const m = String(t.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check(code + " 불닭 트러플 상세 한글 누출 0", len(leak) == 0, leak)
            close_detail(page)
        set_lang(page, "ko")

        # 라면 올림픽 6종목 구조 유지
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
        print("  shots:", os.path.join(SHOTS, "v40_ko_compare.png"), os.path.join(SHOTS, "v40_en_compare.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
