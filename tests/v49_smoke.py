#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v49 로컬 실렌더 스모크 — 651종(신규 12종: 국내 2 + 일본 5 + 해외 5) ·
2종 비교 모달 100g당 칼로리·나트륨 행(7개국어) · 신규 12종 800×800 로컬 포스터 ·
삼양라면 소컵 단품 컷 교체 · 100g당 지표 457종(평균 398kcal·1,543mg) ·
깨진 이미지 0 · 콘솔/요청 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v49_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"]
NEW_JP = ["nissin-isekai-seafood-gohandesuyo", "nissin-isekai-curry-karamucho",
          "acecook-jut-wonton-malatang", "myojo-ippei-stamina-kimchi",
          "acecook-mengaumai-miso-oomori"]
NEW_OV = ["nissin-bold-tokyo-dan-dan-us", "nissin-bold-tokyo-tonkotsu-us",
          "nissin-bold-tokyo-spicy-miso-us", "nissin-sg-yokohama-tonkotsu",
          "nissin-th-hot-chili-carbonara"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

CMP_LBL = {
    "ko": ("100g당 칼로리", "100g당 나트륨", "100g당 지표는 중량을 맞춘 값이에요"),
    "en": ("Calories per 100 g", "Sodium per 100 g", "the per-100 g rows adjust for weight"),
    "zh": ("每100克热量", "每100克钠", "每100克指标已按重量换算"),
    "ja": ("100gあたりカロリー", "100gあたりナトリウム", "100gあたり指標は重量をそろえた値"),
    "th": ("แคลอรีต่อ 100 กรัม", "โซเดียมต่อ 100 กรัม", "ต่อ 100 กรัมปรับตามน้ำหนักแล้ว"),
    "vi": ("Calo mỗi 100 g", "Natri mỗi 100 g", "trên 100 g đã quy về cùng khối lượng"),
    "es": ("Calorías por 100 g", "Sodio por 100 g", "las filas por 100 g ajustan por peso"),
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


def clear_compare(page):
    page.evaluate("""() => {
        const tray = document.querySelector('.cmp-tray');
        const c = tray && tray.querySelector('[data-cmpclear]');
        if (c) c.click();
    }""")
    page.wait_for_timeout(150)


def add_compare(page, ids):
    clear_compare(page)
    for rid in ids:
        page.evaluate("""(id) => { const b = document.querySelector('#grid [data-cmp="' + id + '"]'); if (b && !b.classList.contains('on')) b.click(); }""", rid)
        page.wait_for_timeout(120)


def open_compare_modal(page):
    page.click(".cmp-tray [data-cmpopen]")
    page.wait_for_timeout(350)
    return page.inner_text("#cmpModal")


def close_compare_modal(page):
    page.evaluate("""() => { const c = document.querySelector('#cmpModal [data-cmpclose]'); if (c) c.click(); }""")
    page.wait_for_timeout(150)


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
        check("도감 651장", n == 651, n)
        check("푸터 v49", "v49" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=49 (4곳)", page.content().count("?v=49") >= 4, page.content().count("?v=49"))

        # 신규 12종 카드·로컬 포스터·800×800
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
        }""", NEW_IDS + ["samyang-ramyun-small-cup"])
        bad_dim = [d for d in dims if d[1] != 800 or d[2] != 800]
        check("신규 12종 + 삼양라면 소컵 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 국가·원산 필터
        for code, cnt in [("JP", 73), ("US", 11), ("TH", 10), ("SG", 4), ("ID", 10), ("IN", 4), ("TW", 4), ("PH", 4)]:
            page.click('#countryChips [data-country="%s"]' % code)
            page.wait_for_timeout(280)
            got = grid_count(page)
            check("%s 국가 필터 %d종" % (code, cnt), got == cnt, got)
            page.click("#filterReset")
            page.wait_for_timeout(200)
        page.click('#originChips [data-origin="import"]')
        page.wait_for_timeout(300)
        imp = grid_count(page)
        check("수입·해외 필터 137종", imp == 137, imp)
        page.click("#filterReset")
        page.wait_for_timeout(220)

        # 신규 국내 2종
        for rid, kcal, na, won, wt in [
            ("ottogi-sesame-christmas-bowl", "515", "1,580", "1,580원", "110g"),
            ("ottogi-sesame-christmas-cup", "285", "1,310", "1,280원", "65g"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇰🇷 한국" in t and kcal + "kcal" in f and na in f and won in t and "편의점 기준가" in t and wt in f and "2026.11" in f
            check("%s 상세(%s·%s·%s·%s)" % (rid, kcal, na, won, wt), ok, t[:160].replace("\n", " "))
            close_detail(page)

        # 신규 일본 5종
        for rid, kcal, na, yen, per_k, per_n in [
            ("nissin-isekai-seafood-gohandesuyo", "327", "1,690", "259엔", "442", "2,284"),
            ("nissin-isekai-curry-karamucho", "384", "1,729", "259엔", "480", "2,161"),
            ("acecook-jut-wonton-malatang", "220", "1,454", "255엔", "407", "2,693"),
            ("myojo-ippei-stamina-kimchi", "518", "1,572", "252엔", "443", "1,344"),
            ("acecook-mengaumai-miso-oomori", "391", "2,358", "271엔", "412", "2,482"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = "🇯🇵 일본" in t and kcal + "kcal" in f and na in f and yen in t and "현지 통화 기준" in t
            ok = ok and per_k in f and per_n in f and "2026.11" in f
            check("%s %skcal·%s·%s·100g %s/%s" % (rid, kcal, na, yen, per_k, per_n), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 신규 해외 5종
        for rid, badge, kcal, na, price, per_k, per_n in [
            ("nissin-bold-tokyo-dan-dan-us", "🇺🇸 미국", "560", "2,030", "$1.6", "431", "1,562"),
            ("nissin-bold-tokyo-tonkotsu-us", "🇺🇸 미국", "580", "2,160", "$1.6", "446", "1,662"),
            ("nissin-bold-tokyo-spicy-miso-us", "🇺🇸 미국", "550", "2,270", "$1.6", "423", "1,746"),
            ("nissin-sg-yokohama-tonkotsu", "🇸🇬 싱가포르", "320", "1,510", "S$1.49", "451", "2,127"),
            ("nissin-th-hot-chili-carbonara", "🇹🇭 태국", "270", "920", "฿10", "450", "1,533"),
        ]:
            t = open_detail(page, rid)
            f = t.replace(" ", "")
            ok = badge in t and price in f and "현지 통화 기준" in t and kcal + "kcal" in f and na in f
            ok = ok and per_k in f and per_n in f
            check("%s %s·%s·%skcal·%s·100g %s/%s" % (rid, badge, price, kcal, na, per_k, per_n), ok, t[:170].replace("\n", " "))
            close_detail(page)

        # 100g당 지표: 평균 갱신 (398kcal·1,543mg·457종)
        t = open_detail(page, "nissin-mao-daimaou-miso")
        f = t.replace(" ", "")
        ok = ("355" in f and "2,063" in f and "398" in f and "1,543" in f and "457종" in t and "평균보다 34% 높음" in t)
        check("100g당 지표 평균 갱신(398·1,543·457종)", ok, t[-220:].replace("\n", " "))
        close_detail(page)
        t = open_detail(page, "ottogi-sesame-christmas-bowl")
        f = t.replace(" ", "")
        check("크리스마스 용기 100g당 지표(468kcal·1,436mg)", "468" in f and "1,436" in f, "")
        close_detail(page)

        # ---- v49 신규 기능: 2종 비교 모달 100g당 지표 행 ----
        add_compare(page, ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"])
        check("비교 선반 2/2", page.inner_text(".cmp-tray").find("2/2") >= 0, page.inner_text(".cmp-tray")[:80].replace("\n", " "))
        mt = open_compare_modal(page)
        mf = mt.replace(" ", "")
        rows = page.locator("#cmpModal .cmp-p100-row").count()
        check("비교 모달 100g당 행 2개(cmp-p100-row)", rows == 2, rows)
        check("비교 모달 100g당 행 라벨", "100g당 칼로리" in mt and "100g당 나트륨" in mt, mt[:200].replace("\n", " "))
        check("비교 모달 100g당 값(468/438·1,436/2,015)",
              "468kcal/100g" in mf and "438kcal/100g" in mf and "1,436mg/100g" in mf and "2,015mg/100g" in mf, "")
        # 100g당 칼로리: 컵(438)이 낮아 우세 / 100g당 나트륨: 용기(1,436)가 낮아 우세
        better = page.evaluate("""() => {
            const out = {};
            document.querySelectorAll('#cmpModal .cmp-p100-row').forEach(tr => {
                const th = tr.querySelector('th').innerText;
                const tds = Array.from(tr.querySelectorAll('td')).map(td => td.className.indexOf('cmp-better') >= 0);
                out[th] = tds;
            });
            return out;
        }""")
        check("100g당 칼로리 행: 컵 우세", better.get("100g당 칼로리") == [False, True], better.get("100g당 칼로리"))
        check("100g당 나트륨 행: 용기 우세", better.get("100g당 나트륨") == [True, False], better.get("100g당 나트륨"))
        check("우세 합계 반영(A 2 · B 4)", "우세 항목 A 2 · B 4" in mt, [l for l in mt.split("\n") if "우세 항목" in l][:1])
        check("기준 안내 100g당 문구", "100g당 지표는 중량을 맞춘 값이에요" in mt, "")
        page.screenshot(path=os.path.join(SHOTS, "v49_compare_p100_ko.png"))
        close_compare_modal(page)

        # ---- 6개 언어: 비교 모달 라벨·안내 + 신규 상세 한글 누출 0 ----
        for code, (l1, l2, hint) in CMP_LBL.items():
            if code == "ko":
                continue
            set_lang(page, code)
            add_compare(page, ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"])
            mt = open_compare_modal(page)
            leak = page.evaluate("""() => {
                const out = [];
                const modal = document.querySelector('#cmpModal');
                if (modal) { const m = String(modal.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 비교 모달 라벨·안내·한글 누출 0" % code,
                  l1 in mt and l2 in mt and hint in mt and len(l1) > 0 and all(ord(ch) < 0xAC00 or ord(ch) > 0xD7A3 for ch in l1) and len(leak) == 0,
                  (leak, mt[:120].replace("\n", " ")))
            if code in ("ja", "es"):
                page.screenshot(path=os.path.join(SHOTS, "v49_compare_p100_%s.png" % code))
            close_compare_modal(page)
            t = open_detail(page, "nissin-bold-tokyo-dan-dan-us")
            dleak = page.evaluate("""() => {
                const out = [];
                const d = document.querySelector('#sheetInner .d-desc'); if (d) { const m = String(d.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                const n = document.querySelector('#sheetInner #dTitle'); if (n) { const m = String(n.innerText||'').match(/[\\uac00-\\ud7a3]+/g); if (m) out.push(...m); }
                return Array.from(new Set(out)).slice(0, 6);
            }""")
            check("%s 신규 상세 한글 누출 0" % code, len(dleak) == 0 and "560" in t, dleak)
            close_detail(page)
            set_lang(page, "ko")
            page.wait_for_timeout(150)
        clear_compare(page)

        # 미보강 항목 재확인(2026-12-26): 공개된 값 없음 → 비움 유지
        for rid, needle, label in [
            ("cu-miseong-haejang-pollock", "1,800", "CU 미성 해장한컵 북어맛 영양 미공개 유지"),
            ("cu-cheatkey-fried-udon", "2,200", "CU 치트키 튀김폭탄 튀김우동 영양 미공개 유지"),
            ("cu-deulkkae-nurungji-sujebi", "523", "CU 들깨누룽지수제비 나트륨 미공개 유지"),
            ("shin-heritage", "40주년", "신라면 문화유산 한정판 가격 미공개 유지"),
            ("samyang-ramyun-small-cup", "295", "삼양라면 소컵 단품 컷 유지(65g 295kcal)"),
        ]:
            t = open_detail(page, rid)
            check(label, needle in t, t[:100].replace("\n", " "))
            close_detail(page)
        t = open_detail(page, "mama-ok-rose-high-protein-th")
        check("마마 OK 로제: 열량·나트륨 미공개라 100g당 지표 없음", "100g당 비교" not in t, "")
        close_detail(page)
        t = open_detail(page, "mama-dried-squid-soup-th")
        check("마마 건오징어 수프맛: 열량·나트륨 미공개라 100g당 지표 없음", "100g당 비교" not in t, "")
        close_detail(page)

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
