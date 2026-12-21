#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v41 로컬 실렌더 스모크 — 555종(+신규 12종) · 상세 시트 원터치 조리 타이머(7개국어) ·
신규 12종 800×800 로컬 포스터 · 기존 3종 재확인 날짜(12-22) · 라면 올림픽 6종목 유지 ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v41_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["cu-heyroo-cheongyang-jjamppong", "cu-heyroo-cheongyang-ramen", "maruchan-miso-butter-ramen",
           "myojo-hakata-kazu-barikata-tonkotsu", "acecook-wakame-bancho-garlic-shoyu",
           "maruchan-seimen-cup-moyashi-karamiso", "sanyo-shioramen-donburi-udon",
           "acecook-daikichi-taidashi-chukasoba", "acecook-soup-taberu-tokuno-toripaitan",
           "sanyo-misomen-tatebig-yasai", "acecook-daikichi-kanidashi-shio", "seven-iidashoten-miso-ramen"]
CAT_SIZES = {"all": 555, "soup": 354, "stir": 201, "bag": 252, "cup": 344, "named": 32}
TIMER_LANG = {
    "en": ("Cooking timer", "Start"),
    "zh": ("煮面计时器", "开始"),
    "ja": ("調理タイマー", "スタート"),
    "th": ("ตัวจับเวลาการปรุง", "เริ่ม"),
    "vi": ("Hẹn giờ nấu", "Bắt đầu"),
    "es": ("Temporizador de cocción", "Iniciar"),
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
        check("도감 555장", n == 555, n)
        check("푸터 v41", "v41" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=41 (4곳 이상)", page.content().count("?v=41") >= 4, page.content().count("?v=41"))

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
        if page.is_visible("#filterReset"):
            page.click("#filterReset")
            page.wait_for_timeout(250)
        page.click('#countryChips [data-country="JP"]')
        page.wait_for_timeout(300)
        jp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("일본 필터 33종", jp == 33, jp)
        page.click("#filterReset")
        page.wait_for_timeout(250)
        page.click('#originChips [data-origin="import"], #distCard [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("수입·해외 필터 65종", imp == 65, imp)
        page.click("#filterReset")
        page.wait_for_timeout(250)

        # 신규 국내 2종: 영양·가격·판매처 배지
        txt = open_detail(page, "cu-heyroo-cheongyang-jjamppong")
        flat = txt.replace(" ", "")
        check("CU 청양고추짬뽕 475kcal·1,690mg·1,800원", "475kcal" in flat and "1,690" in flat and "1,800" in flat and "오뚜기" in txt, txt[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("CU 청양고추짬뽕 CU 배지", badges == ["CU"], badges)
        close_detail(page)
        txt = open_detail(page, "cu-heyroo-cheongyang-ramen")
        flat = txt.replace(" ", "")
        check("CU 청양고추라면 430kcal·1,690mg·1,800원", "430kcal" in flat and "1,690" in flat and "1,800" in flat, txt[:200])
        badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
        check("CU 청양고추라면 CU 배지", badges == ["CU"], badges)
        close_detail(page)

        # 신규 일본 10종: 국가 배지·영양·엔화 가격
        jp_checks = [
            ("maruchan-miso-butter-ramen", "437kcal", "2,240", "298엔"),
            ("myojo-hakata-kazu-barikata-tonkotsu", "448kcal", "3,694", "358엔"),
            ("acecook-wakame-bancho-garlic-shoyu", "373kcal", "2,751", "298엔"),
            ("maruchan-seimen-cup-moyashi-karamiso", "444kcal", "2,437", "368엔"),
            ("sanyo-shioramen-donburi-udon", "277kcal", "2,044", "236엔"),
            ("acecook-daikichi-taidashi-chukasoba", "299kcal", "1,926", "255엔"),
            ("acecook-soup-taberu-tokuno-toripaitan", "414kcal", "2,358", "298엔"),
            ("sanyo-misomen-tatebig-yasai", "471kcal", "2,555", "288엔"),
            ("acecook-daikichi-kanidashi-shio", "303kcal", "2,162", "255엔"),
            ("seven-iidashoten-miso-ramen", "486kcal", "2,908", "354엔"),
        ]
        for rid, kcal, na, yen in jp_checks:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            check("%s %s·%s·%s" % (rid, kcal, na, yen), "🇯🇵 일본" in t and kcal in f and na in f and yen in t, t[:160])
            if rid == "myojo-hakata-kazu-barikata-tonkotsu":
                check("바리카타 돈코츠 끓는 물 90초·타이머 01:30",
                      "90초" in t and page.inner_text("#timerTime") == "01:30", page.inner_text("#timerTime"))
            if rid == "seven-iidashoten-miso-ramen":
                badges = page.eval_on_selector_all("#sheetInner .seller-badge", "e => e.map(x => x.textContent.trim())")
                check("이다쇼텐 세븐일레븐 배지", badges == ["세븐일레븐"], badges)
            close_detail(page)

        # 기존 3종 재확인 날짜 갱신
        txt = open_detail(page, "cu-deulkkae-nurungji-sujebi")
        check("CU 들깨누룽지수제비 12-22 재확인", "12월 22일까지" in txt and "523" in txt, txt[:200])
        close_detail(page)
        txt = open_detail(page, "shin-heritage")
        check("신라면 문화유산 한정판 12-22 재확인", "12월 22일까지" in txt and "40주년" in txt, txt[:200])
        close_detail(page)
        txt = open_detail(page, "nongshim-samgyetang")
        check("농심 삼계탕라면 12-22 재확인", "12월 22일까지" in txt and "1,600" in txt, txt[:200])
        close_detail(page)

        # ---- v41 핵심 기능: 원터치 조리 타이머 ----
        # 기본값(봉지 4분) / 파싱(3분)
        open_detail(page, "shin")
        check("신라면 기본 타이머 04:00·기본값 안내",
              page.inner_text("#timerTime") == "04:00" and "기본 조리 시간" in page.inner_text("#cookTimer"),
              page.inner_text("#cookTimer").replace("\n", " ")[:120])
        close_detail(page)

        open_detail(page, "maruchan-miso-butter-ramen")
        check("미소버터 타이머 03:00·권장 시간 안내",
              page.is_visible("#cookTimer") and page.inner_text("#timerTime") == "03:00" and "권장 조리 시간" in page.inner_text("#cookTimer"),
              page.inner_text("#cookTimer").replace("\n", " ")[:140])
        page.click('#cookTimer [data-timer="plus"]')
        page.wait_for_timeout(120)
        check("타이머 +30초 → 03:30", page.inner_text("#timerTime") == "03:30", page.inner_text("#timerTime"))
        page.click('#cookTimer [data-timer="minus"]')
        page.wait_for_timeout(120)
        check("타이머 −30초 → 03:00", page.inner_text("#timerTime") == "03:00", page.inner_text("#timerTime"))
        page.screenshot(path=os.path.join(SHOTS, "v41_ko_timer.png"))

        page.click('#cookTimer [data-timer="toggle"]')
        page.wait_for_timeout(1150)
        t_running = page.inner_text("#timerTime")
        paused_label = page.inner_text("#timerMain")
        running_cls = "running" in (page.get_attribute("#cookTimer", "class") or "")
        check("타이머 시작 → 카운트다운·일시정지 라벨", running_cls and paused_label == "일시정지" and t_running < "03:00", "%s / %s" % (t_running, paused_label))
        page.click('#cookTimer [data-timer="toggle"]')
        page.wait_for_timeout(150)
        check("타이머 일시정지 → 계속 라벨", page.inner_text("#timerMain") == "계속" and "running" not in (page.get_attribute("#cookTimer", "class") or ""), page.inner_text("#timerMain"))
        page.click('#cookTimer [data-timer="reset"]')
        page.wait_for_timeout(120)
        check("타이머 초기화 → 03:00·시작 라벨", page.inner_text("#timerTime") == "03:00" and page.inner_text("#timerMain") == "시작",
              page.inner_text("#timerTime") + " / " + page.inner_text("#timerMain"))

        # 완료 알림: 최소 30초까지 줄인 뒤 시작 → 완료 표시·토스트 확인
        for _ in range(5):
            page.click('#cookTimer [data-timer="minus"]')
            page.wait_for_timeout(60)
        check("타이머 최소 30초 → 00:30", page.inner_text("#timerTime") == "00:30", page.inner_text("#timerTime"))
        page.click('#cookTimer [data-timer="toggle"]')
        try:
            page.wait_for_selector("#cookTimer.done", timeout=40000)
        except Exception:
            pass
        done_cls = "done" in (page.get_attribute("#cookTimer", "class") or "")
        done_vis = page.is_visible("#timerDone")
        done_txt = page.inner_text("#timerDone") if done_vis else ""
        toast_txt = page.inner_text("#toast")
        check("타이머 완료 → done 클래스·완료 문구·토스트·00:00",
              done_cls and done_vis and "다 됐어요" in done_txt and "다 됐어요" in toast_txt and page.inner_text("#timerTime") == "00:00",
              "%s / %s / %s" % (done_cls, done_txt, toast_txt))
        page.screenshot(path=os.path.join(SHOTS, "v41_ko_timer_done.png"))
        page.click('#cookTimer [data-timer="reset"]')
        page.wait_for_timeout(120)
        check("완료 후 초기화 → 03:00·시작·done 해제",
              page.inner_text("#timerTime") == "03:00" and page.inner_text("#timerMain") == "시작"
              and "done" not in (page.get_attribute("#cookTimer", "class") or "") and not page.is_visible("#timerDone"),
              page.inner_text("#timerTime") + " / " + page.inner_text("#timerMain"))
        close_detail(page)

        # 7개국어: 타이머 라벨·안내 + 신규 일본 라면 상세 한글 누출 0
        for code, (title, start_lbl) in TIMER_LANG.items():
            set_lang(page, code)
            open_detail(page, "maruchan-miso-butter-ramen")
            timer_txt = page.inner_text("#cookTimer")
            check("%s 타이머 라벨(%s·%s)" % (code, title, start_lbl), title in timer_txt and start_lbl in timer_txt, timer_txt.replace("\n", " ")[:120])
            leak = page.evaluate("""() => {
                const out = [];
                const add = (sel) => { const n = document.querySelector(sel); if (!n) return; const m = String(n.innerText || '').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); };
                add('#sheetInner #dTitle'); add('#sheetInner .d-desc'); add('#sheetInner .points'); add('#cookTimer');
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 상세·타이머 한글 누출 0" % code, len(leak) == 0, leak)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v41_en_timer.png"))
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
        print("  shots:", os.path.join(SHOTS, "v41_ko_timer.png"), os.path.join(SHOTS, "v41_ko_timer_done.png"), os.path.join(SHOTS, "v41_en_timer.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
