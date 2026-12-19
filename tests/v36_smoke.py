#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v36 로컬 실렌더 스모크 — 504종 · 신규 50종(국내 30 + 해외 20) · 국가 코드·국기·국가 필터 ·
7개국어(이름 504종 전부) · 번역 누출 점검 · 포스터 800×800 실측.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \\
  python3 tests/v36_smoke.py
"""
import functools, http.server, json, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["nongshim-ramyun", "nongshim-ramyun-big", "nongshim-kong-ramyun", "gs25-gonggangchun",
          "seven-yeolpadak-bigcup", "lottemart-yorihada-sogogi", "lottemart-yorihada-bulmat-jjajang",
          "pulmuone-saengmyeon-hot", "pulmuone-saengmyeon-mild", "ottogi-naengmobil", "ottogi-pat-kalguksu",
          "ottogi-yeol-tempura-udon", "ottogi-jin-jjolmyeon", "cupnoodle-kimchi-rice", "cupnoodle-eolkeun-rice",
          "samyang-maptaeng-cheongyang-bigcup", "tanggle-garlic-oil-bigcup", "tanggle-mushroom-cream-bigcup",
          "ottogi-gul-jin-jjamppong-bowl", "ottogi-gul-jjamppong-bowl", "cu-jjanggu-baebulleo",
          "ottogi-bbaekjjajang-bag", "samyang-beef-bigcup", "samyang-bigcup-original", "samyang-matitneun-bigcup",
          "paldo-teumsae-bbalgye-cup", "paldo-sangnamja-garlic-yuk", "samyang-bigcup-samgyetang",
          "samyang-bigcup-maratang", "samyang-kimchi-jjigae-myeon"]
NEW_GL = ["nissin-cupnoodle-original", "nissin-chicken-ramen", "nissin-ufo-yakisoba", "sapporo-ichiban-miso",
          "indomie-rendang", "indomie-ayam-panggang", "mie-sedaap-goreng", "mykuali-white-curry",
          "mykuali-red-tomyum", "prima-laksa", "prima-curry", "maggi-masala", "mama-shrimp-tomyum",
          "haohao-tom-chua-cay", "haohao-fried-noodle", "vifon-beef-rice-noodle", "nissin-donbei-kitsune",
          "marutai-tonkotsu", "tw-weilih-zhajiang", "masterkong-hongshao-beef"]
NEW_IDS = NEW_KR + NEW_GL
COUNTRY_COUNTS = {"KR": 469, "JP": 9, "TH": 5, "ID": 4, "VN": 5, "MY": 2, "SG": 2, "CN": 4, "HK": 2, "TW": 1, "IN": 1}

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
        check("도감 504장", n == 504, n)
        check("푸터 v36", "v36" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=36", page.content().count("?v=36") >= 4, page.content().count("?v=36"))
        check("분포 배지 500종 돌파", "500" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

        # 신규 50종 존재 + 로컬 포스터
        missing = [rid for rid in NEW_IDS if page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length") < 1]
        check("신규 50종 전부 렌더", len(missing) == 0, missing[:5])
        badsrc = []
        for rid in NEW_IDS:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')")
            if src != "images/%s.jpg" % rid:
                badsrc.append((rid, src))
        check("신규 50종 포스터 경로 images/<id>.jpg", len(badsrc) == 0, badsrc[:3])
        ext = page.eval_on_selector_all("#grid img", "els => els.filter(e => /^https?:/.test(e.getAttribute('src') || '')).length")
        check("외부 핫링크 포스터 0", ext == 0, ext)

        # 504장 이미지 실측: 전부 로드(지연 로딩 포함) + 신규 50종은 800×800
        page.evaluate("""async () => {
            const imgs = Array.from(document.querySelectorAll('#grid img'));
            imgs.forEach(im => { im.loading = 'eager'; });
            await Promise.all(imgs.map(im => im.complete ? 1 : new Promise(r => { im.onload = im.onerror = r; })));
        }""")
        page.wait_for_timeout(800)
        dims = page.evaluate("""(ids) => {
            const out = {total: 0, zero: [], newBad: [], oldSmall: 0};
            document.querySelectorAll('#grid img').forEach(im => {
                out.total++;
                const src = im.getAttribute('src');
                if (!im.naturalWidth || !im.naturalHeight) out.zero.push(src);
                else if (im.naturalWidth !== 800 || im.naturalHeight !== 800) {
                    const card = im.closest('[data-open]');
                    const id = card ? card.getAttribute('data-open') : '';
                    if (ids.indexOf(id) >= 0) out.newBad.push([src, im.naturalWidth, im.naturalHeight]);
                    else out.oldSmall++;
                }
            });
            return out;
        }""", NEW_IDS)
        check("도감 이미지 504장 로드", dims["total"] == 504, dims["total"])
        check("도감 이미지 로드 실패 0", len(dims["zero"]) == 0, dims["zero"][:3])
        check("신규 50종 이미지 전부 800×800", len(dims["newBad"]) == 0, dims["newBad"][:3])
        print("  info: 기존 이미지 중 800×800이 아닌 것", dims["oldSmall"], "장(이전 버전부터 있던 원본 크기)")

        # 카드 국가 배지
        html = page.inner_html("#grid")
        for label in ["🇰🇷 한국", "🇯🇵 일본", "🇹🇭 태국", "🇮🇩 인도네시아", "🇻🇳 베트남", "🇲🇾 말레이시아", "🇸🇬 싱가포르", "🇹🇼 대만", "🇨🇳 중국", "🇭🇰 홍콩", "🇮🇳 인도"]:
            check("카드 국가 배지 " + label, label in html)

        # 국가 칩: 개수·필터
        chips = page.inner_text("#countryChips")
        check("국가 칩 라벨 국가", "국가" in page.inner_text("#countryLbl"), page.inner_text("#countryLbl"))
        for code, cnt in COUNTRY_COUNTS.items():
            txt = page.inner_text('#countryChips [data-country="%s"]' % code)
            check("국가 칩 %s=%d" % (code, cnt), str(cnt) in txt, txt.replace("\n", " "))
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(250)
        jp_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("국가 필터 JP 9종", jp_rows == 9, jp_rows)
        jp_html = page.inner_html("#grid")
        check("국가 필터 JP 신라면 제외", 'data-open="shin"' not in jp_html)
        check("국가 필터 JP 닛신 U.F.O 포함", 'data-open="nissin-ufo-yakisoba"' in jp_html)
        page.screenshot(path=os.path.join(SHOTS, "v36_country_jp.png"))
        page.click('#countryChips [data-country="ID"]')
        page.wait_for_timeout(250)
        id_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("국가 필터 ID 4종", id_rows == 4, id_rows)
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("국가 필터 초기화", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 504)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(250)
        imp_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 35종", imp_rows == 35, imp_rows)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 상세 시트: 국가 배지 + 사실 값
        def open_sheet(rid):
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(350)
            txt = page.inner_text("#sheetInner")
            page.click(".d-close")
            page.wait_for_timeout(180)
            return txt

        s = open_sheet("gs25-gonggangchun")
        check("공강춘 945g·3,922kcal", "945" in s and "3,922" in s, s[:80])
        check("공강춘 나트륨 11,189", "11,189" in s)
        check("공강춘 12,300원", "12,300" in s)
        check("공강춘 출시 2023.11.02", "2023.11.02" in s or "2023-11-02" in s)
        check("공강춘 국가 배지 🇰🇷", "🇰🇷 한국" in s)
        s = open_sheet("ottogi-bbaekjjajang-bag")
        check("빽짜장 봉지 1,400원", "1,400" in s)
        check("빽짜장 봉지 140g·570kcal", "140" in s and "570" in s)
        s = open_sheet("nissin-ufo-yakisoba")
        check("U.F.O 555kcal·2,120mg", "555" in s and "2,120" in s and "🇯🇵 일본" in s)
        s = open_sheet("indomie-rendang")
        check("인도미 렌당 420kcal·🇮🇩", "420" in s and "🇮🇩 인도네시아" in s)
        s = open_sheet("vifon-beef-rice-noodle")
        check("Vifon 275kcal·🇻🇳", "275" in s and "🇻🇳 베트남" in s)
        s = open_sheet("marutai-tonkotsu")
        check("마루타이 352kcal·1,808mg·🇯🇵", "352" in s and "1,808" in s and "🇯🇵 일본" in s)
        s = open_sheet("pulmuone-saengmyeon-hot")
        check("생면 멸치쌀국수 얼큰 340kcal·1,610mg", "340" in s and "1,610" in s)

        # 7개국어: 국가 라벨·분포 배지 + 비한국어 화면 한글 누출 없는지(헤더·필터·카드·푸터)
        lang_expect = {
            "ko": ("국가", "500종 돌파", "한국"),
            "en": ("Country", "Past 500", "Korea"),
            "zh": ("国家", "突破500种", "韩国"),
            "ja": ("国・地域", "500種突破", "韓国"),
            "th": ("ประเทศ", "เกิน 500 ชนิด", "เกาหลีใต้"),
            "vi": ("Quốc gia", "Vượt 500 loại", "Hàn Quốc"),
            "es": ("País", "Más de 500", "Corea del Sur"),
        }
        hangul_expect_ok = set()
        for code, (lbl, badge, kr) in lang_expect.items():
            if code != "ko":
                page.click("#langCur")
                page.wait_for_timeout(150)
                page.click('#langMenu [data-lang="%s"]' % code)
                page.wait_for_timeout(450)
            check(code + " 국가 라벨", lbl in page.inner_text("#countryLbl"), page.inner_text("#countryLbl"))
            check(code + " 분포 배지", badge in page.inner_text("#distBadge"), page.inner_text("#distBadge"))
            chip = page.inner_text('#countryChips [data-country="KR"]')
            check(code + " 칩 한국 이름", kr in chip, chip.replace("\n", " "))
            card = page.inner_text('[data-open="nissin-ufo-yakisoba"]') if page.query_selector('[data-open="nissin-ufo-yakisoba"]') else ""
            if code != "ko":
                # 카드·헤더·푸터·필터 줄에서 한글 누출 점검
                leak = page.evaluate("""() => {
                    const out = [];
                    const els = document.querySelectorAll('#grid [data-open], .topbar, #footNote, .filters, .brandrow-lbl, .dist-card, #distBadge, #collect');
                    els.forEach(el => {
                        const s = String(el.innerText || '');
                        const m = s.match(/[\\uac00-\\ud7a3]+/g);
                        if (m) out.push(...m);
                    });
                    return Array.from(new Set(out)).slice(0, 12);
                }""")
                check(code + " 화면 한글 누출 0", len(leak) == 0, leak)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v36_country_en.png"))
        page.click("#langCur")
        page.wait_for_timeout(150)
        page.click('#langMenu [data-lang="ko"]')
        page.wait_for_timeout(400)

        broken = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) out.push(im.getAttribute('src')); });
            return out;
        }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        page.screenshot(path=os.path.join(SHOTS, "v36_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v36_local.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
