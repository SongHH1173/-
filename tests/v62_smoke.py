#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v62 로컬 실렌더 스모크 — 820종(신규 14종: 국내 4 + 일본 5 + 해외 5) ·
순위 탭(일간·주간·월간·국가별·맵기) 행 100g당 지표 칩(정상/나트륨 null 칼로리만/PER100 없음 생략·7개국어) ·
신규 14종 800×800 로컬 포스터 · 100g당 지표 583종(평균 397kcal·1,601mg) · 모바일 360px 순위 행 넘침 0 ·
깨진 이미지 0 · 콘솔/요청/4xx 오류 0 · 비한국어 화면 한글 누출 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \
  python3 tests/v62_smoke.py
"""
import functools, http.server, math, os, re, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

NEW_KR = ["homeplus-chunsam-jjajang-nonfried", "homeplus-leebong-jjamppong-nonfried",
          "nobrand-ramyeon-han-geureut", "cu-ganjjamppong-bokkeum-noodle"]
NEW_JP = ["samyang-swicy-buldak-big-cup-jp", "seicomart-toridashi-shio-soba",
          "seven-premium-kuro-mayu-tonkotsu", "seven-premium-gold-tomita-tonkotsu-gyokai",
          "seven-premium-wakame-asari-shio"]
NEW_OV = ["nomi-umami-beef-us", "nomi-golden-chicken-us", "nomi-tokyo-curry-us", "nomi-black-garlic-us",
          "nissin-th-korean-hot-chili-carbonara-cup"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV

TOTAL = 820
P100_KCAL, P100_NA, P100_N, P100_NA_N = 397, 1601, 583, 535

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


def rank_rows(page):
    return page.evaluate("""() => {
        const rows = Array.from(document.querySelectorAll('#rankList .rank-row'));
        const out = [];
        rows.forEach(r => {
            const chip = r.querySelector('.rank-p100');
            if (chip) out.push({
                id: r.getAttribute('data-open'),
                html: chip.innerHTML,
                text: chip.innerText.replace(/\\s+/g, ' ').trim(),
                lbl: (chip.querySelector('.rank-p100-t') || {}).innerText || '',
                kcal: (chip.querySelector('[data-rankp100="kcal"]') || {}).innerText || '',
                na: (chip.querySelector('[data-rankp100="na"]') || {}).innerText || '',
                sep: !!chip.querySelector('.rank-p100-sep'),
                cls: ([].map.call(chip.querySelectorAll('.dp100-d'), e => e.className)).join(',')
            });
        });
        return { rows: rows.length, chips: out.length, list: out };
    }""")


def delta_txt(v, avg):
    d = int(math.floor((v - avg) / avg * 100 + 0.5))
    if d == 0:
        return "±0%"
    return ("+" if d > 0 else "") + str(d) + "%"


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
        check("도감 820장", n == TOTAL, n)
        check("푸터 v62", "v62" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=62 (4곳)", page.content().count("?v=62") >= 4, page.content().count("?v=62"))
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

        # 신규 상세: 대표 항목 + 미확인(간짬뽕볶음면 PER100 없음)
        txt = open_detail(page, "homeplus-chunsam-jjajang-nonfried")
        check("이춘삼 건면 상세 370kcal·1,800mg·748원·100g당 333/1,622",
              all(k in txt for k in ["370", "1,800", "748", "333", "1,622"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "seicomart-toridashi-shio-soba")
        check("세이코마트 상세 252kcal·1,729mg·158엔·100g당 420/2,882",
              all(k in txt for k in ["252", "1,729", "158엔", "420", "2,882"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "nomi-black-garlic-us")
        check("NOMI 블랙 갈릭 상세 $5.00·260kcal·1,180mg·100g당 419/1,903",
              all(k in txt for k in ["$5.00", "260", "1,180", "419", "1,903"]), txt[:200])
        close_detail(page)
        txt = open_detail(page, "cu-ganjjamppong-bokkeum-noodle")
        has_p100 = page.evaluate("""() => !!document.querySelector('#sheetInner #per100')""")
        check("CU 간짬뽕볶음면 상세 5,500원·미확인·PER100 없음",
              "5,500" in txt and "미확인" in txt and not has_p100, (txt[:160], has_p100))
        close_detail(page)
        txt = open_detail(page, "nissin-th-korean-hot-chili-carbonara-cup")
        check("닛신 TH 컵 상세 ฿20·320kcal·1,180mg·100g당 457/1,686",
              all(k in txt for k in ["฿20", "320", "1,180", "457", "1,686"]), txt[:200])
        close_detail(page)

        # v52 회귀: 국가별 100g당 평균 패널
        page.evaluate("""() => {
            const b = document.querySelector('[data-distp100="1"]');
            if (b && b.getAttribute('aria-expanded') !== 'true') b.click();
        }""")
        page.wait_for_timeout(250)
        pb = page.inner_text("#distBody")
        check("국가별 100g당 평균 583종·397/1,601", ("583종" in pb and "397" in pb and "1,601" in pb), pb[:200])
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') === 'true') b.click(); }""")
        page.wait_for_timeout(150)

        # 순위 탭: 일간
        tab(page, "rank")
        rr = rank_rows(page)
        check("순위 탭 행·100g당 칩 표시", rr["rows"] == TOTAL and rr["chips"] == P100_N, (rr["rows"], rr["chips"]))
        # 14 신규 중 PER100 있는 13종 모두 칩 보유, CU 1종만 없음
        chip_ids = {x["id"] for x in rr["list"]}
        check("신규 13종(지표 있음) 순위 행 칩 보유", all(i in chip_ids for i in NEW_IDS if i != "cu-ganjjamppong-bokkeum-noodle"),
              [i for i in NEW_IDS if i != "cu-ganjjamppong-bokkeum-noodle" and i not in chip_ids][:3])
        check("PER100 없는 CU 간짬뽕볶음면 칩 생략", "cu-ganjjamppong-bokkeum-noodle" not in chip_ids)
        # 정상 칩 값·±% 검증
        by_id = {x["id"]: x for x in rr["list"]}
        c = by_id.get("homeplus-chunsam-jjajang-nonfried") or {}
        check("순위 칩 정상값 이춘삼 333kcal·1,622mg + ±%",
              "333" in c.get("kcal", "") and "1,622" in c.get("na", "") and c.get("sep") is True
              and delta_txt(333, P100_KCAL) in c.get("kcal", "") and delta_txt(1622, P100_NA) in c.get("na", ""), c)
        c2 = by_id.get("nomi-black-garlic-us") or {}
        check("순위 칩 정상값 NOMI 블랙 갈릭 419kcal·1,903mg + ±%",
              "419" in c2.get("kcal", "") and "1,903" in c2.get("na", "")
              and delta_txt(419, P100_KCAL) in c2.get("kcal", "") and delta_txt(1903, P100_NA) in c2.get("na", ""), c2)
        # 나트륨 null → 칼로리만(구분점 없음)
        c3 = by_id.get("mishi-eolkeun-cup") or {}
        check("순위 칩 나트륨 null → 칼로리만·구분점 없음",
              c3.get("kcal", "").startswith("338") and c3.get("na", "") == "" and c3.get("sep") is False, c3)
        # 모든 칩의 ±%가 평균 대비 올바른지 (표본 전체 재계산)
        bad_delta = []
        for x in rr["list"]:
            m = re.search(r"([\d,]+)kcal", x["kcal"])
            if m:
                v = int(m.group(1).replace(",", ""))
                if delta_txt(v, P100_KCAL) not in x["kcal"]:
                    bad_delta.append((x["id"], "kcal", x["kcal"], delta_txt(v, P100_KCAL)))
            m2 = re.search(r"([\d,]+)mg", x["na"])
            if m2:
                v2 = int(m2.group(1).replace(",", ""))
                if delta_txt(v2, P100_NA) not in x["na"]:
                    bad_delta.append((x["id"], "na", x["na"], delta_txt(v2, P100_NA)))
        check("순위 칩 ±% 전수 재계산 일치", len(bad_delta) == 0, bad_delta[:4])
        check("순위 칩 총 개수 583", rr["chips"] == P100_N, rr["chips"])

        # 주간·월간·국가별(JP)·맵기 순
        for period, label in (("week", "주간"), ("month", "월간")):
            page.click('#segRank [data-period="%s"]' % period)
            page.wait_for_timeout(250)
            rp = rank_rows(page)
            check("순위 %s 행 100g당 칩" % label, rp["chips"] == P100_N and rp["rows"] == TOTAL, (rp["rows"], rp["chips"]))
        page.click('#segRank [data-period="day"]')
        page.wait_for_timeout(200)
        page.evaluate("""() => { const b = document.querySelector('[data-ctry="JP"]'); if (b) b.click(); }""")
        page.wait_for_timeout(250)
        rj = rank_rows(page)
        ctry_rows = page.locator("#rankList .rank-row.ctry-row").count()
        check("국가별(JP) 순위 행 100g당 칩", rj["chips"] == P100_N and rj["rows"] == TOTAL and ctry_rows == TOTAL, (rj["rows"], rj["chips"], ctry_rows))
        page.evaluate("""() => { const b = document.querySelector('[data-ctry="ALL"]'); if (b) b.click(); }""")
        page.wait_for_timeout(200)
        page.click('[data-rankcat="spicy"]')
        page.wait_for_timeout(250)
        rs = rank_rows(page)
        heat_rows = page.locator("#rankList .rank-row.heat-row").count()
        check("맵기 순위 행 100g당 칩", heat_rows == TOTAL and rs["chips"] == P100_N, (heat_rows, rs["chips"]))
        page.click('[data-rankcat="all"]')
        page.wait_for_timeout(200)
        page.screenshot(path=os.path.join(SHOTS, "v62_rank_desktop.png"), full_page=False)

        # 7개국어: 라벨 번역 · 한글 누출 0 · 비한국어 화면 카드/신규 상세 한글 누출 0
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code, lbl in sLang.items():
            set_lang(page, code)
            tab(page, "rank")
            rl = rank_rows(page)
            leaks = [x["text"] for x in rl["list"] if re.search(r"[\uac00-\ud7a3]", x["text"])]
            ok_lbl = all(x["lbl"] == lbl for x in rl["list"][:20])
            check("%s 순위 칩 라벨 '%s'·한글 누출 0" % (code, lbl), rl["chips"] == P100_N and ok_lbl and not leaks, (rl["chips"], rl["list"][0]["lbl"] if rl["list"] else "", leaks[:2]))
            # 신규 상세 설명 한글 누출 0 (대표 1종)
            tab(page, "dex")
            open_detail(page, "homeplus-chunsam-jjajang-nonfried")
            dseg = page.evaluate("""() => { const d = document.querySelector('#sheetInner .d-desc'); return d ? d.innerText : ''; }""")
            dleak = re.findall(r"[\uac00-\ud7a3]+", dseg)
            ct = page.inner_text("#grid")
            cleak = re.findall(r"[\uac00-\ud7a3]+", ct)
            check("%s 신규 상세·카드 한글 누출 0" % code, len(dseg) > 30 and not dleak and not cleak, (dleak[:2], cleak[:3]))
            close_detail(page)
            set_lang(page, "ko")

        page.wait_for_timeout(200)
        broken = page.evaluate("""() => Array.from(document.images).filter(im => im.complete && im.naturalWidth === 0).map(im => im.getAttribute('src'))""")
        check("깨진 이미지 0", len(broken) == 0, broken[:5])

        # 모바일 360px: 순위 탭 행 100g당 칩 넘침 0 (일간·맵기·국가별)
        m = browser.new_context(viewport={"width": 360, "height": 780}, is_mobile=True, has_touch=True)
        mp = m.new_page()
        mp.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        mp.on("requestfailed", lambda r: failed.append(r.url))
        mp.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        mp.goto(url + "?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("""() => { const b = document.querySelector('[data-tab="rank"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(350)
        def mob_overflow():
            return mp.evaluate("""() => {
                const de = document.documentElement;
                const bad = [];
                document.querySelectorAll('#rankList .rank-row').forEach(row => {
                    const rr = row.getBoundingClientRect();
                    if (rr.right > 361 || rr.left < -1) bad.push(['row', row.getAttribute('data-open'), Math.round(rr.left), Math.round(rr.right)]);
                    const chip = row.querySelector('.rank-p100');
                    if (chip) {
                        const cr = chip.getBoundingClientRect();
                        if (cr.right > 361 || cr.left < -1) bad.push(['chip', row.getAttribute('data-open'), Math.round(cr.left), Math.round(cr.right)]);
                        chip.querySelectorAll('.rank-p100-i').forEach(it => {
                            const ir = it.getBoundingClientRect();
                            if (ir.right > 361 || ir.left < -1) bad.push(['item', row.getAttribute('data-open'), Math.round(ir.left), Math.round(ir.right)]);
                        });
                    }
                });
                return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 6), chips: document.querySelectorAll('#rankList .rank-p100').length };
            }""")
        ov = mob_overflow()
        check("모바일 360px 순위 행(일간) 가로 넘침 0·칩 583", ov["sw"] <= 361 and ov["cw"] <= 361 and not ov["bad"] and ov["chips"] == P100_N, ov)
        mp.screenshot(path=os.path.join(SHOTS, "v62_rank_360.png"))
        mp.evaluate("""() => { const b = document.querySelector('[data-rankcat="spicy"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(300)
        ovs = mob_overflow()
        check("모바일 360px 순위 행(맵기) 가로 넘침 0·칩 583", ovs["sw"] <= 361 and ovs["cw"] <= 361 and not ovs["bad"] and ovs["chips"] == P100_N, ovs)
        mp.evaluate("""() => { const a = document.querySelector('[data-rankcat="all"]'); if (a) a.click(); const c = document.querySelector('[data-ctry="JP"]'); if (c) c.click(); }""")
        mp.wait_for_timeout(300)
        ovj = mob_overflow()
        check("모바일 360px 순위 행(국가 JP) 가로 넘침 0", ovj["sw"] <= 361 and ovj["cw"] <= 361 and not ovj["bad"] and ovj["chips"] > 0, ovj)
        mp.evaluate("""() => { const a = document.querySelector('[data-ctry="ALL"]'); if (a) a.click(); const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        mp.wait_for_timeout(300)
        ovd = mp.evaluate("""() => { const de = document.documentElement; return { sw: de.scrollWidth, cw: de.clientWidth }; }""")
        check("모바일 360px 도감 화면 가로 넘침 0", ovd["sw"] <= 361 and ovd["cw"] <= 361, ovd)
        m.close()

        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("요청 실패 0", len(failed) == 0, failed[:3])
        check("4xx·5xx 응답 0", len(bad_status) == 0, bad_status[:3])

        browser.close()
    httpd.shutdown()
    print("\nSMOKE RESULT:", "PASS" if not fails else "FAIL %d: %s" % (len(fails), fails[:10]))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
