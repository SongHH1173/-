#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v37 로컬 실렌더 스모크 — 517종 · 신규 13종(국내 6 + 해외 7) · 필리핀(PH) 국가 추가 ·
상세 시트 이전/다음 라면 이동(버튼·방향키) · 최근 본 맛 맞춤 추천 · 7개국어 · 포스터 800×800.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \\
  python3 tests/v37_smoke.py
"""
import functools, http.server, json, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["chilgab-buldak-jjolmyeon-cup", "hanil-katsu-cold-soba-cup", "hanil-kimchi-bokkeum-udon-cup",
           "yeokjeon-kimchi-udon-cup", "emart24-golbaengi-bibimyeon", "emart24-gochujang-jeyuk-bokkeum-myeon",
           "nissin-raoh-shoyu", "sapporo-ichiban-shio", "nissin-cupnoodle-curry", "peyoung-sauce-yakisoba",
           "masterkong-laotan-beef", "unipresident-rouzao-bowl", "luckyme-pancit-canton"]
COUNTRY_COUNTS = {"KR": 475, "JP": 13, "TH": 5, "ID": 4, "VN": 5, "MY": 2, "SG": 2, "CN": 5, "HK": 2, "TW": 2, "IN": 1, "PH": 1}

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
        check("도감 517장", n == 517, n)
        check("푸터 v37", "v37" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=37", page.content().count("?v=37") >= 4, page.content().count("?v=37"))
        check("분포 배지 500종 돌파", "500" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

        # 신규 13종 존재 + 로컬 포스터
        missing = [rid for rid in NEW_IDS if page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length") < 1]
        check("신규 13종 전부 렌더", len(missing) == 0, missing[:5])
        badsrc = []
        for rid in NEW_IDS:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')")
            if src != "images/%s.jpg" % rid:
                badsrc.append((rid, src))
        check("신규 13종 포스터 경로 images/<id>.jpg", len(badsrc) == 0, badsrc[:3])
        ext = page.eval_on_selector_all("#grid img", "els => els.filter(e => /^https?:/.test(e.getAttribute('src') || '')).length")
        check("외부 핫링크 포스터 0", ext == 0, ext)

        # 517장 이미지 실측: 전부 로드 + 신규 13종은 800×800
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
        check("도감 이미지 517장 로드", dims["total"] == 517, dims["total"])
        check("도감 이미지 로드 실패 0", len(dims["zero"]) == 0, dims["zero"][:3])
        check("신규 13종 이미지 전부 800×800", len(dims["newBad"]) == 0, dims["newBad"][:3])
        print("  info: 기존 이미지 중 800×800이 아닌 것", dims["oldSmall"], "장(이전 버전부터 있던 원본 크기)")

        # 카드 국가 배지
        html = page.inner_html("#grid")
        for label in ["🇰🇷 한국", "🇯🇵 일본", "🇹🇭 태국", "🇮🇩 인도네시아", "🇻🇳 베트남", "🇲🇾 말레이시아", "🇸🇬 싱가포르", "🇹🇼 대만", "🇨🇳 중국", "🇭🇰 홍콩", "🇮🇳 인도", "🇵🇭 필리핀"]:
            check("카드 국가 배지 " + label, label in html)

        # 국가 칩: 개수·필터
        check("국가 칩 라벨 국가", "국가" in page.inner_text("#countryLbl"), page.inner_text("#countryLbl"))
        for code, cnt in COUNTRY_COUNTS.items():
            txt = page.inner_text('#countryChips [data-country="%s"]' % code)
            check("국가 칩 %s=%d" % (code, cnt), str(cnt) in txt, txt.replace("\n", " "))
        page.click('#countryChips [data-country="PH"]')
        page.wait_for_timeout(250)
        ph_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("국가 필터 PH 1종", ph_rows == 1, ph_rows)
        check("국가 필터 PH 럭키미 포함", 'data-open="luckyme-pancit-canton"' in page.inner_html("#grid"))
        page.click("#filterReset")
        page.wait_for_timeout(200)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(250)
        jp_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("국가 필터 JP 13종", jp_rows == 13, jp_rows)
        jp_html = page.inner_html("#grid")
        check("국가 필터 JP 신라면 제외", 'data-open="shin"' not in jp_html)
        check("국가 필터 JP 페영 포함", 'data-open="peyoung-sauce-yakisoba"' in jp_html)
        page.screenshot(path=os.path.join(SHOTS, "v37_country_jp.png"))
        page.click("#filterReset")
        page.wait_for_timeout(250)
        check("국가 필터 초기화", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 517)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(250)
        imp_rows = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 42종", imp_rows == 42, imp_rows)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 상세 시트: 신규 항목 + 보강 항목 사실 값
        def open_sheet(rid):
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(350)
            txt = page.inner_text("#sheetInner")
            page.click(".d-close")
            page.wait_for_timeout(180)
            return txt

        s = open_sheet("nissin-raoh-shoyu")
        check("라왕 간장 113g·430kcal·2,320mg·🇯🇵", "113" in s and "430" in s and "2,320" in s and "🇯🇵 일본" in s)
        s = open_sheet("luckyme-pancit-canton")
        check("럭키미 271kcal·779mg·🇵🇭", "271" in s and "779" in s and "🇵🇭 필리핀" in s)
        s = open_sheet("yeokjeon-kimchi-udon-cup")
        check("역전우동 김치우동 370kcal·전자레인지 2분", "370" in s and "전자레인지" in s and "2분" in s)
        s = open_sheet("emart24-gochujang-jeyuk-bokkeum-myeon")
        check("고추장제육볶음면 379g·791kcal·5,200원", "379" in s and "791" in s and "5,200" in s)
        s = open_sheet("segyeong-beef")
        check("시경픽 육개장칼면 보강 123g·545kcal·1,840mg", "123" in s and "545" in s and "1,840" in s)
        s = open_sheet("nongshim-samgyetang")
        check("삼계탕라면 영양정보 미공개 유지(12월 20일)", "20일" in s and "1,600" in s)

        # 신규 기능 1: 상세 시트 이전/다음 라면 이동 (버튼 + 방향키)
        page.click('#grid [data-open="nissin-raoh-shoyu"]')
        page.wait_for_timeout(320)
        pos1 = page.inner_text(".d-navpos")
        t1 = page.inner_text("#dTitle")
        check("상세 시트 위치 표시", re.match(r"^\d+ / 517$", pos1.strip()) is not None, pos1)
        page.click('[data-nav="1"]')
        page.wait_for_timeout(280)
        pos2 = page.inner_text(".d-navpos")
        t2 = page.inner_text("#dTitle")
        check("다음 라면 버튼 이동", pos2 != pos1 and t2 != t1, "%s %s -> %s %s" % (pos1, t1, pos2, t2))
        page.keyboard.press("ArrowLeft")
        page.wait_for_timeout(280)
        t3 = page.inner_text("#dTitle")
        check("왼쪽 방향키 이전 라면 복귀", t3 == t1, "%s vs %s" % (t3, t1))
        page.keyboard.press("ArrowRight")
        page.wait_for_timeout(280)
        check("오른쪽 방향키 다음 라면", page.inner_text("#dTitle") == t2)
        # 필터 결과 안에서도 이동하는지: JP 필터 → 첫 항목 열고 다음으로
        page.click(".d-close")
        page.wait_for_timeout(150)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(220)
        page.click('#grid [data-open]')
        page.wait_for_timeout(300)
        jp_pos = page.inner_text(".d-navpos")
        check("필터 목록 기준 위치(/ 13)", jp_pos.strip().endswith("/ 13"), jp_pos)
        page.click(".d-close")
        page.wait_for_timeout(150)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 신규 기능 2: 최근 본 맛 기반 맞춤 추천
        page.evaluate("localStorage.removeItem('ramenDex:recent:v1')")
        page.reload(wait_until="load")
        page.wait_for_selector("#grid [data-open]")
        page.wait_for_timeout(300)
        page.click('[data-open="shin"]'); page.wait_for_timeout(250); page.click(".d-close"); page.wait_for_timeout(150)
        page.click('[data-open="buldak"]'); page.wait_for_timeout(250); page.click(".d-close"); page.wait_for_timeout(150)
        check("최근 본 라면 표시", page.eval_on_selector_all("#recentRow .recent-item", "e => e.length") == 2)
        check("추천 줄 표시", page.eval_on_selector_all("#recRow .rec-item", "e => e.length") == 4,
              page.eval_on_selector_all("#recRow .rec-item", "e => e.map(x => x.dataset.recent)"))
        rec_ids = page.eval_on_selector_all("#recRow .rec-item", "e => e.map(x => x.dataset.recent)")
        check("추천에 최근 본 라면 제외", "shin" not in rec_ids and "buldak" not in rec_ids, rec_ids)
        check("추천 라벨 표시", "최근 본 맛" in page.inner_text("#recLbl"), page.inner_text("#recLbl"))
        page.screenshot(path=os.path.join(SHOTS, "v37_recent_recs.png"))
        page.click('#recRow .rec-item')
        page.wait_for_timeout(320)
        check("추천 카드 클릭 → 상세 열림", page.is_visible("#sheet.open") and page.inner_text("#dTitle") != "", page.inner_text("#dTitle"))
        page.click(".d-close")
        page.wait_for_timeout(150)

        # 7개국어: 라벨·신규 이름·새 제조사·국가 + 비한국어 화면 한글 누출 없는지
        lang_expect = {
            "ko": ("국가", "500종 돌파", "한국", "럭키미 팬싯 칸톤 오리지널"),
            "en": ("Country", "Past 500", "Korea", "Lucky Me! Pancit Canton Original"),
            "zh": ("国家", "突破500种", "韩国", "老坛酸菜牛肉面"),
            "ja": ("国・地域", "500種突破", "韓国", "ペヤング ソースやきそば"),
            "th": ("ประเทศ", "เกิน 500 ชนิด", "เกาหลีใต้", "ลักกี้มี แพนซิต คันตัน ออริจินัล"),
            "vi": ("Quốc gia", "Vượt 500 loại", "Hàn Quốc", "Lucky Me! Pancit Canton Nguyên Bản"),
            "es": ("País", "Más de 500", "Corea del Sur", "Peyoung Yakisoba con Salsa"),
        }
        for code, (lbl, badge, kr, newname) in lang_expect.items():
            if code != "ko":
                page.click("#langCur")
                page.wait_for_timeout(150)
                page.click('#langMenu [data-lang="%s"]' % code)
                page.wait_for_timeout(500)
            check(code + " 국가 라벨", lbl in page.inner_text("#countryLbl"), page.inner_text("#countryLbl"))
            check(code + " 분포 배지", badge in page.inner_text("#distBadge"), page.inner_text("#distBadge"))
            chip = page.inner_text('#countryChips [data-country="KR"]')
            check(code + " 칩 한국 이름", kr in chip, chip.replace("\n", " "))
            grid_html = page.inner_html("#grid")
            check(code + " 신규 라면 이름 번역", newname in grid_html, newname)
            page.click('#countryChips [data-country="PH"]')
            page.wait_for_timeout(250)
            ph_txt = page.inner_text("#grid")
            ph_expected = {"ko": "필리핀", "en": "Philippines", "zh": "菲律宾", "ja": "フィリピン", "th": "ฟิลิปปินส์", "vi": "Philippines", "es": "Filipinas"}[code]
            check(code + " 필리핀 국가명", ph_expected in ph_txt, ph_txt[:120].replace("\n", " "))
            page.click("#filterReset")
            page.wait_for_timeout(200)
            if code != "ko":
                # 카드·헤더·푸터·필터·최근 본/추천 줄에서 한글 누출 점검
                leak = page.evaluate("""() => {
                    const out = [];
                    const els = document.querySelectorAll('#grid [data-open], .topbar, #footNote, .filters, .brandrow-lbl, .dist-card, #distBadge, #collect, #recent');
                    els.forEach(el => {
                        const s = String(el.innerText || '');
                        const m = s.match(/[\\uac00-\\ud7a3]+/g);
                        if (m) out.push(...m);
                    });
                    return Array.from(new Set(out)).slice(0, 12);
                }""")
                check(code + " 화면 한글 누출 0", len(leak) == 0, leak)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v37_en.png"))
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
        page.screenshot(path=os.path.join(SHOTS, "v37_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v37_local.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
