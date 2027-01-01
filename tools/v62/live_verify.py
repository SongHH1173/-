# -*- coding: utf-8 -*-
"""v62 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=62 · 푸터 v62 · 820장 · 신규 14종 카드/로컬 포스터 800×800 · 800종 돌파 배지 ·
순위 탭 행 100g당 지표 칩(정상/나트륨 null 칼로리만/PER100 없음 생략·7개국어·±% 전수 재검산) ·
도감 100g당 지표 583종·평균 397kcal·1,601mg · 모바일 360px 순위 행 넘침 0 ·
깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import math, re, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_IDS = ["homeplus-chunsam-jjajang-nonfried", "homeplus-leebong-jjamppong-nonfried",
           "nobrand-ramyeon-han-geureut", "cu-ganjjamppong-bokkeum-noodle",
           "samyang-swicy-buldak-big-cup-jp", "seicomart-toridashi-shio-soba",
           "seven-premium-kuro-mayu-tonkotsu", "seven-premium-gold-tomita-tonkotsu-gyokai",
           "seven-premium-wakame-asari-shio",
           "nomi-umami-beef-us", "nomi-golden-chicken-us", "nomi-tokyo-curry-us", "nomi-black-garlic-us",
           "nissin-th-korean-hot-chili-carbonara-cup"]
TOTAL = 820
P100_N = 583
KT, NT = 397, 1601
fails = []


def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        fails.append(name)


def delta_txt(v, avg):
    d = int(math.floor((v - avg) / avg * 100 + 0.5))
    if d == 0:
        return "±0%"
    return ("+" if d > 0 else "") + str(d) + "%"


def set_lang(page, code):
    page.click("#langCur")
    page.wait_for_timeout(120)
    page.click('#langMenu [data-lang="%s"]' % code)
    page.wait_for_timeout(500)


def open_detail(page, rid):
    page.evaluate("""(id) => { const b = document.querySelector('#grid [data-open="' + id + '"]'); if (b) b.click(); }""", rid)
    page.wait_for_timeout(320)
    return page.inner_text("#sheetInner")


def close_detail(page):
    page.click("#sheetInner .d-close")
    page.wait_for_timeout(150)


def tab(page, name):
    page.evaluate("""(t) => { const b = document.querySelector('[data-tab="' + t + '"]'); if (b) b.click(); }""", name)
    page.wait_for_timeout(350)


def rank_rows(page):
    return page.evaluate("""() => {
        const rows = Array.from(document.querySelectorAll('#rankList .rank-row'));
        const out = [];
        rows.forEach(r => {
            const chip = r.querySelector('.rank-p100');
            if (chip) out.push({
                id: r.getAttribute('data-open'),
                lbl: (chip.querySelector('.rank-p100-t') || {}).innerText || '',
                kcal: (chip.querySelector('[data-rankp100="kcal"]') || {}).innerText || '',
                na: (chip.querySelector('[data-rankp100="na"]') || {}).innerText || '',
                sep: !!chip.querySelector('.rank-p100-sep'),
                text: chip.innerText.replace(/\\s+/g, ' ').trim()
            });
        });
        return { rows: rows.length, chips: out.length, list: out };
    }""")


def main():
    try:
        r = urllib.request.urlopen(urllib.request.Request(BASE, headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
        check("HTTP 200", r.status == 200, r.status)
    except Exception as e:
        check("HTTP 200", False, e)

    errors, failed, bad_status = [], [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1360, "height": 1000})
        page = ctx.new_page()
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("requestfailed", lambda r: failed.append(r.url))
        page.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        page.on("dialog", lambda d: d.accept())
        resp = page.goto(BASE + "/?lang=ko", wait_until="load")
        page.wait_for_selector("#grid [data-open]")
        page.wait_for_timeout(600)

        check("문서 200", resp.status == 200 if resp else False, resp.status if resp else None)
        check("자산 ?v=62 (4곳)", page.content().count("?v=62") >= 4, page.content().count("?v=62"))
        check("푸터 v62", "v62" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 820장", n == TOTAL, n)
        check("분포 배지 800종 돌파", page.inner_text("#distBadge").strip() == "800종 돌파", page.inner_text("#distBadge"))
        grid_html = page.inner_html("#grid")
        for rid in NEW_IDS:
            ok = page.locator('#grid [data-open="%s"]' % rid).count() == 1 and ('src="images/%s.jpg"' % rid) in grid_html
            check("신규 카드·로컬 포스터 %s" % rid, ok)
        dims = page.evaluate("""async (ids) => {
            const out = [];
            for (const id of ids) {
                const im = new Image();
                await new Promise(r => { im.onload = r; im.onerror = r; im.src = 'images/' + id + '.jpg'; });
                out.push([id, im.naturalWidth, im.naturalHeight]);
            }
            return out;
        }""", NEW_IDS)
        baddim = [d for d in dims if d[1] != 800 or d[2] != 800]
        check("신규 14종 포스터 800×800", len(baddim) == 0, baddim[:3])
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)

        # 신규 상세
        t1 = open_detail(page, "homeplus-chunsam-jjajang-nonfried")
        check("이춘삼 건면 상세 370/1,800/748/333/1,622", all(k in t1 for k in ["370", "1,800", "748", "333", "1,622"]), t1[:160])
        close_detail(page)
        t2 = open_detail(page, "seicomart-toridashi-shio-soba")
        check("세이코마트 상세 252/1,729/158엔/420/2,882", all(k in t2 for k in ["252", "1,729", "158엔", "420", "2,882"]), t2[:160])
        close_detail(page)
        t3 = open_detail(page, "nomi-black-garlic-us")
        check("NOMI 블랙 갈릭 상세 $5.00/260/1,180/419/1,903", all(k in t3 for k in ["$5.00", "260", "1,180", "419", "1,903"]), t3[:160])
        close_detail(page)
        t4 = open_detail(page, "cu-ganjjamppong-bokkeum-noodle")
        has_p100 = page.evaluate("""() => !!document.querySelector('#sheetInner #per100')""")
        check("CU 간짬뽕볶음면 5,500원·미확인·PER100 없음", "5,500" in t4 and "미확인" in t4 and not has_p100, (t4[:120], has_p100))
        close_detail(page)
        t5 = open_detail(page, "nissin-th-korean-hot-chili-carbonara-cup")
        check("닛신 TH 컵 상세 ฿20/320/1,180/457/1,686", all(k in t5 for k in ["฿20", "320", "1,180", "457", "1,686"]), t5[:160])
        close_detail(page)

        # 도감 100g당 평균 패널(회귀)
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); }""")
        page.wait_for_timeout(300)
        pb = page.inner_text("#distBody")
        check("도감 100g당 평균 583종·397/1,601", "583종" in pb and "397" in pb and "1,601" in pb, pb[:180])
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') === 'true') b.click(); }""")
        page.wait_for_timeout(200)

        # 순위 탭 100g당 칩
        tab(page, "rank")
        rl = rank_rows(page)
        check("순위 탭(일간) 820행·칩 583", rl["rows"] == TOTAL and rl["chips"] == P100_N, (rl["rows"], rl["chips"]))
        by = {x["id"]: x for x in rl["list"]}
        c = by.get("homeplus-chunsam-jjajang-nonfried") or {}
        check("순위 칩 이춘삼 333kcal·1,622mg + ±%",
              "333" in c.get("kcal", "") and "1,622" in c.get("na", "") and c.get("sep") is True
              and delta_txt(333, KT) in c.get("kcal", "") and delta_txt(1622, NT) in c.get("na", ""), c.get("text"))
        c2 = by.get("mishi-eolkeun-cup") or {}
        check("순위 칩 나트륨 null → 칼로리만", c2.get("kcal", "").startswith("338") and c2.get("na", "") == "" and c2.get("sep") is False, c2.get("text"))
        check("순위 칩 PER100 없는 CU 생략", "cu-ganjjamppong-bokkeum-noodle" not in by)
        bad_delta = []
        for x in rl["list"]:
            m = re.search(r"([\d,]+)kcal", x["kcal"])
            if m and delta_txt(int(m.group(1).replace(",", "")), KT) not in x["kcal"]:
                bad_delta.append((x["id"], "kcal"))
            m2 = re.search(r"([\d,]+)mg", x["na"])
            if m2 and delta_txt(int(m2.group(1).replace(",", "")), NT) not in x["na"]:
                bad_delta.append((x["id"], "na"))
        check("순위 칩 ±% 전수 재검산 일치", len(bad_delta) == 0, bad_delta[:4])
        for period, lid in (("week", "주간"), ("month", "월간")):
            page.click('#segRank [data-period="%s"]' % period)
            page.wait_for_timeout(300)
            rp = rank_rows(page)
            check("순위 %s 820행·칩 583" % lid, rp["rows"] == TOTAL and rp["chips"] == P100_N, (rp["rows"], rp["chips"]))
        page.click('#segRank [data-period="day"]')
        page.wait_for_timeout(250)
        page.evaluate("""() => { const b = document.querySelector('[data-ctry="JP"]'); if (b) b.click(); }""")
        page.wait_for_timeout(350)
        rj = rank_rows(page)
        ctry_rows = page.locator("#rankList .rank-row.ctry-row").count()
        check("순위 국가별(JP) 820행·칩 583·국가 배지 행", rj["rows"] == TOTAL and rj["chips"] == P100_N and ctry_rows == TOTAL, (rj["rows"], rj["chips"], ctry_rows))
        page.evaluate("""() => { const b = document.querySelector('[data-ctry="ALL"]'); if (b) b.click(); }""")
        page.wait_for_timeout(300)
        page.click('[data-rankcat="spicy"]')
        page.wait_for_timeout(350)
        rs = rank_rows(page)
        heat_rows = page.locator("#rankList .rank-row.heat-row").count()
        check("순위 맵기 820행·칩 583", heat_rows == TOTAL and rs["chips"] == P100_N, (heat_rows, rs["chips"]))
        page.click('[data-rankcat="all"]')
        page.wait_for_timeout(300)

        # 7개국어
        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code, lbl in sLang.items():
            set_lang(page, code)
            tab(page, "rank")
            rr = rank_rows(page)
            leaks = [x["text"] for x in rr["list"] if re.search(r"[\uac00-\ud7a3]", x["text"])]
            ok_lbl = rr["list"] and rr["list"][0]["lbl"] == lbl and all(x["lbl"] == lbl for x in rr["list"][:15])
            check("%s 순위 칩 라벨 '%s'·한글 누출 0" % (code, lbl), rr["chips"] == P100_N and ok_lbl and not leaks, (rr["chips"], rr["list"][0]["lbl"] if rr["list"] else "", leaks[:2]))
            tab(page, "dex")
            open_detail(page, "homeplus-chunsam-jjajang-nonfried")
            dseg = page.evaluate("""() => { const d = document.querySelector('#sheetInner .d-desc'); return d ? d.innerText : ''; }""")
            dleak = re.findall(r"[\uac00-\ud7a3]+", dseg)
            cleak = re.findall(r"[\uac00-\ud7a3]+", page.inner_text("#grid"))
            check("%s 신규 상세·카드 한글 누출 0" % code, len(dseg) > 30 and not dleak and not cleak, (dleak[:2], cleak[:3]))
            close_detail(page)
            set_lang(page, "ko")
        tab(page, "dex")

        # 모바일 360px
        m = browser.new_context(viewport={"width": 360, "height": 780}, is_mobile=True, has_touch=True)
        mp = m.new_page()
        mp.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
        mp.on("requestfailed", lambda r: failed.append(r.url))
        mp.on("response", lambda r: bad_status.append((r.status, r.url)) if r.status >= 400 else None)
        mp.goto(BASE + "/?lang=ko", wait_until="load")
        mp.wait_for_selector("#grid [data-open]")
        mp.evaluate("""() => { const b = document.querySelector('[data-tab="rank"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(500)
        def mob():
            return mp.evaluate("""() => {
                const de = document.documentElement;
                const bad = [];
                document.querySelectorAll('#rankList .rank-row').forEach(row => {
                    const rr = row.getBoundingClientRect();
                    if (rr.right > 361 || rr.left < -1) bad.push(['row', row.getAttribute('data-open')]);
                    const chip = row.querySelector('.rank-p100');
                    if (chip) {
                        const cr = chip.getBoundingClientRect();
                        if (cr.right > 361 || cr.left < -1) bad.push(['chip', row.getAttribute('data-open')]);
                        chip.querySelectorAll('.rank-p100-i').forEach(it => {
                            const ir = it.getBoundingClientRect();
                            if (ir.right > 361 || ir.left < -1) bad.push(['item', row.getAttribute('data-open')]);
                        });
                    }
                });
                return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 5), chips: document.querySelectorAll('#rankList .rank-p100').length };
            }""")
        o1 = mob()
        check("모바일 360px 순위(일간) 넘침 0·칩 583", o1["sw"] <= 361 and o1["cw"] <= 361 and not o1["bad"] and o1["chips"] == P100_N, o1)
        mp.evaluate("""() => { const b = document.querySelector('[data-rankcat="spicy"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(400)
        o2 = mob()
        check("모바일 360px 순위(맵기) 넘침 0·칩 583", o2["sw"] <= 361 and o2["cw"] <= 361 and not o2["bad"] and o2["chips"] == P100_N, o2)
        mp.evaluate("""() => { const t = document.querySelector('[data-tab="dex"]'); if (t) t.click(); }""")
        mp.wait_for_timeout(400)
        od = mp.evaluate("""() => { const de = document.documentElement; return { sw: de.scrollWidth, cw: de.clientWidth }; }""")
        check("모바일 360px 도감 넘침 0", od["sw"] <= 361 and od["cw"] <= 361, od)
        m.close()

        page.wait_for_timeout(300)
        broken = page.evaluate("""() => Array.from(document.images).filter(im => im.complete && im.naturalWidth === 0).map(im => im.getAttribute('src'))""")
        check("깨진 이미지 0", len(broken) == 0, broken[:5])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("요청 실패 0", len(failed) == 0, failed[:3])
        check("4xx·5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        browser.close()
    print("\nLIVE RESULT:", "PASS" if not fails else "FAIL %d: %s" % (len(fails), fails[:10]))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
