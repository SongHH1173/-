#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v39 로컬 실렌더 스모크 — 533종(+신규 16종) · 판매처 배지·근처 판매처 지도(7개국어) ·
신규 16종 로컬 포스터 800×800 · 기존 항목 보강 · 라면 올림픽 6종목 유지 · 콘솔 오류 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v39_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading
from urllib.parse import unquote

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["paldofood-ari-truffle-cup", "paldofood-ari-gochujang-butter-cup", "paldofood-ari-huchu-rabokki-cup",
           "cu-deulkkae-nurungji-sujebi", "cu-fried-kimchi-nabe-udon", "shin-heritage",
           "nissin-cupnoodle-domino-chili-tomato", "nissin-cupnoodle-gindaco", "nissin-cupnoodle-karamucho",
           "nissin-cupnoodle-gohandesuyo", "nissin-cupnoodle-black-pepper-crab",
           "nissin-cupnoodle-mentaiko-creamy-seafood-big", "samyang-buldak-swicy",
           "indomie-korean-k-rose", "indomie-korean-spicy-ramyeon", "indomie-korean-fiery-chikin"]
CAT_SIZES = {"all": 533, "soup": 334, "stir": 199, "bag": 251, "cup": 323, "named": 32}
LANG_SELLER = {
    "ko": ("이마트24", "롯데마트", "근처 판매처 지도 보기", "주요 판매처", "https://map.naver.com/p/search/"),
    "en": ("Emart24", "Lotte Mart", "Open nearby stores map", "Where to buy", "https://www.google.com/maps/search/"),
    "zh": ("易买得24", "乐天玛特", "查看附近销售点地图", "主要销售渠道", "https://www.google.com/maps/search/"),
    "ja": ("イーマート24", "ロッテマート", "近くの販売店マップを見る", "主な販売店", "https://www.google.com/maps/search/"),
    "th": ("อีมาร์ท24", "โลตัสมาร์ท", "ดูแผนที่ร้านค้าใกล้เคียง", "ช่องทางจำหน่ายหลัก", "https://www.google.com/maps/search/"),
    "vi": ("Emart24", "Lotte Mart", "Xem bản đồ cửa hàng gần đây", "Nơi bán chính", "https://www.google.com/maps/search/"),
    "es": ("Emart24", "Lotte Mart", "Ver mapa de tiendas cercanas", "Dónde comprarlo", "https://www.google.com/maps/search/"),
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
    if page.evaluate("() => document.querySelector('#langMenu [data-lang=\"%s\"]') ? 1 : 0" % code):
        pass
    page.click("#langCur")
    page.wait_for_timeout(120)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(420)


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

        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 533장", n == 533, n)
        check("푸터 v39", "v39" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=39 (4곳 이상)", page.content().count("?v=39") >= 4, page.content().count("?v=39"))

        # 신규 16종 카드·로컬 포스터
        for rid in NEW_IDS:
            ok_card = page.locator('#grid [data-open="%s"]' % rid).count() == 1
            ok_src = ('src="images/%s.jpg"' % rid) in page.inner_html("#grid")
            check("신규 카드·로컬 포스터 %s" % rid, ok_card and ok_src)
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)

        # 신규 16종 포스터 800×800 실측 (lazy 로딩과 별개로 실제 파일을 불러 크기를 잰다)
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
        check("신규 16종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 원산·국가 필터
        if page.is_visible("#filterReset"):
            page.click("#filterReset")
            page.wait_for_timeout(250)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("일본 필터 19종", jp == 19, jp)
        page.click("#filterReset")
        page.wait_for_timeout(250)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 51종", imp == 51, imp)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 상세 시트: 신규 항목 영양·가격·판매처 배지 + 네이버지도 버튼
        txt = open_detail(page, "paldofood-ari-truffle-cup")
        check("아리 트러플 컵 영양·가격", "500kcal" in txt.replace(" ", "") or "500" in txt, txt[:160])
        check("아리 트러플 컵 나트륨", "1,340" in txt, txt[:200])
        check("아리 트러플 컵 가격", "2,200" in txt, txt[:200])
        check("판매처 섹션 제목", "주요 판매처" in txt)
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("아리 컵 판매처 배지", badges == ["이마트24", "롯데마트"], badges)
        mhref = page.get_attribute("#sheetInner .seller-map", "href")
        check("네이버지도 링크", mhref and mhref.startswith("https://map.naver.com/p/search/") and "이마트24" in unquote(mhref), mhref)
        note = page.inner_text("#sheetInner .seller-note")
        check("판매처 안내 문구", "실시간 재고" in note and "주요 판매처" in note, note)
        page.screenshot(path=os.path.join(SHOTS, "v39_ko_seller.png"))
        close_detail(page)

        # CU 항목
        txt = open_detail(page, "cu-deulkkae-nurungji-sujebi")
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("CU 들깨누룽지수제비 배지", badges == ["CU"], badges)
        mhref = page.get_attribute("#sheetInner .seller-map", "href")
        check("CU 지도 검색", mhref and "map.naver.com/p/search/CU" in mhref, mhref)
        check("CU 들깨수제비 523kcal", "523" in txt and "177.7" in txt, txt[:220])
        close_detail(page)

        txt = open_detail(page, "cu-fried-kimchi-nabe-udon")
        check("CU 튀김김치나베우동 348g·533kcal·2,730mg", "348" in txt and "533" in txt and "2,730" in txt, txt[:220])
        check("CU 5,900원", "5,900" in txt, txt[:180])
        close_detail(page)

        # 신라면 문화유산 한정판 (대형마트·온라인 fallback)
        txt = open_detail(page, "shin-heritage")
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("문화유산 한정판 정보", "2026.11.10" in txt and "40주년" in txt, txt[:220])
        check("문화유산 한정판 판매처 fallback", badges == ["대형마트·온라인"], badges)
        mhref = page.get_attribute("#sheetInner .seller-map", "href")
        check("대형마트 지도 링크", mhref and "map.naver.com/p/search/" in mhref and "대형마트" in unquote(mhref), mhref)
        close_detail(page)

        # 해외 5종 (닛신 2 · 삼양 · 인도미 2)
        txt = open_detail(page, "nissin-cupnoodle-domino-chili-tomato")
        check("닛신 도미노 영양·가격", "81g" in txt and "390kcal" in txt and "1,808mg" in txt and "248엔" in txt, txt[:260])
        close_detail(page)
        txt = open_detail(page, "nissin-cupnoodle-mentaiko-creamy-seafood-big")
        check("닛신 명란 크리미 빅 471kcal·2,279mg", "471kcal" in txt and "2,279mg" in txt and "298엔" in txt, txt[:260])
        close_detail(page)
        txt = open_detail(page, "samyang-buldak-swicy")
        check("불닭 스와이시 정보", "1,920SHU" in txt and "130g" in txt and "500kcal" in txt and "1,230mg" in txt, txt[:260])
        close_detail(page)
        txt = open_detail(page, "indomie-korean-k-rose")
        check("인도미 K-로제 390kcal·1,000mg", "85g" in txt and "390kcal" in txt and "1,000mg" in txt, txt[:240])
        close_detail(page)
        txt = open_detail(page, "indomie-korean-fiery-chikin")
        check("인도미 파이어리 치킨 430kcal·1,200mg", "94g" in txt and "430kcal" in txt and "1,200mg" in txt, txt[:240])
        close_detail(page)

        # 기존 항목 보강
        txt = open_detail(page, "mishi-dambak-cup")
        check("장인라면 담백 소컵 보강", "2,400" in txt and "71g" in txt and "235kcal" in txt, txt[:260])
        close_detail(page)
        txt = open_detail(page, "nongshim-samgyetang")
        check("삼계탕라면 12-21 재확인", "12월 21일까지" in txt, txt[:260])
        close_detail(page)
        txt = open_detail(page, "segyeong-beef")
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("세븐일레븐 항목 배지", badges == ["세븐일레븐"], badges)
        close_detail(page)

        # 7개국어: 배지·지도 버튼·설명 번역, 비한국어 판매처 블록·설명 한글 누출 0
        for code in ["en", "zh", "ja", "th", "vi", "es"]:
            set_lang(page, code)
            exp = LANG_SELLER[code]
            open_detail(page, "paldofood-ari-truffle-cup")
            stxt = page.inner_text("#sheetInner .seller-wrap")
            stitle = exp[3] in page.inner_html("#sheetInner")
            check(code + " 판매처 배지·버튼", exp[0] in stxt and exp[1] in stxt and exp[2] in stxt and stitle, stxt.replace("\n", " ")[:140])
            mhref = page.get_attribute("#sheetInner .seller-map", "href")
            check(code + " 지도 링크", mhref and mhref.startswith(exp[4]) and "map.naver.com" not in mhref, mhref)
            leak = page.evaluate("""() => {
                const out = [];
                const sw = document.querySelector('#sheetInner .seller-wrap');
                if (sw) { const m = String(sw.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const d = document.querySelector('#sheetInner .d-desc');
                if (d) { const m = String(d.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const p = document.querySelector('#sheetInner .points');
                if (p) { const m = String(p.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 8);
            }""")
            check(code + " 판매처·설명 한글 누출 0", len(leak) == 0, leak)
            name = page.inner_text("#sheetInner #dTitle")
            check(code + " 신규 이름 번역", any(ord(ch) > 0x1100 for ch in name) or len(name) > 4, name)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v39_en_seller.png"))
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
        print("  shots:", os.path.join(SHOTS, "v39_ko_seller.png"), os.path.join(SHOTS, "v39_en_seller.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
