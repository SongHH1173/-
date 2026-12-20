#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38 로컬 실렌더 스모크 — 517종 · 라면 올림픽 확장(봉지 246 · 컵 311 · 네임드 한국 베스트 32) ·
네임드 32강 고정 명단 완주 · 인기 32 모드(기록 32종 이상 쌓이면 열림) · 7개국어 · 콘솔 오류 0.

  LD_LIBRARY_PATH=/workspace/.browserlibs/root/usr/lib/x86_64-linux-gnu:/workspace/.libs/usr/lib/x86_64-linux-gnu \\
  python3 tests/v38_smoke.py
"""
import functools, http.server, os, socketserver, sys, threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)

SEEDS = ["shin", "shin-black", "jin-spicy", "jin-mild", "ansung", "neoguri", "jjapagetti", "samyang",
         "buldak", "carbonara", "bibim", "yeol", "chamkkae", "yukgaejang", "wangttukkeong", "teumsae",
         "jin-jjamppong", "samyang-buldak-bigcup", "ojingeo", "sarigomtang", "twigim-udon", "gimchi-sabal",
         "ottogi-ramyeon-bokki", "ottogi-cupnoodle-spicy", "snackmyeon", "mukpama", "jjawang", "baehongdong",
         "paldo-dosirak", "kokomen", "kan-jjamppong", "nagasaki"]
CAT_SIZES = {"all": 517, "soup": 324, "stir": 193, "bag": 246, "cup": 311, "named": 32}
LANG_EXPECT = {
    "ko": ("전체 라면", "봉지라면", "컵라면", "네임드 올림픽", "베스트 32", "인기 32", "한국에서 가장 대중적인"),
    "en": ("All ramen", "Bag ramen", "Cup ramen", "Named · Best 32", "Best 32", "Popular 32", "Korea's 32 most iconic"),
    "zh": ("全部拉面", "袋装拉面", "杯装拉面", "名人堂 · 韩国最佳32", "最佳32", "人气32", "韩国最有人气"),
    "ja": ("全ラーメン", "袋麺", "カップ麺", "ネームド・韓国ベスト32", "ベスト32", "人気32", "韓国で最も人気"),
    "th": ("ราเมนทั้งหมด", "บะหมี่ซอง", "บะหมี่ถ้วย", "เนมด์ · 32 ตำนานเกาหลี", "32 ที่สุด", "ยอดนิยม 32", "32 ราเมนเกาหลี"),
    "vi": ("Tất cả ramen", "Mì gói", "Mì ly", "Huyền thoại · Top 32 Hàn Quốc", "Top 32", "Phổ biến 32", "32 món mì"),
    "es": ("Todo el ramen", "Ramen en bolsa", "Ramen en vaso", "Named · Top 32 de Corea", "Mejores 32", "Populares 32", "Los 32 ramen"),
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


def play_bracket(page, expect_ids=None, stop_at_win=True):
    """한 경기씩 첫 카드를 눌러 결승까지. 경기에 나온 모든 카드 id를 모아 돌려준다."""
    seen = []
    for _ in range(60):
        if page.is_visible("#olyWin .oly-winname"):
            break
        cards = page.eval_on_selector_all("#olyPlay .oly-card", "e => e.map(x => x.dataset.oly)")
        if not cards:
            break
        seen.extend(cards)
        page.click("#olyPlay .oly-card")
        page.wait_for_timeout(70)
    return seen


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
        check("푸터 v38", "v38" in page.inner_text("#footNote"), page.inner_text("#footNote"))
        check("자산 ?v=38 (4곳 이상)", page.content().count("?v=38") >= 4, page.content().count("?v=38"))

        # 올림픽 탭: 카테고리 6종
        page.click('[data-tab="olympics"]')
        page.wait_for_selector('#olyCats [data-olycat="named"]')
        cats = page.eval_on_selector_all("#olyCats [data-olycat]", "e => e.map(x => x.dataset.olycat)")
        check("올림픽 종목 6종", cats == ["all", "soup", "stir", "bag", "cup", "named"], cats)
        for cid, cnt in CAT_SIZES.items():
            txt = page.inner_text('#olyCats [data-olycat="%s"]' % cid)
            check("종목 %s = %d종" % (cid, cnt), str(cnt) in txt, txt.replace("\n", " "))
        check("전체 선택 시 모드 숨김", not page.is_visible("#olyModes"))

        # 봉지라면: 246종 · 32/16/8강 모두 열림
        page.click('#olyCats [data-olycat="bag"]')
        page.wait_for_timeout(200)
        sizes = page.eval_on_selector_all("#olySizes [data-olysize]", "e => e.map(x => [x.dataset.olysize, !x.disabled])")
        check("봉지 32·16·8강 열림", sizes == [["32", True], ["16", True], ["8", True]], sizes)
        check("봉지 힌트 246종", "246" in page.inner_text("#olyHint"), page.inner_text("#olyHint"))
        page.click("#olyStart")
        page.wait_for_selector("#olyPlay .oly-card")
        check("봉지 32강 라운드 표시", page.inner_text("#olyPlay .oly-round").strip() == "32강", page.inner_text("#olyPlay .oly-round"))
        check("봉지 32강 1/16 경기", "1 / 16" in page.inner_text("#olyPlay .oly-prog"), page.inner_text("#olyPlay .oly-prog"))
        check("봉지 대진 카드 2장", page.eval_on_selector_all("#olyPlay .oly-card", "e => e.length") == 2)
        page.screenshot(path=os.path.join(SHOTS, "v38_bag_match.png"))
        page.click("#olyPlay [data-olyquit]")
        page.wait_for_selector("#olyHome:not([hidden])")

        # 컵라면: 311종 · 32강 열림
        page.click('#olyCats [data-olycat="cup"]')
        page.wait_for_timeout(200)
        check("컵 힌트 311종", "311" in page.inner_text("#olyHint"), page.inner_text("#olyHint"))
        check("컵 32강 버튼 열림", not page.is_disabled('#olySizes [data-olysize="32"]'))
        page.click("#olyStart")
        page.wait_for_selector("#olyPlay .oly-card")
        check("컵 32강 라운드 표시", page.inner_text("#olyPlay .oly-round").strip() == "32강", page.inner_text("#olyPlay .oly-round"))
        page.click("#olyPlay [data-olyquit]")
        page.wait_for_selector("#olyHome:not([hidden])")

        # 네임드 올림픽: 한국 대표 베스트 32 고정 명단
        page.click('#olyCats [data-olycat="named"]')
        page.wait_for_selector("#olyModes .oly-mode")
        check("네임드 모드 블록 표시", page.is_visible("#olyModes"))
        mtxt = page.inner_text("#olyModes")
        check("네임드 설명 표시", "한국에서 가장 대중적인 대표 라면 32종" in mtxt, mtxt.replace("\n", " ")[:80])
        check("베스트 32 선택됨", page.get_attribute('#olyModes [data-olymode="best"]', "aria-pressed") == "true")
        check("인기 32 잠김(초기 0/32)", page.is_disabled('#olyModes [data-olymode="popular"]') and "(지금 0/32)" in mtxt, mtxt.replace("\n", " ")[-40:])
        check("네임드 힌트", "고정 명단 32종" in page.inner_text("#olyHint"), page.inner_text("#olyHint"))
        page.screenshot(path=os.path.join(SHOTS, "v38_named_home.png"))
        page.click("#olyStart")
        page.wait_for_selector("#olyPlay .oly-card")
        check("네임드 32강 라운드 표시", page.inner_text("#olyPlay .oly-round").strip() == "32강", page.inner_text("#olyPlay .oly-round"))
        first = page.eval_on_selector_all("#olyPlay .oly-card", "e => e.map(x => x.dataset.oly)")
        check("네임드 첫 대진이 고정 명단에서", all(x in SEEDS for x in first), first)
        seen = play_bracket(page)
        page.wait_for_selector("#olyWin .oly-winname")
        wmeta = page.inner_text("#olyWin .oly-winmeta")
        wname = page.inner_text("#olyWin .oly-winname")
        check("네임드 우승 메타", "네임드 올림픽 · 32강 우승" in wmeta, wmeta)
        check("네임드 우승자는 명단 안", wname.strip() != "" and all(x in SEEDS for x in seen), wname)
        page.screenshot(path=os.path.join(SHOTS, "v38_named_win.png"))
        page.click("#olyWin [data-olyother]")
        page.wait_for_selector("#olyHome:not([hidden])")
        hist = page.inner_text("#olyHist")
        check("네임드 우승 기록 표시", "네임드 · 32강" in hist, hist.replace("\n", " ")[:90])
        check("기록 1회 쌓여 1/32", "(지금 1/32)" in page.inner_text("#olyModes"), page.inner_text("#olyModes").replace("\n", " ")[-30:])

        # 인기 32 모드: 누적 기록 32종 이상일 때 열림 (우승 32종 + TOP5 2종 심고 새로고침)
        page.evaluate("""(seeds) => {
            const key = 'ramenDex:v3';
            const st = JSON.parse(localStorage.getItem(key) || '{}');
            const hist = [];
            let at = Date.now();
            seeds.forEach(id => hist.push({ w: id, n: { ko: id, en: id }, c: 'named', s: 32, at: at-- }));
            st.olympics = { history: hist };
            st.top5 = ['shin-red', 'buldak-smallcup'];
            localStorage.setItem(key, JSON.stringify(st));
        }""", SEEDS)
        page.reload(wait_until="load")
        page.wait_for_selector("#grid [data-open]")
        page.click('[data-tab="olympics"]')
        page.wait_for_selector('#olyCats [data-olycat="named"]')
        page.click('#olyCats [data-olycat="named"]')
        page.wait_for_selector("#olyModes .oly-mode")
        check("인기 32 해금(32/32)", not page.is_disabled('#olyModes [data-olymode="popular"]'), page.inner_text("#olyModes").replace("\n", " ")[-40:])
        check("잠금 문구 사라짐", "(지금" not in page.inner_text("#olyModes"), page.inner_text("#olyModes").replace("\n", " ")[-40:])
        page.click('#olyModes [data-olymode="popular"]')
        page.wait_for_timeout(200)
        check("인기 32 선택됨", page.get_attribute('#olyModes [data-olymode="popular"]', "aria-pressed") == "true")
        check("인기 32 힌트", "32종 중 32강" in page.inner_text("#olyHint"), page.inner_text("#olyHint"))
        page.click("#olyStart")
        page.wait_for_selector("#olyPlay .oly-card")
        seen_pop = play_bracket(page)
        page.wait_for_selector("#olyWin .oly-winname")
        uniq = set(seen_pop)
        check("인기 32 대진 32종 전부", len(uniq) == 32, len(uniq))
        check("인기 32 = 득표 상위 32종(고정 명단과 일치)", uniq == set(SEEDS), sorted(set(SEEDS) - uniq)[:3])
        check("점수 낮은 2종(신라면 더 레드·불닭 소컵) 제외", "shin-red" not in uniq and "buldak-smallcup" not in uniq)
        check("인기 32 우승 메타", "네임드 올림픽 · 32강 우승" in page.inner_text("#olyWin .oly-winmeta"))
        page.click("#olyWin [data-olyother]")
        page.wait_for_selector("#olyHome:not([hidden])")

        # 7개국어: 종목·모드·설명·힌트 번역 + 비한국어 올림픽 화면 한글 누출 0
        for code in ["ko", "en", "zh", "ja", "th", "vi", "es"]:
            if code != "ko":
                page.click("#langCur")
                page.wait_for_timeout(120)
                page.click('#langMenu [data-lang="%s"]' % code)
                page.wait_for_timeout(320)
            exp = LANG_EXPECT[code]
            cats_txt = page.inner_text("#olyCats")
            modes_txt = page.inner_text("#olyModes")
            hint_txt = page.inner_text("#olyHint")
            check(code + " 종목 라벨(전체·봉지·컵·네임드)",
                  all(x in cats_txt for x in (exp[0], exp[1], exp[2], exp[3])), cats_txt.replace("\n", " ")[:100])
            check(code + " 모드 라벨·설명", all(x in modes_txt for x in (exp[4], exp[5], exp[6])), modes_txt.replace("\n", " ")[:80])
            check(code + " 힌트 번역", len(hint_txt.strip()) > 0 and hint_txt.strip() != "olyNamedHint")
            if code != "ko":
                leak = page.evaluate("""() => {
                    const el = document.querySelector('#view-olympics');
                    const m = String(el.innerText || '').match(/[\\uac00-\\ud7a3]+/g);
                    return m ? Array.from(new Set(m)).slice(0, 8) : [];
                }""")
                check(code + " 올림픽 화면 한글 누출 0", len(leak) == 0, leak)
            if code == "en":
                page.screenshot(path=os.path.join(SHOTS, "v38_en_olympics.png"))
        page.click("#langCur")
        page.wait_for_timeout(120)
        page.click('#langMenu [data-lang="ko"]')
        page.wait_for_timeout(300)

        broken = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('img').forEach(im => { if (im.complete && im.naturalWidth === 0) out.push(im.getAttribute('src')); });
            return out;
        }""")
        check("깨진 이미지 0", len(broken) == 0, broken[:3])
        check("콘솔 오류 0", len(errors) == 0, errors[:3])
        check("실패 요청 0", len(failed) == 0, failed[:3])
        check("4xx/5xx 응답 0", len(bad_status) == 0, bad_status[:3])
        print("  shot:", os.path.join(SHOTS, "v38_named_home.png"))
        browser.close()
    httpd.shutdown()
    print("\nRESULT:", "PASS" if not fails else "FAIL " + str(fails))
    sys.exit(0 if not fails else 1)


main()
