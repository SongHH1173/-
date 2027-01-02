# -*- coding: utf-8 -*-
"""v64 라이브 실측 — https://ten-gilt-86.vercel.app
HTTP 200 · ?v=64 · 푸터 v64 · 847장 · 신규 13종 카드/로컬 포스터 800×800 · 800종 돌파 배지 ·
‘나만의 TOP 5’ 담기 선택창 후보 행 100g당 지표 칩(정상/나트륨 null 칼로리만/PER100 없음 생략·신규 종·7개국어·±% 재검산) ·
도감 100g당 지표 607종·평균 398kcal·1,613mg · 모바일 360px 선택창·도감 넘침 0 ·
깨진 이미지 0 · 콘솔 오류 0 · 실패 요청 0 · 4xx/5xx 0.
"""
import math, re, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = "https://ten-gilt-86.vercel.app"
NEW_KR = ["gs25-imat-iya-ramyeon", "gs25-real-price-beef-ramyeon",
          "nongshim-corn-cheese-myeon", "nongshim-mini-cup-katsuo-udon"]
NEW_JP = ["myojo-ippeichan-tarutaru-ebifry", "myojo-bekkaku-megami-nagoya-taiwan",
          "myojo-hanryu-gekikara-carbo", "myojo-ippeichan-kogashi-garlic-tamari"]
NEW_OV = ["vedan-weiweimian-malatang", "weilih-zhenshuang-garlic-shrimp",
          "mama-oriental-kitchen-chilli-carbonara", "nissin-hk-cup-noodle-tom-yum-goong",
          "haohao-premium-tom-chua-cay-vn"]
NEW_IDS = NEW_KR + NEW_JP + NEW_OV
TOTAL = 847
P100_N = 607
KT, NT = 398, 1613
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


def open_picker(page):
    page.evaluate("""() => { const p = document.querySelector('#t5Picker'); if (p && p.hidden) { const a = document.querySelector('#t5Add'); if (a) a.click(); } }""")
    page.wait_for_timeout(300)


def close_picker(page):
    page.evaluate("""() => { const c = document.querySelector('#t5PickClose'); if (c && c.offsetParent !== null) c.click(); }""")
    page.wait_for_timeout(200)


def clear_top5(page):
    page.evaluate("""() => {
        const st = JSON.parse(localStorage.getItem('ramenDex:v3') || '{}');
        if (st.top5 && st.top5.length) { const b = document.querySelector('#t5Clear'); if (b && !b.disabled) b.click(); }
    }""")
    page.wait_for_timeout(250)


def picker_rows(page):
    return page.evaluate("""() => {
        const rows = Array.from(document.querySelectorAll('#t5PickerList .t5-pk'));
        const out = [];
        rows.forEach(r => {
            const chip = r.querySelector('.t5-pk-p100');
            if (!chip) { out.push({id: r.getAttribute('data-t5pick'), chip: false}); return; }
            out.push({
                id: r.getAttribute('data-t5pick'), chip: true,
                html: chip.outerHTML,
                text: chip.innerText.replace(/\\s+/g, ' ').trim(),
                lbl: (chip.querySelector('.t5-pk-p100-t') || {}).innerText || '',
                kcal: (chip.querySelector('[data-t5pkp100="kcal"]') || {}).innerText || '',
                na: (chip.querySelector('[data-t5pkp100="na"]') || {}).innerText || '',
                sep: !!chip.querySelector('.t5-pk-p100-sep'),
                inMain: !!(r.querySelector('.t5-pk-main .t5-pk-p100')),
                afterSub: !!(r.querySelector('.t5-pk-sub + .t5-pk-p100'))
            });
        });
        return { rows: rows.length, list: out };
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
        check("자산 ?v=64 (4곳)", page.content().count("?v=64") >= 4, page.content().count("?v=64"))
        check("푸터 v64", "v64" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        n = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
        check("도감 847장", n == TOTAL, n)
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
        check("신규 13종 포스터 800×800", len(baddim) == 0, baddim[:3])
        hot = page.evaluate("""() => Array.from(document.querySelectorAll('#grid img')).filter(im => /^https?:/i.test(im.getAttribute('src')||'')).length""")
        check("그리드 외부 핫링크 0", hot == 0, hot)

        t1 = open_detail(page, "gs25-imat-iya-ramyeon")
        check("GS25 그래! 이맛이야 상세 495/1,810/1,800/450/1,645", all(k in t1 for k in ["495", "1,810", "1,800", "450", "1,645"]), t1[:160])
        close_detail(page)
        t2 = open_detail(page, "myojo-ippeichan-tarutaru-ebifry")
        check("명성 타르타르 에비후라이 상세 791/2,987/358엔/439/1,659", all(k in t2 for k in ["791", "2,987", "358엔", "439", "1,659"]), t2[:160])
        close_detail(page)
        t3 = open_detail(page, "vedan-weiweimian-malatang")
        check("웨이단 마라탕탕면 상세 365/1,789/NT$14/456/2,236", all(k in t3 for k in ["365", "1,789", "NT$14", "456", "2,236"]), t3[:160])
        close_detail(page)
        t4 = open_detail(page, "haohao-premium-tom-chua-cay-vn")
        check("하오하오 프리미엄 상세 361/1,786/8,200₫/420/2,077", all(k in t4 for k in ["361", "1,786", "8,200₫", "420", "2,077"]), t4[:160])
        close_detail(page)
        t5 = open_detail(page, "weilih-zhenshuang-garlic-shrimp")
        has_p100 = page.evaluate("""() => !!document.querySelector('#sheetInner #per100')""")
        check("웨이리 真爽 蒜頭蝦 상세 NT$15·미확인·PER100 없음", "NT$15" in t5 and "미확인" in t5 and not has_p100, (t5[:120], has_p100))
        close_detail(page)

        # 도감 100g당 평균 패널(회귀)
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') !== 'true') b.click(); }""")
        page.wait_for_timeout(300)
        pb = page.inner_text("#distBody")
        check("도감 100g당 평균 607종·398/1,613", "607종" in pb and "398" in pb and "1,613" in pb, pb[:180])
        page.evaluate("""() => { const b = document.querySelector('[data-distp100="1"]'); if (b && b.getAttribute('aria-expanded') === 'true') b.click(); }""")
        page.wait_for_timeout(200)

        # v64: 나만의 TOP 5 담기 선택창 후보 행 100g당 지표 칩
        tab(page, "top5")
        clear_top5(page)
        open_picker(page)
        pr = picker_rows(page)
        by = {x["id"]: x for x in pr["list"]}
        r1 = by.get("seven-select-squid-alive-bokkeum-myeon") or {}
        check("선택창 행 칩 복합 402kcal·1,140mg + ±%",
              r1.get("chip") and "402" in r1.get("kcal", "") and "1,140" in r1.get("na", "")
              and delta_txt(402, KT) in r1.get("kcal", "") and delta_txt(1140, NT) in r1.get("na", "")
              and r1.get("sep") is True and r1.get("inMain") and r1.get("afterSub") and r1.get("lbl") == "100g당", r1.get("text"))
        r2 = by.get("mishi-eolkeun-cup") or {}
        check("선택창 행 칩 나트륨 null → 칼로리만·구분점 없음",
              r2.get("chip") and r2.get("kcal", "").startswith("338") and delta_txt(338, KT) in r2.get("kcal", "")
              and r2.get("na", "") == "" and r2.get("sep") is False, r2.get("text"))
        r3 = by.get("cu-ganjjamppong-bokkeum-noodle") or {}
        check("선택창 행 PER100 없음 → 칩 생략", r3.get("chip") is False, r3)
        rn = by.get("gs25-imat-iya-ramyeon") or {}
        check("선택창 행 신규 종 450kcal·1,645mg + ±%",
              rn.get("chip") and "450" in rn.get("kcal", "") and "1,645" in rn.get("na", "")
              and delta_txt(450, KT) in rn.get("kcal", "") and delta_txt(1645, NT) in rn.get("na", ""), rn.get("text"))
        close_picker(page)

        sLang = {"en": "per 100 g", "zh": "每100克", "ja": "100gあたり", "th": "ต่อ 100 กรัม", "vi": "Mỗi 100 g", "es": "Por 100 g"}
        for code, lbl in sLang.items():
            set_lang(page, code)
            tab(page, "top5")
            open_picker(page)
            tl = picker_rows(page)
            tby = {x["id"]: x for x in tl["list"]}
            x1 = tby.get("seven-select-squid-alive-bokkeum-myeon") or {}
            chip_html = page.evaluate("""() => { const c = document.querySelector('#t5PickerList .t5-pk-p100'); return c ? c.closest('.t5-pk').innerHTML : ''; }""")
            leaks = re.findall(r"[\uac00-\ud7a3]+", chip_html)
            check("%s 선택창 행 칩 라벨 '%s'·한글 누출 0" % (code, lbl),
                  x1.get("chip") and x1.get("lbl") == lbl and not leaks and "402" in x1.get("kcal", "") and "1,140" in x1.get("na", ""),
                  (x1.get("lbl"), leaks[:2]))
            close_picker(page)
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
        mp.evaluate("""() => { const b = document.querySelector('[data-tab="top5"]'); if (b) b.click(); }""")
        mp.wait_for_timeout(400)
        clear_top5(mp)
        open_picker(mp)
        mp.evaluate("""() => { const q = document.querySelector('#t5q'); if (q) { q.value = '해물'; q.dispatchEvent(new Event('input', {bubbles:true})); } }""")
        mp.wait_for_timeout(350)
        ov = mp.evaluate("""() => {
            const de = document.documentElement;
            const bad = [];
            document.querySelectorAll('#t5PickerList .t5-pk').forEach(row => {
                const rr = row.getBoundingClientRect();
                if (rr.right > 361 || rr.left < -1) bad.push(['row', row.getAttribute('data-t5pick')]);
                const chip = row.querySelector('.t5-pk-p100');
                if (chip) {
                    const cr = chip.getBoundingClientRect();
                    if (cr.right > 361 || cr.left < -1) bad.push(['chip', row.getAttribute('data-t5pick')]);
                    chip.querySelectorAll('.t5-pk-p100-i').forEach(it => {
                        const ir = it.getBoundingClientRect();
                        if (ir.right > 361 || ir.left < -1) bad.push(['item', row.getAttribute('data-t5pick')]);
                    });
                }
            });
            return { sw: de.scrollWidth, cw: de.clientWidth, bad: bad.slice(0, 5), chips: document.querySelectorAll('#t5PickerList .t5-pk-p100').length };
        }""")
        check("모바일 360px 선택창 행 넘침 0·칩 표시", ov["sw"] <= 361 and ov["cw"] <= 361 and not ov["bad"] and ov["chips"] >= 1, ov)
        mp.evaluate("""() => { const q = document.querySelector('#t5q'); if (q) { q.value = ''; q.dispatchEvent(new Event('input', {bubbles:true})); } }""")
        mp.wait_for_timeout(300)
        ov2 = mp.evaluate("""() => { const de = document.documentElement; return { sw: de.scrollWidth, cw: de.clientWidth }; }""")
        check("모바일 360px 선택창 전체 목록 넘침 0", ov2["sw"] <= 361 and ov2["cw"] <= 361, ov2)
        close_picker(mp)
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
