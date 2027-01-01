#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v63 로컬 실렌더 스모크 — 834종(신규 14종: 국내 4 + 일본 5 + 해외 5) ·
‘나만의 TOP 5’ 각 행 100g당 지표 칩(정상/나트륨 null 칼로리만/PER100 없음 생략·7개국어) ·
신규 14종 800×800 로컬 포스터 · 100g당 지표 595종(평균 397kcal·1,606mg) · 모바일 360px TOP 5·도감 넘침 0 ·
깨진 이미지 0 · 콘솔/요청/4xx 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v63_smoke.py
"""
import functools, http.server, math, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["nongshim-shin-ramyun-haemul-eomuk", "gs25-ghwahchun-aju-maeun-jjamppong",
          "gs25-hong-ramyeon-maeun-cheese-bokkeum", "gs25-ghwahchun-jjajang-gopbaei-cup"]
NEW_JP = ["seven-premium-okura-mekabu-katsuokombu-udon", "lawson-yoshimuraya-tonkotsu-shoyu",
          "lawson-wakamusha-tokunou-umakara-tori-taiwan", "lawson-sapporo-ebisoba-ichigen-ebimiso",
          "famima-niboshimania-kake-niboshi-soba"]
NEW_OV = ["tw-ttl-huadiao-chicken-noodle-bowl", "tw-unipresident-shiaoguang-spicy-mushroom-bag",
          "tw-unipresident-rouzao-flavor-bag", "mama-thai-connext-pad-thai-90g",
          "nissin-us-cup-noodles-stir-fry-sweet-chili"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
NEW_NO_PER100 = ["tw-unipresident-shiaoguang-spicy-mushroom-bag", "mama-thai-connext-pad-thai-90g"]

TOTAL = 834
P100_KCAL, P100_NA, P100_N, P100_NA_N = 397, 1606, 595, 547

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
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(180)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(100)


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(100)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(400)


def grid_count(page):
    return page.eval_on_selector_all("#grid [data-open]", "e => e.length")


def tab(page, name):
    page.evaluate("""(t) => { const b = document.querySelector('[data-tab="' + t + '"]'); if (b) b.click(); }""", name)
    page.wait_for_timeout(250)


def delta_txt(v, avg):
    d = int(math.floor((v - avg) / avg * 100 + 0.5))
    if d == 0:
        return "±0%"
    return ("+" if d > 0 else "") + str(d) + "%"


def t5_pick(page, rid):
    page.evaluate("""(id) => {
        let b = document.querySelector('[data-t5pick="' + id + '"]');
        if (!b) { const a = document.querySelector('#t5Add'); if (a) a.click(); }
    }""", rid)
    page.wait_for_timeout(220)
    page.evaluate("""(id) => { const b = document.querySelector('[data-t5pick="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(220)


def t5_close_picker(page):
    page.evaluate("""() => { const c = document.querySelector('#t5PickClose'); if (c && c.offsetParent !== null) c.click(); }""")
    page.wait_for_timeout(150)


def t5_rows(page):
    return page.evaluate("""() => {
        const rows = Array.from(document.querySelectorAll('#t5List .t5-row'));
        const out = [];
        rows.forEach(r => {
            const chip = r.querySelector('.t5-row-p100');
            if (!chip) { out.push({id: r.getAttribute('data-t5row'), chip: false}); return; }
            out.push({
                id: r.getAttribute('data-t5row'), chip: true,
                html: chip.innerHTML,
                text: chip.innerText.replace(/\\s+/g, ' ').trim(),
                lbl: (chip.querySelector('.t5-row-p100-t') || {}).innerText || '',
                kcal: (chip.querySelector('[data-t5rowp100="kcal"]') || {}).innerText || '',
                na: (chip.querySelector('[data-t5rowp100="na"]') || {}).innerText || '',
                sep: !!chip.querySelector('.t5-row-p100-sep'),
                inMain: !!(r.querySelector('.t5-main .t5-row-p100')),
                afterSub: !!(r.querySelector('.t5-sub + .t5-row-p100'))
            });
        });
        return { rows: rows.length, list: out };
    }""")


def t5_overflow(page):
    return page.evaluate("""() => {
        const de = document.documentElement;
        const bad = [];
        document.querySelectorAll('#t5List .t5-row').forEach(row => {
            const rr = row.getBoundingClientRect();
            if (rr.right > 361 || rr.left < -1) bad.push(['row', row.getAttribute('data-t5row'), Math.round(rr.left), Math.round(rr.right)]);
            const chip = row.querySelector('.t5-row-p100');
            if (chip) {
                const cr = chip.getBoundingClientRect();
                if (cr.right > 361 || cr.left < -1) bad.push(['chip', row.getAttribute('data-t5row'), Math.round(cr.left), Math.round(cr.right)]);
                chip.querySelectorAll('.t5-row-p100-i').forEach(it => {
                    const ir = it.getBoundingClientRect();
                    if (ir.right > 361 || ir.left < -1) bad.push(['item', row.getAttribute('data-t5row'), Math.round(ir.left), Math.round(ir.right)]);
                });
            }
        });
        return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 8), chips: document.querySelectorAll('#t5List .t5-row-p100').length };
    }""")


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
        page.on("dialog", lambda d: d.accept())
        page.goto(url + "?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")

        n = grid_count(page)
        check("도감 834장", n == TOTAL, n)
        check("푸터 v63", "v63" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=63 (4곳)", page.content().count("?v=63") >= 4, page.content().count("?v=63"))
        check("분포 배지 800종 돌파", page.inner_text("#distBadge").strip() == "800종 돌파", page.inner_text("#distBadge"))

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
        check("신규 14종 포스터 800×800", len(bad_dim) == 0, bad_dim[:3])

        # 신규 상세: 대표 항목 + 미확인(2종 PER100 없음)
        txt = open_detail(page, "nongshim-shin-ramyun-haemul-eomuk")
        check("신라면 해물&어묵 상세 550·1,780·1,538·100g당 426/1,380",
              all(k in txt for k in ["550", "1,780", "1,538", "426", "1,380"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "seven-premium-okura-mekabu-katsuokombu-udon")
        check("7P 오쿠라·메카부 우동 상세 222·1,572·158엔·100g당 352/2,495",
              all(k in txt for k in ["222", "1,572", "158엔", "352", "2,495"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "tw-ttl-huadiao-chicken-noodle-bowl")
        check("대만주 화조계면 상세 537·2,536·NT$49·100g당 269/1,268",
              all(k in txt for k in ["537", "2,536", "NT$49", "269", "1,268"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "nissin-us-cup-noodles-stir-fry-sweet-chili")
        check("닛신 스터프라이 스윗 칠리 상세 $1.49·370·1,130·100g당 451/1,378",
              all(k in txt for k in ["$1.49", "370", "1,130", "451", "1,378"]), txt[:200])
        close_detail(page)
        for rid in NEW_NO_PER100:
            txt = open_detail(page, rid)
            has_p100 = page.evaluate("""() => !!document.querySelector('#sheetInner #per100')""")
            check("%s 상세 미확인·PER100 없음" % rid, "미확인" in txt and not has_p100, (txt[:120], has_p100))
            close_detail(page)

        # 지표 요약 패널
        page.evaluate("""() => {
            const b = document.querySelector('[data-distp100="1"]');
            if (b && b.getAttribute('aria-expanded') !== 'true') b.click();
        }""")
        page.wait_for_timeout(250)
        pb = page.inner_text("#distBody")
        check("국가별 100g당 평균 595종·397/1,606", ("595종" in pb and "397" in pb and "1,606" in pb), pb[:200])
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') === 'true') b.click(); }""")
        page.wait_for_timeout(150)

        # v63: 나만의 TOP 5 각 행 100g당 지표 칩
        tab(page, "top5")
        for rid in ["seven-select-squid-alive-bokkeum-myeon", "mishi-eolkeun-cup", "cu-ganjjamppong-bokkeum-noodle"]:
            t5_pick(page, rid)
        t5_close_picker(page)
        tr = t5_rows(page)
        by = {x["id"]: x for x in tr["list"]}
        r1 = by.get("seven-select-squid-alive-bokkeum-myeon") or {}
        check("TOP 5 행 칩 복합 402kcal·1,140mg + ±%",
              r1.get("chip") and "402" in r1.get("kcal", "") and "1,140" in r1.get("na", "")
              and delta_txt(402, P100_KCAL) in r1.get("kcal", "") and delta_txt(1140, P100_NA) in r1.get("na", "")
              and r1.get("sep") is True and r1.get("inMain") and r1.get("afterSub")
              and r1.get("lbl") == "100g당", r1.get("text"))
        r2 = by.get("mishi-eolkeun-cup") or {}
        check("TOP 5 행 칩 나트륨 null → 칼로리만·구분점 없음",
              r2.get("chip") and r2.get("kcal", "").startswith("338") and delta_txt(338, P100_KCAL) in r2.get("kcal", "")
              and r2.get("na", "") == "" and r2.get("sep") is False, r2.get("text"))
        r3 = by.get("cu-ganjjamppong-bokkeum-noodle") or {}
        check("TOP 5 행 PER100 없음 → 칩 생략", r3.get("chip") is False, r3)
        check("TOP 5 평균 요약 줄 #t5P100 유지", page.evaluate("""() => !!document.querySelector('#t5P100 [data-t5p100="kcal"]')"""))
        page.screenshot(path=os.path.join(SHOTS, "v63_top5_desktop.png"), full_page=False)

        # 7개국어: TOP 5 행 칩 라벨·한글 누출 0
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code, lbl in sLang.items():
            set_lang(page, code)
            tab(page, "top5")
            tl = t5_rows(page)
            tby = {x["id"]: x for x in tl["list"]}
            x1 = tby.get("seven-select-squid-alive-bokkeum-myeon") or {}
            html_chip = page.evaluate("""() => { const c = document.querySelector('#t5List .t5-row-p100'); return c ? c.outerHTML : ''; }""")
            leaks = re.findall(r"[\uac00-\ud7a3]+", html_chip)
            check("%s TOP 5 행 칩 라벨 '%s'·한글 누출 0" % (code, lbl),
                  x1.get("chip") and x1.get("lbl") == lbl and not leaks and "402" in x1.get("kcal", "") and "1,140" in x1.get("na", ""),
                  (x1.get("lbl"), leaks[:2]))
            set_lang(page, "ko")

        # 도감 신규 상세 다국어 한글 누출 0 (대표 1종)
        tab(page, "dex")
        open_detail(page, "nongshim-shin-ramyun-haemul-eomuk")
        dseg = page.evaluate("""() => { const d = document.querySelector('#sheetInner .d-desc'); return d ? d.innerText : ''; }""")
        check("도감 대표 신규 상세 설명 표시", len(dseg) > 30, dseg[:80])
        close_detail(page)

        page.wait_for_timeout(200)
        broken = page.evaluate("""() => Array.from(document.images).filter(im => im.complete && im.naturalWidth === 0).map(im => im.getAttribute('src'))""")
        check("깨진 이미지 0", len(broken) == 0, broken[:5])

        # 모바일 360px: TOP 5 행 100g당 칩 넘침 0
        m = browser.new_context(viewport={"width": 360, "height": 780}, is_mobile=True, has_touch=True)
        mp = m.new_page()
        mp.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        mp.on("requestfailed", lambda r: failed.append(r.url))
        mp.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("""() => { const b = document.querySelector('[data-tab="top5"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(300)
        for rid in ["seven-select-squid-alive-bokkeum-myeon", "mishi-eolkeun-cup", "gs25-ghwahchun-jjajang-gopbaei-cup"]:
            mp.evaluate("""(id) => {
                let b = document.querySelector('[data-t5pick="' + id + '"]');
                if (!b) { const a = document.querySelector('#t5Add'); if (a) a.click(); }
            }""", rid)
            mp.wait_for_timeout(250)
            mp.evaluate("""(id) => { const b = document.querySelector('[data-t5pick="' + id + '"]'); if (b) b.click(); }""", rid)
            mp.wait_for_timeout(250)
        mp.evaluate("""() => { const c = document.querySelector('#t5PickClose'); if (c && c.offsetParent !== null) c.click(); }""")
        mp.wait_for_timeout(250)
        ov = t5_overflow(mp)
        check("모바일 360px TOP 5 행 가로 넘침 0·칩 3", ov["sw"] <= 361 and ov["cw"] <= 361 and not ov["bad"] and ov["chips"] == 3, ov)
        mp.screenshot(path=os.path.join(SHOTS, "v63_top5_360.png"))
        mp.evaluate("""() => { const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        mp.wait_for_timeout(300)
        ovd = mp.evaluate("""() => { const de = document.documentElement; return { sw: de.scrollWidth, cw: de.clientWidth }; }""")
        check("모바일 360px 도감 화면 가로 넘침 0", ovd["sw"] <= 361 and ovd["cw"] <= 361, ovd)
        m.close()

        page.screenshot(path=os.path.join(SHOTS, "v63_dex_desktop.png"), full_page=False)
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("요청 실패 0", len(failed) == 0, failed[:3])
        check("4xx·5xx 응답 0", len(bad_status) == 0, bad_status[:3])

        browser.close()
    httpd.shutdown()
    print("\nSMOKE RESULT:", "PASS" if not fails else "FAIL %d: %s" % (len(fails), fails[:10]))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
