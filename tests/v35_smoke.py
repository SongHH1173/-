#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35 로컬 실렌더 스모크 — 454종 · 신규 13종 · 핫링크 117·타일 13 로컬화 ·
정렬(출시 최신순·이름순) · 기록 JSON 백업(내보내기·가져오기) · 7개국어.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \\
  python3 tests/v35_smoke.py
"""
import functools, http.server, json, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_IDS = ["ottogi-yeollyeora-cup", "ottogi-chamkkae-bokkeum-cup", "ottogi-ramyeon-bokki-bigcup",
           "ottogi-big-cupnoodle-maratang", "ottogi-highprotein-cupnoodle-rose", "samyang-maptang-garlic-bigcup",
           "samyang-ganjjamppong-cup", "nissin-cupnoodle-seafood-curry", "nissin-donbei-tempura-udon",
           "haidilao-majiangfen", "mama-shrimp-creamy-tomyum", "ottogi-katsuo-sanuki-udon-2p",
           "ottogi-gogiri-perilla-makguksu-2p"]
LOCALIZED = ["jjawang-big", "kan-jjamppong-bigcup", "emart24-minsaeng-ramen", "samyang-hot", "yeotnal-japchae",
             "shin-toomba", "noodlefit-udon", "nongshim-jjapagetti-big", "dongdaemun-dakhanmari"]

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
        ctx = browser.new_context(viewport={"width": 1360, "height": 1000}, accept_downloads=True)
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 454장", n == 454, n)
        check("푸터 v35", "v35" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=35", "?v=35" in page.content())
        check("분포 배지 450종", "450" in page.inner_text("#distBadge"), page.inner_text("#distBadge"))

        for rid in NEW_IDS:
            cnt = page.eval_on_selector_all('[data-open="%s"]' % rid, "e => e.length")
            check("신규 항목 " + rid, cnt >= 1, cnt)

        # 신규 13종 포스터: 로컬 images/ 경로
        for rid in NEW_IDS:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')")
            check("포스터 경로 " + rid, bool(src and src.startswith("images/") and src.endswith(".jpg")), src)
        # 로컬화한 기존 타일·핫링크 포스터
        for rid in LOCALIZED:
            src = page.eval_on_selector('[data-open="%s"] img' % rid, "e => e.getAttribute('src')")
            check("로컬화 포스터 " + rid, src == "images/%s.jpg" % rid, src)
        ext_src = page.eval_on_selector_all("#grid img", "els => els.filter(e => /^https?:/.test(e.getAttribute('src') || '')).length")
        check("외부 핫링크 포스터 0", ext_src == 0, ext_src)

        # 상세 시트: 신규 포스터 800×800 + 사실 값
        for rid in ["ottogi-yeollyeora-cup", "ottogi-chamkkae-bokkeum-cup", "haidilao-majiangfen",
                    "ottogi-gogiri-perilla-makguksu-2p", "mama-shrimp-creamy-tomyum"]:
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(450)
            dims = page.eval_on_selector("#sheetInner .p-img", "e => [e.naturalWidth, e.naturalHeight]")
            check(rid + " 포스터 800×800", dims == [800, 800], dims)
            page.click(".d-close")
            page.wait_for_timeout(200)
        for rid in ["jjawang-big", "samyang-hot", "kan-jjamppong-bigcup"]:
            page.click('[data-open="%s"]' % rid)
            page.wait_for_timeout(450)
            dims = page.eval_on_selector("#sheetInner .p-img", "e => [e.naturalWidth, e.naturalHeight]")
            check(rid + " 로컬화 포스터 800×800", dims == [800, 800], dims)
            page.click(".d-close")
            page.wait_for_timeout(200)

        page.click('[data-open="ottogi-yeollyeora-cup"]')
        page.wait_for_timeout(400)
        sheet = page.inner_text("#sheetInner")
        check("열려라 참깨라면 500kcal", "500" in sheet)
        check("열려라 참깨라면 나트륨 1,710", "1,710" in sheet)
        check("열려라 참깨라면 2,200원", "2,200" in sheet)
        check("열려라 참깨라면 전자레인지 2분 배지", "전자레인지 2분" in sheet)
        page.click(".d-close")
        page.wait_for_timeout(200)

        page.click('[data-open="haidilao-majiangfen"]')
        page.wait_for_timeout(400)
        sheet = page.inner_text("#sheetInner")
        check("하이디라오 마장펀 531kcal", "531" in sheet)
        check("하이디라오 마장펀 나트륨 2,940", "2,940" in sheet)
        check("하이디라오 마장펀 2,480원", "2,480" in sheet)
        page.click(".d-close")
        page.wait_for_timeout(200)

        page.click('[data-open="ottogi-gogiri-perilla-makguksu-2p"]')
        page.wait_for_timeout(400)
        sheet = page.inner_text("#sheetInner")
        check("고기리 막국수 445kcal", "445" in sheet)
        check("고기리 막국수 나트륨 1,720", "1,720" in sheet)
        check("고기리 막국수 9,960원", "9,960" in sheet)
        page.click(".d-close")
        page.wait_for_timeout(200)

        # 정렬: 출시 최신순·이름순
        opts = page.inner_text("#sortSel")
        check("정렬 옵션 최신순", "출시 최신순" in opts, opts[-60:])
        check("정렬 옵션 이름순", "이름순" in opts, opts[-60:])
        page.select_option("#sortSel", "newest")
        page.wait_for_timeout(300)
        first_new = page.eval_on_selector("#grid [data-open]", "e => e.getAttribute('data-open')")
        check("최신순 첫 항목", first_new == "segyeong-beef", first_new)
        page.select_option("#sortSel", "name")
        page.wait_for_timeout(300)
        first_name = page.eval_on_selector("#grid [data-open]", "e => e.getAttribute('data-open')")
        check("이름순 첫 항목", first_name == "fromtoday-konjac-naengmyeon", first_name)
        page.select_option("#sortSel", "default")
        page.wait_for_timeout(300)
        first_def = page.eval_on_selector("#grid [data-open]", "e => e.getAttribute('data-open')")
        check("기본순 복귀", first_def == "shin", first_def)

        # 기록 백업: 내보내기 → 가져오기
        check("기록 백업 버튼", page.query_selector('#collect [data-backup="1"]') is not None)
        page.click('#collect [data-backup="1"]')
        page.wait_for_timeout(300)
        check("백업 모달 열림", page.eval_on_selector("#backupModal", "e => e.classList.contains('open')"))
        export_txt = page.input_value("#bkJson")
        exported = json.loads(export_txt)
        check("백업 형식", exported.get("format") == "ramen-dex-backup", exported.get("format"))
        page.screenshot(path=os.path.join(SHOTS, "v35_backup_modal.png"))

        payload = {
            "format": "ramen-dex-backup", "version": 1,
            "eaten": ["shin"], "fav": ["jin-spicy"], "recent": ["shin"], "hist": ["신라면"],
            "reviews": {"shin": [{"id": "bk-smoke-1", "s": 5, "sp": 4, "t": "백업 리뷰", "country": "KR", "at": 1700000000000}]},
            "top5": ["shin"],
            "olympics": [{"w": "shin", "n": {"ko": "신라면", "en": "Shin Ramyun"}, "c": "all", "s": 8, "at": 1700000000001}],
            "cheers": [],
        }
        page.fill("#bkJson", json.dumps(payload, ensure_ascii=False))
        page.click('#backupModal [data-bkimport="1"]')
        page.wait_for_timeout(400)
        msg = page.inner_text("#bkMsg")
        check("가져오기 완료 안내", "기록" in msg, msg)
        eaten = page.evaluate("() => JSON.parse(localStorage.getItem('ramenDex:eaten:v1') || '{}')")
        fav = page.evaluate("() => JSON.parse(localStorage.getItem('ramenDex:fav:v1') || '{}')")
        hist = page.evaluate("() => JSON.parse(localStorage.getItem('ramenDex:searchhist:v1') || '[]')")
        st = page.evaluate("() => JSON.parse(localStorage.getItem('ramenDex:v3') || '{}')")
        check("가져오기 먹어봄 병합", bool(eaten.get("shin")), eaten)
        check("가져오기 찜 병합", bool(fav.get("jin-spicy")), fav)
        check("가져오기 검색어 병합", "신라면" in hist, hist)
        check("가져오기 리뷰 병합", any(r.get("id") == "bk-smoke-1" for r in (st.get("reviews", {}).get("shin") or [])), st.get("reviews", {}).get("shin"))
        check("가져오기 TOP5 병합", "shin" in (st.get("top5") or []), st.get("top5"))
        check("가져오기 올림픽 병합", any(h.get("at") == 1700000000001 for h in ((st.get("olympics") or {}).get("history") or [])))
        # 중복 가져오기: 리뷰 중복 없음
        page.fill("#bkJson", json.dumps(payload, ensure_ascii=False))
        page.click('#backupModal [data-bkimport="1"]')
        page.wait_for_timeout(300)
        st2 = page.evaluate("() => JSON.parse(localStorage.getItem('ramenDex:v3') || '{}')")
        dup = [r for r in (st2.get("reviews", {}).get("shin") or []) if r.get("id") == "bk-smoke-1"]
        check("가져오기 중복 없음", len(dup) == 1, len(dup))
        # 잘못된 JSON
        page.fill("#bkJson", "{not json")
        page.click('#backupModal [data-bkimport="1"]')
        page.wait_for_timeout(250)
        check("잘못된 JSON 안내", "형식" in page.inner_text("#bkMsg"), page.inner_text("#bkMsg"))

        # 파일 내려받기
        try:
            with page.expect_download(timeout=5000) as dl:
                page.click('#backupModal [data-bkexport="1"]')
            d = dl.value
            fname = d.suggested_filename
            path = d.path()
            content = json.loads(open(path, encoding="utf-8").read()) if path and os.path.exists(path) else {}
            check("백업 파일 다운로드", fname.startswith("ramen-dex-backup-") and fname.endswith(".json"), fname)
            check("백업 파일 JSON 형식", content.get("format") == "ramen-dex-backup" and "shin" in (content.get("eaten") or []), list(content.keys()))
        except Exception as e:
            check("백업 파일 다운로드", False, str(e)[:120])
        page.click('#backupModal [data-bkclose="1"]')
        page.wait_for_timeout(200)
        check("백업 모달 닫힘", not page.eval_on_selector("#backupModal", "e => e.classList.contains('open')"))

        # 7개국어: 정렬 라벨·백업 버튼 라벨·분포 배지
        lang_expect = {
            "ko": ("출시 최신순", "이름순", "기록 백업", "450종 돌파"),
            "en": ("Newest first", "Name A–Z", "Backup", "Past 450"),
            "zh": ("最新上市", "按名称", "备份记录", "突破450种"),
            "ja": ("発売が新しい順", "名前順", "記録のバックアップ", "450種突破"),
            "th": ("เปิดตัวล่าสุด", "ตามชื่อ", "สำรองข้อมูล", "เกิน 450 ชนิด"),
            "vi": ("Mới ra mắt nhất", "Theo tên", "Sao lưu dữ liệu", "Vượt 450 loại"),
            "es": ("Lanzamiento más reciente", "Por nombre", "Copia de seguridad", "Más de 450"),
        }
        for code, (s_new, s_name, b_btn, badge) in lang_expect.items():
            if code != "ko":
                page.click("#langCur")
                page.wait_for_timeout(150)
                page.click('#langMenu [data-lang="%s"]' % code)
                page.wait_for_timeout(400)
            so = page.inner_text("#sortSel")
            col = page.inner_text("#collect")
            bd = page.inner_text("#distBadge")
            check(code + " 정렬 최신순 라벨", s_new in so, so[-40:])
            check(code + " 정렬 이름순 라벨", s_name in so, so[-40:])
            check(code + " 백업 버튼 라벨", b_btn in col, col[-40:])
            check(code + " 분포 배지", badge in bd, bd)
        page.click("#langCur")
        page.wait_for_timeout(150)
        page.click('#langMenu [data-lang="ko"]')
        page.wait_for_timeout(350)

        broken = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) out.push(im.getAttribute('src')); });
            return out;
        }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        page.screenshot(path=os.path.join(SHOTS, "v35_local.png"), full_page=False)
        print("  shot:", os.path.join(SHOTS, "v35_local.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
