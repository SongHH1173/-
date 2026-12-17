#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""헤드리스 Chromium으로 ramen-web을 실제 렌더링해 검증한다.

  1) 로컬 모드(config 비어 있음): v8과 같은 UI/동작 + 콘솔 오류 없음
  2) 클라우드 모드(config 채움 + 가짜 Supabase SDK): 로그인·조회·CRUD·관리자 승인

  python3 tests/browser_test.py
결과 PNG는 기본으로 <workspace>/browser/ 에 저장한다.
"""
import http.server, json, os, re, socket, socketserver, struct, sys, threading, time, functools, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
SHOTS = os.environ.get("RAMEN_SHOTS", os.path.join(os.path.dirname(WEB), "browser"))
os.makedirs(SHOTS, exist_ok=True)


# 이번 확장(90 → 124 → 137종)에서 새로 넣은 항목. 포스터가 실제로 로드되는지 검증한다.
def new_items_from_app():
    src = open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    out = []
    for rid in NEW_ITEM_IDS:
        m = re.search(r'id:"%s"' % re.escape(rid), src)
        if not m:
            continue
        p = re.search(r'posterUrl:"([^"]+)"', src[m.end():m.end() + 600])
        if p:
            out.append({"id": rid, "poster": p.group(1)})
    return out


NEW_ITEM_IDS = ["shin-toomba-big", "baehongdong-big", "gamjatang-big", "gamja-spicy-big",
                "cupnoodle-vietnam", "light-cupnoodle-yeoldak", "jin-slight-smallcup",
                "cj-kkudeok-chicken", "themisik-bibim-cup", "wow-saewoo-smallcup", "ottogi-chu-ramyeon",
                "shin-geonmyeon", "shin-geonmyeon-cup", "soon-veggie", "baehongdong-makguksu",
                "rappokguri", "olive-jjapagetti", "noodlefit-saewootang",
                "noodlefitw-maratang", "noodlefitw-jjamppong", "shin-toomba", "shin-tomyum",
                "buldak-cheese", "buldak-extreme", "buldak-curry", "buldak-mala", "buldak-corn",
                "buldak-yakisoba", "snackmyeon", "bodeul-cheese", "mayeol", "jjasullang",
                "sunhuchu-sagol", "ari-bongole", "ari-truffle-bulgogi", "ari-gochujang-butter",
                "ari-huchu-rabokki", "ari-gim-original", "ari-gim-spicy", "paldo-dosirak",
                "volcano-kkokko", "mishi-eolkeun-cup", "mishi-dambak-cup", "mishi-ojingeo-cup",
                # v12 (124 -> 137)
                "ottogi-cupnoodle-spicy", "ottogi-cupnoodle-udon", "ottogi-cupnoodle-rose",
                "nongshim-jjapagetti-beombeok", "nongshim-dongji-bibim", "nongshim-sacheon-jjapagetti",
                "nongshim-uyuktang-big", "nongshim-saewootang-big", "nongshim-jjapagetti-big",
                "ottogi-ramyeon-bokki", "ottogi-yeolgwang-rabokki", "paldo-marawang-bibim",
                "paldo-kingttukkeong",
                # v13 (137 -> 149)
                "yukgaejang-bag", "thehot-yeol", "royal", "dongdaemun-dakhanmari",
                "snackmyeon-nurungji", "baehongdong-kalbim", "paldo-rabokki", "wang-rabokki",
                "foody-ganjang-bibim", "samgyetang-sabal", "budae-sabal", "gomtang-sabal",
                # v14 (149 -> 162)
                "jin-slight", "noodlefit-yuk", "noodlefit-kimchi", "noodlefit-udon",
                "nongshim-big-bowl", "yukgaejang-big", "myeolchi-kalguksu-cup", "neoguri-soon",
                "neoguri-angry", "myeolchi-kalguksu", "eolkeun-jang-kalguksu",
                "wow-saewoo-jjamppong", "harim-ganjang-bibim",
                # v15 (162 -> 173)
                "nongshim-gumi", "nongshim-samgyetang", "paldo-zero-bibim",
                "paldo-volcano-carbonara", "paldo-jjajang-wang", "paldo-jjamppong-wang",
                "paldo-daewang", "ottogi-wow-gogi", "cj-ssamjang",
                "gs25-omori-kimchizz", "paldo-yangban-miyeok",
                # v16 (173 -> 184)
                "segyeong-clam", "segyeong-beef", "sevenselect-ibiga", "seven-ulleung",
                "cu-cheatkey-cream", "cu-cheatkey-saewutang", "emart24-im-e-saewoo",
                "baek-ramyeon", "baek-gogijjamppong", "paldo-winter-bibim", "gs25-omori-kimchi",
                # v17 (184 -> 195)
                "nongshim-bokkeum-neoguri", "nongshim-mayo-neoguri", "paldo-bibim-blue",
                "harim-yuni-jajang", "ottogi-mayo-jjajang", "ottogi-cheese-bokki",
                "ottogi-jjajang-cheese", "ottogi-spaghetti-cup", "paldo-kimchi-wangttukkeong",
                "nongshim-neoguri-big", "harim-daepa-yukgaejang",
                # v18 (195 -> 206), v19 (206 -> 300)
                "nongshim-shin-bigbowl", "samyang-nagasaki-bigcup", "nongshim-matjjamppong",
                "ottogi-jin-bigcup", "samyang-buldak-bigcup", "paldo-bibim-cup",
                "ottogi-odongtong-bigbowl", "ottogi-yukgaejang-bigcup",
                "nongshim-ojingeo-bigbowl", "paldo-kimchi-dosirak", "ottogi-curry-cup",
                # v20 (300 -> 308), v21 (308 -> 314: 중복 1건 정리 + 7종 추가)
                "deep-carbone-jinjjamppong", "jinmilmyeon", "harim-songtan", "saengsaeng-sintumba",
                "tanggle-shrimp-bigcup", "shin-rose-big", "rose-bigcup", "baekje-kimchi-cup58",
                # v21 (308 -> 314)
                "samyang-1963-pagaejang", "tanggle-basil-bag", "tanggle-mushroom-bag",
                "tanggle-garlic-bag", "tanggle-basil-bigcup", "pulmuone-jjajang-gochu",
                "pulmuone-seoul-jjajang",
                # v24 (332 -> 421)
                "soon-ansung", "saengsaeng-napjak-tteokbokki", "udon-sagol-gomtang", "hamhung-bibim",
                "jinjja-jjolmyeon", "mashullang-maratang", "mashullang-maraxiangguo", "yeol-tteokbokki",
                "cupnoodle-highprotein-maraxiangguo", "royal-cup"]

from playwright.sync_api import sync_playwright


def make_test_png(path, w=96, h=72):
    """사진 제보 업로드용 작은 PNG를 만든다 (canvas 리사이즈 경로를 실제로 태운다)."""
    rows = b""
    for y in range(h):
        rows += b"\x00" + bytes([(x * 3 + y * 2) % 256 for x in range(w) for _ in range(3)])
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) +
           chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return path


TEST_PNG = make_test_png(os.path.join(SHOTS, "report-photo.png"))

FAILS = []
CHECKS = [0]


def check(name, cond, detail=""):
    CHECKS[0] += 1
    if not cond:
        FAILS.append("%s %s" % (name, ("- " + str(detail)) if detail else ""))
        print("  FAIL", name, detail)
    else:
        print("  ok  ", name)


def serve():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WEB)
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def new_page(browser, cloud=False):
    ctx = browser.new_context(viewport={"width": 430, "height": 932}, device_scale_factor=2,
                              locale="ko-KR", timezone_id="Asia/Seoul")
    if cloud:
        ctx.add_init_script(path=os.path.join(HERE, "fake_supabase.js"))
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append("pageerror: %s" % e))
    page.on("console", lambda m: errors.append("console.%s: %s" % (m.type, m.text)) if m.type == "error" else None)
    return ctx, page, errors


CONFIG_CLOUD = """window.RAMEN_CONFIG = {
  SUPABASE_URL: "https://fake-project.supabase.co",
  SUPABASE_ANON_KEY: "fake-anon-key-0123456789abcdefghij",
  SITE_URL: ""
};
"""


def run_local(browser, base):
    print("\n[1] 로컬 모드 (config 비어 있음)")
    ctx, page, errors = new_page(browser, cloud=False)
    page.add_init_script("window.RAMEN_TODAY = '2026-12-09';")  # 신제품 배지 검사 고정 날짜
    page.goto(base + "/index.html", wait_until="load")
    page.wait_for_selector("#grid [data-open]", timeout=15000)
    check("421종 렌더", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 421,
          page.eval_on_selector_all("#grid [data-open]", "els => els.length"))
    check("hero 표시", len(page.inner_text("#heroName")) > 1, page.inner_text("#heroName"))
    check("순위 행", page.eval_on_selector_all("#rankList .rank-row", "e => e.length") == 421)
    check("청원 7종", page.eval_on_selector_all("#petList .pet-card", "e => e.length") == 7)
    check("가격 행", page.eval_on_selector_all("#priceList .pr-row", "e => e.length") > 20)
    check("계정 버튼 = 로컬 모드", "로컬" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))
    check("로컬: 관리자 버튼 노출(PIN 체험)", page.is_visible("#openAdmin"))
    check("개발자에게 한마디 버튼", page.is_visible("#fbOpen"), page.inner_text("#fbOpen"))

    # 신규 34종 포스터가 브라우저에서 실제로 로드되는지 (앱과 같은 referrerpolicy로)
    posters = {it["id"]: it["poster"] for it in new_items_from_app() if it["id"] in NEW_ITEM_IDS}
    check("신규 항목 포스터 URL 수집", len(posters) == len(NEW_ITEM_IDS), len(posters))
    loaded = page.evaluate("""async (urls) => {
        const out = [];
        for (const u of urls) {
          out.push(await new Promise((res) => {
            const im = new Image();
            im.referrerPolicy = 'no-referrer';
            im.onload = () => res({ u, ok: im.naturalWidth > 0, w: im.naturalWidth });
            im.onerror = () => res({ u, ok: false, w: 0 });
            im.src = u;
            setTimeout(() => res({ u, ok: false, w: -1 }), 15000);
          }));
        }
        return out;
    }""", list(posters.values()))
    bad = [r for r in loaded if not r["ok"]]
    check("신규 포스터 이미지 로드(%d종)" % len(NEW_ITEM_IDS), len(bad) == 0, bad[:4])

    # 출시 90일 이내 신제품 배지 (RAMEN_TODAY 고정)
    check("신제품 배지", page.eval_on_selector_all('#grid [data-open="neoguri-mayobokkeum"] .p-new',
                                               "e => e.length") == 1)
    check("신제품 배지 v14 (하림 간장비빔면)", page.eval_on_selector_all('#grid [data-open="harim-ganjang-bibim"] .p-new',
                                                          "e => e.length") == 1)
    page.click('#grid [data-open="harim-ganjang-bibim"]')
    page.wait_for_selector("#sheet.open")
    price_txt = page.inner_text("#priceWrap")
    check("가격 미공개 표시", "미공개" in price_txt and "0원" not in price_txt, price_txt[:80])
    page.click(".d-close")


    # v16: 최근 본 라면 (상세를 연 항목이 도감 위에 쌓인다)
    check("최근 본 라면 줄 표시", page.is_visible("#recent"), page.get_attribute("#recent", "hidden"))
    check("최근 본 라면 1종", page.eval_on_selector_all("#recentRow [data-recent]", "e => e.length") == 1,
          page.eval_on_selector_all("#recentRow [data-recent]", "e => e.length"))
    check("최근 본 저장 키", "harim-ganjang-bibim" in (page.evaluate("localStorage.getItem('ramenDex:recent:v1')") or ""),
          page.evaluate("localStorage.getItem('ramenDex:recent:v1')"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-recent.png"))
    page.click('#recentRow [data-recent="harim-ganjang-bibim"]')
    page.wait_for_selector("#sheet.open")
    check("최근 본 라면에서 상세 열기", "하림 간장비빔면" in page.inner_text("#sheetInner"),
          page.inner_text("#sheetInner .d-name") if page.query_selector("#sheetInner .d-name") else "")
    page.click(".d-close")
    page.click("#recentClear")
    page.wait_for_timeout(120)
    check("최근 본 지우기", page.get_attribute("#recent", "hidden") is not None,
          page.get_attribute("#recent", "hidden"))
    check("최근 본 저장 비움", page.evaluate("localStorage.getItem('ramenDex:recent:v1')") == "[]",
          page.evaluate("localStorage.getItem('ramenDex:recent:v1')"))

    # v20: 같은 라면의 다른 형태 칩 (진라면 매운맛 ↔ 큰컵 ↔ 소컵)
    page.click('#grid [data-open="jin-spicy"]')
    page.wait_for_selector("#sheet.open")
    chips = page.eval_on_selector_all("#sheetInner .sib-chip", "e => e.map(x => x.dataset.sib)")
    check("다른 형태 칩 2개", len(chips) == 2, chips)
    check("다른 형태 칩 라벨", "큰컵" in page.inner_text("#sheetInner .d-sib"),
          page.inner_text("#sheetInner .d-sib")[:60])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-sibchips.png"))
    if "ottogi-jin-bigcup" in chips:
        page.click('#sheetInner [data-sib="ottogi-jin-bigcup"]')
        page.wait_for_timeout(120)
        check("다른 형태 칩으로 이동", "큰컵" in page.inner_text("#dTitle"), page.inner_text("#dTitle"))
    page.click(".d-close")

    # v20: 신규 8종 포스터가 로컬 파일로 연결됐는지
    check("v20 신규 포스터 로컬 연결",
          page.eval_on_selector_all('#grid [data-open="jinmilmyeon"] img', "e => e.length ? e[0].getAttribute('src').indexOf('images/') >= 0 : false"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-dex.png"))

    # v18: 최근 검색어 칩 (입력 후 잠깐 멈추면 저장 → 누르면 재검색 → 개별/전체 삭제)
    page.fill("#q", "신라면")
    page.wait_for_timeout(1300)
    check("최근 검색어 줄 표시", page.is_visible("#searchHist"), page.get_attribute("#searchHist", "hidden"))
    check("최근 검색어 1개", page.eval_on_selector_all("#searchHistRow [data-hist]", "e => e.length") == 1,
          page.eval_on_selector_all("#searchHistRow [data-hist]", "e => e.length"))
    check("최근 검색어 저장", "신라면" in (page.evaluate("localStorage.getItem('ramenDex:searchhist:v1')") or ""),
          page.evaluate("localStorage.getItem('ramenDex:searchhist:v1')"))
    page.click("#qClear")
    page.wait_for_timeout(120)
    check("검색 지워도 최근 검색어 유지", page.is_visible("#searchHist"))
    page.click('#searchHistRow [data-hist="신라면"]')
    page.wait_for_timeout(150)
    check("최근 검색어 누르면 재검색", page.input_value("#q") == "신라면" and
          page.eval_on_selector_all("#grid [data-open]", "e => e.length") < 421,
          page.input_value("#q"))
    check("최근 검색어 누르면 개수 유지", page.eval_on_selector_all("#searchHistRow [data-hist]", "e => e.length") == 1)
    page.click('#searchHistRow [data-histdel="신라면"]')
    page.wait_for_timeout(120)
    check("최근 검색어 개별 삭제", page.get_attribute("#searchHist", "hidden") is not None and
          page.evaluate("localStorage.getItem('ramenDex:searchhist:v1')") == "[]",
          page.evaluate("localStorage.getItem('ramenDex:searchhist:v1')"))
    page.fill("#q", "컵라면")
    page.wait_for_timeout(1300)
    check("두 번째 검색어 저장", page.eval_on_selector_all("#searchHistRow [data-hist]", "e => e.length") == 1,
          page.eval_on_selector_all("#searchHistRow [data-hist]", "e => e.length"))
    page.click("#searchHistClear")
    page.wait_for_timeout(120)
    check("최근 검색어 전체 삭제", page.get_attribute("#searchHist", "hidden") is not None,
          page.evaluate("localStorage.getItem('ramenDex:searchhist:v1')"))
    page.click("#qClear")
    page.wait_for_timeout(120)

    # v18: 상세 시트 조리 팁 배지 (컵 국물=뜨거운 물, 컵 볶음·비빔=물 버리기)
    page.click('#grid [data-open="ottogi-curry-cup"]')
    page.wait_for_selector("#sheet.open")
    check("조리 팁 배지 · 컵 전자레인지", "전자레인지" in page.inner_text("#sheetInner .tag-cook"),
          page.inner_text("#sheetInner .tag-cook"))
    page.click(".d-close")
    page.click('#grid [data-open="nongshim-ojingeo-bigbowl"]')
    page.wait_for_selector("#sheet.open")
    check("조리 팁 배지 · 컵 국물", "뜨거운 물" in page.inner_text("#sheetInner .tag-cook"),
          page.inner_text("#sheetInner .tag-cook"))
    page.click(".d-close")
    page.click('#grid [data-open="paldo-bibim-cup"]')
    page.wait_for_selector("#sheet.open")
    check("조리 팁 배지 · 컵 비빔", "물 버리고" in page.inner_text("#sheetInner .tag-cook"),
          page.inner_text("#sheetInner .tag-cook"))
    page.click(".d-close")

    # v13: 제조사 필터 + 먹어본 라면 기록
    check("제조사 칩 줄", page.eval_on_selector_all("#brandChips [data-brand]", "e => e.length") >= 7,
          page.eval_on_selector_all("#brandChips [data-brand]", "e => e.length"))
    check("수집률 0/421", "0/421" in page.inner_text("#collect"), page.inner_text("#collect"))
    page.click('#brandChips [data-brand="오뚜기"]')
    page.wait_for_timeout(120)
    n_ottogi = page.eval_on_selector_all("#grid [data-open]", "els => els.length")
    check("제조사 필터 적용", 0 < n_ottogi < 421, n_ottogi)
    check("제조사 필터 유지", page.get_attribute('#brandChips [data-brand="오뚜기"]', "aria-pressed") == "true")
    page.click('#brandChips [data-brand="all"]')
    page.wait_for_timeout(120)
    check("제조사 필터 해제", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 421)

    # v15: 봉지·컵 빠른 필터
    check("형태 칩 3개", page.eval_on_selector_all("#fmtChips [data-dexfmt]", "e => e.length") == 3)
    check("형태 칩 전체 421", page.inner_text('#fmtChips [data-dexfmt="all"] .chip-n').strip() == "421",
          page.inner_text('#fmtChips [data-dexfmt="all"] .chip-n'))
    bag_n = int(page.inner_text('#fmtChips [data-dexfmt="bag"] .chip-n'))
    cup_n = int(page.inner_text('#fmtChips [data-dexfmt="cup"] .chip-n'))
    check("형태 칩 수", bag_n > 50 and cup_n > 50 and bag_n + cup_n >= 421, (bag_n, cup_n))
    page.click('#fmtChips [data-dexfmt="cup"]')
    page.wait_for_timeout(150)
    check("컵 필터 개수", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == cup_n,
          page.eval_on_selector_all("#grid [data-open]", "e => e.length"))
    check("컵 필터 카드 표시", page.eval_on_selector_all("#grid .card .fmt-pill.cup", "e => e.length") == cup_n)
    check("컵 필터 선택 상태", page.get_attribute('#fmtChips [data-dexfmt="cup"]', "aria-pressed") == "true")
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-fmt-cup.png"))
    page.click('#fmtChips [data-dexfmt="bag"]')
    page.wait_for_timeout(150)
    check("봉지 필터 개수", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == bag_n,
          page.eval_on_selector_all("#grid [data-open]", "e => e.length"))
    page.click('#fmtChips [data-dexfmt="all"]')
    page.wait_for_timeout(150)
    check("형태 필터 해제", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 421)

    # v21: 영양(칼로리·나트륨) 필터·정렬 + 검색 자동완성
    check("가벼운 한 끼 칩", page.eval_on_selector_all('#chips [data-filter="light"]', "e => e.length") == 1)
    light_n = int(page.inner_text('#chips [data-filter="light"] .chip-n').strip())
    check("가벼운 한 끼 수", 10 < light_n < 421, light_n)
    page.click('#chips [data-filter="light"]')
    page.wait_for_timeout(150)
    check("가벼운 한 끼 필터 개수", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == light_n,
          page.eval_on_selector_all("#grid [data-open]", "e => e.length"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-light.png"))
    page.click('#chips [data-filter="all"]')
    page.wait_for_timeout(120)
    page.select_option("#sortSel", "kcal")
    page.wait_for_timeout(150)
    check("칼로리 정렬 유지", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 421)
    page.select_option("#sortSel", "default")
    page.wait_for_timeout(120)
    page.fill("#q", "신라")
    page.wait_for_timeout(250)
    check("검색 자동완성 표시", page.eval_on_selector_all("#sugg [data-sugg]", "e => e.length") > 0,
          page.eval_on_selector_all("#sugg [data-sugg]", "e => e.length"))
    page.click('#sugg [data-sugg]')
    page.wait_for_timeout(200)
    check("자동완성 선택 후 목록", page.eval_on_selector_all("#grid [data-open]", "e => e.length") > 0)
    page.fill("#q", "")
    page.wait_for_timeout(150)
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    page.click('#sheetInner [data-eat="shin"]')
    page.wait_for_timeout(150)
    check("먹어봄 기록 저장", page.evaluate("localStorage.getItem('ramenDex:eaten:v1')") not in (None, "{}"))
    check("수집률 1/421", "1/421" in page.inner_text("#collect"), page.inner_text("#collect"))
    check("상세 먹어봄 표시", "먹어봄" in page.inner_text('#sheetInner [data-eat="shin"]'),
          page.inner_text('#sheetInner [data-eat="shin"]'))
    page.click(".d-close")
    check("카드 먹어봄 배지", page.eval_on_selector_all('#grid [data-open="shin"] .eat-flag', "e => e.length") == 1)
    page.click('#chips [data-filter="eaten"]')
    page.wait_for_timeout(120)
    check("먹어본 것만 필터", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 1,
          page.eval_on_selector_all("#grid [data-open]", "e => e.length"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-tried.png"))
    page.click('#chips [data-filter="all"]')
    page.wait_for_timeout(120)

    # v14: 찜(북마크) + 도감 정렬
    page.click('#grid [data-open="shin"] .card-fav')
    page.wait_for_timeout(150)
    fav_raw = page.evaluate("localStorage.getItem('ramenDex:fav:v1')")
    fav = json.loads(fav_raw) if fav_raw else {}
    check("찜 저장", fav.get("shin") == 1, fav_raw)
    check("찜 수집 표시", "찜 1종" in page.inner_text("#collect"), page.inner_text("#collect"))
    check("카드 찜 상태", page.get_attribute('#grid [data-open="shin"] .card-fav', "aria-pressed") == "true")
    check("찜 필터 칩", page.eval_on_selector_all('#chips [data-filter="fav"]', "e => e.length") == 1)
    page.click('#chips [data-filter="fav"]')
    page.wait_for_timeout(120)
    check("찜한 것만 필터", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 1,
          page.eval_on_selector_all("#grid [data-open]", "e => e.length"))
    check("찜 필터 내용", page.eval_on_selector_all('#grid [data-open="shin"]', "e => e.length") == 1)
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    check("상세 찜 버튼", "찜함" in page.inner_text('#sheetInner [data-fav="shin"]'),
          page.inner_text('#sheetInner [data-fav="shin"]'))
    page.click('#sheetInner [data-fav="shin"]')
    page.wait_for_timeout(150)
    fav2 = json.loads(page.evaluate("localStorage.getItem('ramenDex:fav:v1') || '{}'"))
    check("찜 해제 저장", not fav2.get("shin"), fav2)
    check("찜 해제 토스트", "찜에서 뺐어요" in page.inner_text("#toast"), page.inner_text("#toast"))
    page.click(".d-close")
    check("찜 빈 목록", page.eval_on_selector_all("#grid .empty", "e => e.length") == 1)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-fav.png"))
    page.click('#chips [data-filter="all"]')
    page.wait_for_timeout(120)

    # 정렬: 기본 → 가격 낮은 순 → 평점 높은 순 → 맵기 순
    opts = page.eval_on_selector_all("#sortSel option", "els => els.map(e => e.value)")
    check("정렬 옵션 4개", opts == ["default", "price", "rating", "heat"], opts)
    page.select_option("#sortSel", "price")
    page.wait_for_timeout(150)
    prices = page.eval_on_selector_all("#grid .card-price b", "els => els.map(e => Number(e.textContent.replace(/[^0-9]/g, '')))")
    check("가격 정렬 오름차순", prices == sorted(prices), prices[:6])
    tail_ok = page.evaluate("""() => {
        const cards = [...document.querySelectorAll('#grid [data-open]')];
        const i = cards.findIndex(c => !c.querySelector('.card-price'));
        return i < 0 ? {ok: true, n: 0} : {ok: cards.slice(i).every(c => !c.querySelector('.card-price')), n: cards.length - i};
    }""")
    check("가격 미정 항목은 맨 뒤", tail_ok["ok"], tail_ok)
    page.select_option("#sortSel", "rating")
    page.wait_for_timeout(150)
    rates = page.eval_on_selector_all("#grid .rate", "els => els.map(e => parseFloat(e.textContent.replace(/[^0-9.]/g, '')))")
    check("평점 정렬 내림차순", all(rates[i] >= rates[i + 1] for i in range(len(rates) - 1)), rates[:6])
    page.select_option("#sortSel", "heat")
    page.wait_for_timeout(150)
    first_flames = page.eval_on_selector_all("#grid .card:first-child .heats span", "els => els.filter(e => e.getAttribute('style').indexOf('#E0492D') >= 0).length")
    check("맵기 정렬 첫 항목 5단계", first_flames == 5, first_flames)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-sort.png"))
    page.select_option("#sortSel", "price")
    page.click('#chips [data-filter="hot"]')
    page.wait_for_timeout(120)
    check("맵기 칩 선택 시 정렬 기본", page.input_value("#sortSel") == "default", page.input_value("#sortSel"))
    page.select_option("#sortSel", "rating")
    page.wait_for_timeout(120)
    check("정렬 선택 시 맵기 칩 해제", page.get_attribute('#chips [data-filter="all"]', "aria-pressed") == "true")
    page.select_option("#sortSel", "default")
    page.wait_for_timeout(150)

    # v12: 오늘 뭐 먹지? 조건 뽑기 + 비슷한 라면
    check("조건 뽑기 패널", page.is_visible("#picker") and "421" in page.inner_text("#picker .pk-pool"),
          page.inner_text("#picker .pk-pool"))
    page.click('[data-pk="fmt"][data-pkv="cup"]')
    page.click('[data-pk="heat"][data-pkv="hot"]')
    page.wait_for_timeout(120)
    page.click("#pkRoll")
    page.wait_for_timeout(120)
    pk_txt = page.inner_text("#pkResult")
    check("조건 뽑기 결과", page.eval_on_selector_all("#pkResult .pk-card", "e => e.length") == 1, pk_txt[:80])
    pk_heat = re.search(r"맵기 (\d)/5", pk_txt)
    check("뽑힌 라면은 매운맛 조건", bool(pk_heat) and int(pk_heat.group(1)) >= 4, pk_txt[:80])
    page.click("#pkResult .pk-card")
    page.wait_for_selector("#sheet.open")
    check("비슷한 라면 3개", page.eval_on_selector_all("#sheetInner .sim", "e => e.length") == 3)
    pk_title = page.inner_text("#dTitle")
    page.click("#sheetInner .sim")
    page.wait_for_timeout(160)
    check("비슷한 라면으로 이동", page.inner_text("#dTitle") != pk_title, page.inner_text("#dTitle"))
    page.click(".d-close")
    page.click('[data-pk="fmt"][data-pkv="any"]')
    page.click('[data-pk="heat"][data-pkv="any"]')
    page.wait_for_timeout(120)

    # v17: 최근 본 라면을 조건 뽑기에서 제외
    recent_ids = page.evaluate("JSON.parse(localStorage.getItem('ramenDex:recent:v1')||'[]')")
    check("최근 본 기록 있음", len(recent_ids) > 0, recent_ids)
    check("최근 본 제외 토글 노출", page.is_visible('[data-pktoggle="recent"]'))
    pool_before = int(re.search(r"(\d+)", page.inner_text("#picker .pk-pool")).group(1))
    page.click('[data-pktoggle="recent"]')
    page.wait_for_timeout(150)
    check("최근 본 제외 토글 켜짐", page.get_attribute('[data-pktoggle="recent"]', "aria-pressed") == "true")
    pool_after = int(re.search(r"(\d+)", page.inner_text("#picker .pk-pool")).group(1))
    check("최근 본 제외 후 풀 감소", pool_after == pool_before - len(recent_ids),
          (pool_before, pool_after, recent_ids))
    for _ in range(6):
        page.click("#pkRoll")
        page.wait_for_timeout(80)
        pid = page.get_attribute("#pkResult .pk-card", "data-pkopen")
        if pid in recent_ids:
            check("뽑힌 라면은 최근 본 것이 아님", False, (pid, recent_ids))
            break
    else:
        check("뽑힌 라면은 최근 본 것이 아님", True)
    page.click('[data-pktoggle="recent"]')
    page.wait_for_timeout(120)
    check("최근 본 제외 토글 꺼짐", page.get_attribute('[data-pktoggle="recent"]', "aria-pressed") == "false")
    check("토글 해제 후 풀 복원", int(re.search(r"(\d+)", page.inner_text("#picker .pk-pool")).group(1)) == pool_before)

    # 리뷰 작성
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    page.click('.star-btn[data-star="4"]')
    page.fill("#rvText", "국물이 진하고 면이 쫄깃해요")
    page.click("#submitReview")
    page.wait_for_timeout(300)
    ls = page.evaluate("localStorage.getItem('ramenDex:v3')")
    data = json.loads(ls)
    check("로컬 리뷰 저장", data["reviews"].get("shin") and data["reviews"]["shin"][0]["s"] == 4, str(data["reviews"])[:120])
    check("리뷰 화면 반영", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 1)
    axes = page.inner_text("#tasteWrap")
    check("8축 지표명", all(k in axes for k in ["매운맛", "감칠맛", "향신"]), axes[:80])
    check("8축 지표 undefined 없음", "undefined" not in page.inner_html("#sheetInner"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-detail.png"))
    page.click(".d-close")

    # TOP5
    page.click('[data-tab="top5"]')
    page.click("#t5Add")
    page.wait_for_selector('[data-t5pick="shin"]')
    page.click('[data-t5pick="shin"]')
    page.click("#t5Save")
    page.wait_for_timeout(200)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    check("로컬 TOP5 저장", data["top5"] == ["shin"], data["top5"])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-top5.png"))

    # 청원 공감
    page.click('[data-tab="petition"]')
    before = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt')
    page.click('[data-cheer="ibaeknyang"]')
    page.wait_for_timeout(200)
    after = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt')
    check("공감 수 +1", before != after, "%s -> %s" % (before, after))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-petition.png"))

    # 간편 제보(한 줄) + 관리자 검수·편집 (로컬)
    page.click('[data-tab="dex"]')
    page.click("#addReport")
    page.wait_for_selector("#reportSheet.open")
    check("로컬: 상세 입력은 접혀 있음", not page.is_visible("#rpName"))
    check("로컬: 사진 영역 표시", page.is_visible("#rpPhotoBox"))
    page.fill("#rpMemo", "옛날에 먹던 라면 찾아주세요")
    page.click("#rpSubmit")
    page.wait_for_timeout(400)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    pend = data.get("pending") or []
    check("로컬: 한 줄 제보 저장", len(pend) == 3 and pend[-1].get("memo") == "옛날에 먹던 라면 찾아주세요", pend[-1] if pend else None)
    check("로컬: 대기 배지 3", page.inner_text("#adminBadge") == "3", page.inner_text("#adminBadge"))

    page.click("#openAdmin")
    page.wait_for_selector("#adPin")
    page.fill("#adPin", "0000")
    page.click("#adPinGo")
    page.wait_for_selector("[data-adedit]")
    check("로컬: 관리자 탭 3개", page.eval_on_selector_all("#adminInner [data-adtab]", "e => e.length") == 3)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-admin-queue.png"))
    page.click("[data-adedit]")
    page.wait_for_selector("#adNameKo")
    check("로컬: 제보 메모가 검수 화면에", "옛날에 먹던 라면" in page.inner_text("#adminInner"))
    page.fill("#adNameKo", "로컬제보라면")
    page.fill("#adBrandKo", "로컬식품")
    page.fill("#adPosterUrl", "https://example.com/local-report.jpg")
    page.fill("#adPriceBag", "1200")
    page.eval_on_selector("#adAx-heat", "e => { e.value = '5'; }")
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-admin-editor.png"))
    page.click("#adApprove")
    page.wait_for_timeout(500)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    check("로컬: 승인 후 대기 2건", len(data.get("pending") or []) == 2, len(data.get("pending") or []))
    check("로컬: 승인 항목 저장", len(data.get("approved") or []) == 1, data.get("approved"))
    check("로컬: 관리자 수정값 저장", bool(data.get("itemEdits")), list((data.get("itemEdits") or {}).keys()))
    check("로컬: 도감에 승인 라면", "로컬제보라면" in page.inner_html("#grid"))
    check("로컬: 고친 포스터 반영", "example.com/local-report.jpg" in page.inner_html("#grid"))
    page.click("[data-aclose]")

    # 새로고침 뒤에도 관리자 수정분이 남는지
    page.reload()
    page.wait_for_selector("#grid [data-open]", timeout=15000)
    check("로컬: 새로고침 후 승인 라면 유지", "로컬제보라면" in page.inner_html("#grid"))
    check("로컬: 새로고침 후 포스터 유지", "example.com/local-report.jpg" in page.inner_html("#grid"))

    # 올림픽
    page.click('[data-tab="olympics"]')
    page.click('[data-olycat="stir"]')
    page.click('[data-olysize="8"]')
    page.click("#olyStart")
    for _ in range(7):
        page.click("#olyPlay [data-oly]")
    page.wait_for_selector("#olyWin:not([hidden])", timeout=5000)
    check("올림픽 우승 화면", "우승" in page.inner_text("#olyWin") or len(page.inner_text("#olyWin")) > 10)
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-olympics.png"))

    # 계정 시트(로컬 안내)
    page.click("#acctBtn")
    page.wait_for_selector("#authSheet.open")
    page.wait_for_timeout(450)
    body = page.inner_text("#authInner")
    check("로컬 안내 문구", "Supabase" in body, body[:80])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-account.png"))
    page.click("[data-authclose]")

    # 영어 전환 (K-라면 해외 별칭으로 이름이 바뀐다)
    page.click("#langCur")
    page.click('.lang-opt[data-lang="en"]')
    page.wait_for_timeout(200)
    check("영어 전환", "Shin" in page.inner_html("#grid") or "Ramyun" in page.inner_html("#grid"))
    check("언어 메뉴 닫힘", not page.is_visible("#langMenu"))
    check("영어 정렬 라벨", "Lowest price" in page.inner_html("#sortSel"), page.inner_html("#sortSel"))
    check("영어 찜 칩", "Favorites only" in page.inner_text('#chips [data-filter="fav"]'),
          page.inner_text('#chips [data-filter="fav"]'))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-en.png"))

    # 영어 모드 구매처: 해외 몰 링크
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(150)
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    offers = page.eval_on_selector_all("#sheetInner .offer", "els => els.map(e => e.getAttribute('href'))")
    check("영어 모드 해외 구매 링크", all(("amazon.com" in h or "yamibuy.com" in h or "yesstyle.com" in h) for h in offers) and len(offers) > 0, offers)
    page.click(".d-close")

    # 7개 언어 전환 (탭 라벨과 라면 이름이 그 언어로 바뀌는지)
    for code, tab_label, probe in [("zh", "图鉴", "辛拉面"), ("ja", "図鑑", "辛ラーメン"),
                                   ("th", "สารานุกรม", "ซินรามยอน"), ("vi", "Sổ tay", "Sổ tay"), ("es", "Guía", "Guía")]:
        page.click("#langCur")
        page.click('.lang-opt[data-lang="%s"]' % code)
        page.wait_for_timeout(160)
        lang_attr = page.get_attribute("html", "lang")
        check("언어 전환 %s · html lang" % code, lang_attr == code, lang_attr)
        check("언어 전환 %s · 탭 라벨" % code, tab_label in page.inner_text("#tabDex"), page.inner_text("#tabDex"))
        if code in ("zh", "ja", "th"):
            check("언어 전환 %s · 라면 이름" % code, probe in page.inner_text("#grid"), probe)
        check("언어 전환 %s · 메뉴 닫힘" % code, not page.is_visible("#langMenu"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-es.png"))

    # ?lang= 링크로 시작
    ctx2, page2, errors2 = new_page(browser, cloud=False)
    page2.goto(base + "/index.html?lang=ja", wait_until="load")
    page2.wait_for_selector("#grid [data-open]", timeout=15000)
    check("?lang=ja 자동 시작", page2.get_attribute("html", "lang") == "ja", page2.get_attribute("html", "lang"))
    check("?lang=ja 탭 라벨", "図鑑" in page2.inner_text("#tabDex"), page2.inner_text("#tabDex"))
    check("?lang=ja URL 유지", "lang=ja" in page2.url, page2.url)
    check("?lang=ja 콘솔 오류 없음", not errors2, errors2[:3])
    page2.screenshot(path=os.path.join(SHOTS, "ramen-local-ja.png"))
    ctx2.close()

    # 나라별 순위: 내 기록이 없는 새 방문 상태에서 시드 순위를 확인한다
    ctx3, page3, errors3 = new_page(browser, cloud=False)
    page3.add_init_script("window.RAMEN_TODAY = '2026-12-09';")
    page3.goto(base + "/index.html", wait_until="load")
    page3.wait_for_selector("#grid [data-open]", timeout=15000)
    page3.click('[data-tab="rank"]')
    page3.wait_for_timeout(250)
    check("국가 칩 9개", page3.eval_on_selector_all("#ctryChips [data-ctry]", "e => e.length") == 9,
          page3.eval_on_selector_all("#ctryChips [data-ctry]", "e => e.length"))

    def top3():
        return page3.eval_on_selector_all("#rankList .rank-row .rank-name", "els => els.slice(0,3).map(e => e.textContent)")

    kr_top = top3()
    page3.click('[data-ctry="US"]')
    page3.wait_for_timeout(250)
    us_top = top3()
    check("미국 순위가 한국과 다름", kr_top != us_top, "%s / %s" % (kr_top, us_top))
    check("미국 1위 = 까르보불닭", "까르보불닭" in us_top[0], us_top)
    check("한국 순위 배지 421개", page3.eval_on_selector_all("#rankList .ctry-badge", "e => e.length") == 421,
          page3.eval_on_selector_all("#rankList .ctry-badge", "e => e.length"))
    check("국가 헤드라인 표시", page3.is_visible("#ctryHead") and "까르보불닭" in page3.inner_text("#ctryHead"),
          page3.inner_text("#ctryHead"))
    page3.screenshot(path=os.path.join(SHOTS, "ramen-local-rank-us.png"))

    page3.click('[data-ctry="JP"]')
    page3.wait_for_timeout(200)
    jp_top = top3()
    check("일본 1위 = 야키소바 불닭", "야키소바" in jp_top[0], jp_top)
    page3.click('[data-ctry="TH"]')
    page3.wait_for_timeout(200)
    th_top = top3()
    check("태국 1위 = 신라면 똠얌", "똠얌" in th_top[0], th_top)
    page3.screenshot(path=os.path.join(SHOTS, "ramen-local-rank-th.png"))
    page3.click('[data-ctry="CN"]')
    page3.wait_for_timeout(200)
    cn_top = top3()
    check("중국 1위 = 마라 불닭", "마라" in cn_top[0], cn_top)
    page3.click('[data-ctry="MX"]')
    page3.wait_for_timeout(200)
    mx_top = top3()
    check("멕시코 1위 = 불닭볶음면", "불닭볶음면" in mx_top[0], mx_top)
    page3.click('[data-ctry="EU"]')
    page3.wait_for_timeout(200)
    eu_top = top3()
    check("유럽 1위 = 까르보불닭", "까르보불닭" in eu_top[0], eu_top)
    check("국가별 순위 콘솔 오류 없음", not errors3, errors3[:3])
    ctx3.close()

    # 한국어로 돌아와 내 국가·리뷰 국가 확인
    page.click("#langCur")
    page.click('.lang-opt[data-lang="ko"]')
    page.wait_for_timeout(200)

    # 내 국가 선택 → 저장
    page.click('[data-tab="top5"]')
    page.wait_for_selector("#t5Country")
    page.select_option("#t5Country", "TH")
    page.wait_for_timeout(250)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    check("내 국가 저장", data.get("country") == "TH", data.get("country"))

    # 리뷰에 국가 값
    page.click('[data-tab="dex"]')
    page.click('#grid [data-open="shin"]')
    page.wait_for_selector("#sheet.open")
    check("리뷰 폼 국가 선택기", page.is_visible("#rvCountry"), page.inner_text("#rvCountry"))
    page.select_option("#rvCountry", "VN")
    page.click('.star-btn[data-star="5"]')
    page.click("#submitReview")
    page.wait_for_timeout(300)
    data = json.loads(page.evaluate("localStorage.getItem('ramenDex:v3')"))
    recs = [r for r in data["reviews"].get("shin", []) if r.get("country")]
    check("리뷰에 국가 저장", bool(recs) and recs[0]["country"] == "VN", data["reviews"].get("shin"))

    # v24: 가격대 필터 (가격이 확인된 라면만, 카드에 보이는 최저가 기준)
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(150)
    check("가격대 칩 4개", page.eval_on_selector_all("#priceBandChips [data-pband]", "e => e.length") == 4,
          page.eval_on_selector_all("#priceBandChips [data-pband]", "e => e.length"))
    page.click('#priceBandChips [data-pband="low"]')
    page.wait_for_timeout(200)
    n_low = page.eval_on_selector_all("#grid [data-open]", "e => e.length")
    low_prices = page.eval_on_selector_all("#grid .card-price b",
                                           "els => els.map(e => Number(e.textContent.replace(/[^0-9]/g, '')))")
    check("1,000원 이하 필터", 0 < n_low < 421, n_low)
    check("1,000원 이하만", all(p <= 1000 for p in low_prices), [p for p in low_prices if p > 1000][:3])
    page.screenshot(path=os.path.join(SHOTS, "ramen-local-priceband.png"))
    page.click('#priceBandChips [data-pband="high"]')
    page.wait_for_timeout(200)
    high_prices = page.eval_on_selector_all("#grid .card-price b",
                                            "els => els.map(e => Number(e.textContent.replace(/[^0-9]/g, '')))")
    check("1,500원 초과만", high_prices and all(p > 1500 for p in high_prices),
          [p for p in high_prices if p <= 1500][:3])
    page.click('#priceBandChips [data-pband="all"]')
    page.wait_for_timeout(150)
    check("가격대 필터 해제", page.eval_on_selector_all("#grid [data-open]", "e => e.length") == 421)

    # v24: 상세 시트 공유 버튼 → ?ramen=<id> 링크가 담긴다
    page.click('#grid [data-open="soon-ansung"]')
    page.wait_for_selector("#sheet.open")
    check("공유 버튼 표시", page.is_visible('#sheetInner [data-share="soon-ansung"]'))
    page.click('#sheetInner [data-share="soon-ansung"]')
    page.wait_for_timeout(250)
    toast = page.inner_text("#toast")
    check("공유 토스트", bool(toast.strip()), toast)
    page.click(".d-close")

    # v24: 공유 링크로 열면 그 라면 상세가 바로 열린다
    page2 = ctx.new_page()
    page2.goto(base + "/index.html?lang=ko&ramen=royal-cup", wait_until="load")
    page2.wait_for_selector("#sheet.open", timeout=15000)
    check("딥링크 상세 열림", "로열라면" in page2.inner_text("#sheetInner"), page2.inner_text("#dTitle"))
    page2.close()

    check("로컬 콘솔 오류 없음", not errors, errors[:3])
    ctx.close()


def run_cloud(browser, base):
    print("\n[2] 클라우드 모드 (가짜 Supabase SDK)")
    ctx, page, errors = new_page(browser, cloud=True)
    page.route("**/config.js", lambda route: route.fulfill(
        status=200, content_type="application/javascript", body=CONFIG_CLOUD))
    page.goto(base + "/index.html", wait_until="load")
    page.wait_for_function("document.querySelector('#acctTxt') && document.querySelector('#acctTxt').textContent.indexOf('테스터') >= 0",
                           timeout=20000)
    check("로그인 상태 표시", "테스터" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))
    check("비관리자: 관리자 버튼 숨김", not page.is_visible("#openAdmin"), page.inner_html("#openAdmin")[:60])
    check("비관리자: 관리자 배지 숨김", not page.is_visible("#adminBadge"))
    check("일반 이용자: 제보 버튼은 보임", page.is_visible("#addReport"))
    n = page.eval_on_selector_all("#grid [data-open]", "els => els.length")
    check("서버 라면 목록(10종)으로 교체", n == 10, n)
    check("클라우드 문구(푸터)", "Supabase" in page.inner_text("#footNote"), page.inner_text("#footNote"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-dex.png"))

    # 이웃 리뷰 보임
    page.click('#grid [data-open="a"]')
    page.wait_for_selector("#sheet.open")
    sheet = page.inner_text("#sheetInner")
    check("다른 이용자 리뷰 표시", "다른사람" in sheet and "이웃이 남긴 리뷰" in sheet)
    check("내 리뷰와 구분", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 0)

    # 리뷰 작성 → DB
    page.click('.star-btn[data-star="5"]')
    page.fill("#rvText", "클라우드 리뷰")
    page.click("#submitReview")
    page.wait_for_timeout(500)
    rows = page.evaluate("window.__FAKE.db.ramen_reviews.filter(r => r.user_id === 'u1')")
    check("리뷰가 DB에 저장", len(rows) == 1 and rows[0]["item_id"] == "a" and rows[0]["stars"] == 5, rows)
    check("리뷰에 country 저장", bool(rows) and rows[0].get("country") in ("KR", "US", "CN", "JP", "TH", "VN", "MX", "EU"),
          rows[0].get("country") if rows else None)
    check("내 리뷰 표시", page.eval_on_selector_all("#sheetInner .rv.mine", "e => e.length") == 1)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-detail.png"))
    page.click(".d-close")

    # TOP5 저장 → 전체 가중치 합산
    page.click('[data-tab="rank"]')
    page.wait_for_timeout(200)
    before = page.inner_text('.rank-row[data-open="c"] .sc')
    page.click('[data-tab="top5"]')
    page.click("#t5Add")
    page.wait_for_selector('[data-t5pick="c"]')
    page.click('[data-t5pick="c"]')
    page.click("#t5Save")
    page.wait_for_timeout(800)
    t5 = page.evaluate("window.__FAKE.db.user_top5.filter(r => r.user_id === 'u1')")
    check("TOP5가 DB에 저장", len(t5) == 1 and t5[0]["item_id"] == "c" and t5[0]["weight"] == 5, t5)
    check("TOP5에 country 저장", bool(t5) and t5[0].get("country") in ("KR", "US", "CN", "JP", "TH", "VN", "MX", "EU"),
          t5[0].get("country") if t5 else None)
    page.click('[data-tab="rank"]')
    page.wait_for_timeout(300)
    after = page.inner_text('.rank-row[data-open="c"] .sc')
    check("전체 TOP5 가중치가 점수에 합산", float(before) + 5 == float(after), "%s -> %s" % (before, after))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-rank.png"))

    # 공감
    page.click('[data-tab="petition"]')
    before = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt').replace(",", "")
    page.click('[data-cheer="ibaeknyang"]')
    page.wait_for_timeout(600)
    after = page.inner_text('.pet-card[data-pet="ibaeknyang"] .cnt').replace(",", "")
    votes = page.evaluate("window.__FAKE.db.discontinued_votes.filter(r => r.disc_id === 'ibaeknyang').length")
    check("공감 저장(DB)", votes == 3, votes)
    check("공감 수 반영", int(after) == int(before) + 1, "%s -> %s" % (before, after))

    # 한마디
    page.click('[data-memo="giseumyeon"]')
    page.fill("#petInput", "그 시절 그 맛")
    page.click('[data-petsend="giseumyeon"]')
    page.wait_for_timeout(600)
    memos = page.evaluate("window.__FAKE.db.discontinued_memos.filter(r => r.disc_id === 'giseumyeon')")
    check("추억 한마디 저장", len(memos) == 1 and memos[0]["body"] == "그 시절 그 맛", memos)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-petition.png"))

    # 개발자에게 한마디 (일반 이용자)
    page.click("#fbOpen")
    page.wait_for_selector("#fbSheet.open")
    page.fill("#fbContact", "tester@example.com")
    page.fill("#fbBody", "컵라면만 모아 보는 필터가 있으면 좋겠어요")
    page.click("#fbSubmit")
    page.wait_for_timeout(700)
    fbs = page.evaluate("window.__FAKE.db.app_feedback || []")
    check("피드백이 DB에 저장", len(fbs) == 1 and "필터" in fbs[0]["body"], fbs)
    check("피드백 감사 화면", "고마워" in page.inner_text("#fbInner"), page.inner_text("#fbInner")[:60])
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-feedback.png"))
    page.click("#fbInner [data-fbclose]")
    page.wait_for_timeout(200)

    # 간편 제보 (사진 + 한 줄)
    page.click('[data-tab="dex"]')
    page.click("#addReport")
    page.wait_for_selector("#reportSheet.open")
    check("간편 제보: 상세 입력은 접혀 있음", not page.is_visible("#rpName"))
    page.set_input_files("#rpPhotoFile", TEST_PNG)
    page.wait_for_timeout(900)
    check("간편 제보: 사진 미리보기", page.is_visible("#rpPhotoBox img"))
    page.fill("#rpMemo", "편의점에서 본 신상 라면이에요")
    page.click("#rpSubmit")
    page.wait_for_timeout(800)
    subs = page.evaluate("window.__FAKE.db.ramen_submissions")
    check("제보가 pending으로 저장", len(subs) == 1 and subs[0]["status"] == "pending", subs)
    check("제보 사진이 리사이즈 dataURL로 저장", str(subs[0].get("photo_data", "")).startswith("data:image/jpeg"),
          str(subs[0].get("photo_data", ""))[:40])
    check("제보 메모 저장", subs[0].get("memo") == "편의점에서 본 신상 라면이에요", subs[0].get("memo"))
    check("일반 계정은 검수 대기열 없음", not page.is_visible("#adminBadge") or page.inner_text("#adminBadge") == "")

    # 관리자로 전환 → 검토·수정 후 승인
    page.evaluate("window.__FAKE.setUser('admin')")
    page.wait_for_function("document.querySelector('#acctTxt').textContent.indexOf('관리자') >= 0", timeout=20000)
    page.wait_for_function("!document.querySelector('#openAdmin').hidden", timeout=20000)
    page.wait_for_timeout(600)
    check("관리자: 관리자 버튼 보임", page.is_visible("#openAdmin"))
    page.click("#openAdmin")
    page.wait_for_selector('[data-adedit="sub1"]', timeout=10000)
    page.wait_for_timeout(400)
    check("관리자 대기열 1건", page.eval_on_selector_all("#adminInner .ad-card", "e => e.length") == 1)
    page.click('[data-adedit="sub1"]')
    page.wait_for_selector("#adNameKo")
    check("검수 화면에 제보 사진", page.is_visible("#adminInner .ad-rep-photo img"))
    check("검수 화면에 제보 메모", "편의점에서 본 신상" in page.inner_text("#adminInner"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-admin-editor.png"))
    page.fill("#adNameKo", "제보라면")
    page.fill("#adNameEn", "Reported Ramyun")
    page.fill("#adBrandKo", "제보식품")
    page.fill("#adPriceBag", "1500")
    page.fill("#adPriceCup", "1800")
    page.fill("#adDescKo", "관리자가 정리한 설명")
    page.eval_on_selector("#adAx-heat", "e => { e.value = '5'; }")
    page.eval_on_selector("#adAx-arom", "e => { e.value = '1'; }")
    page.click("#adApprove")
    page.wait_for_timeout(1500)
    approved = page.evaluate("window.__FAKE.db.ramen_submissions[0].status")
    items = page.evaluate("window.__FAKE.db.ramen_items.length")
    item = page.evaluate("window.__FAKE.db.ramen_items.filter(i => i.source === 'submission')[0] || null")
    check("승인 처리", approved == "approved", approved)
    check("도감에 승격", items == 11, items)
    check("승인 시 고친 이름 반영", bool(item) and item["name_ko"] == "제보라면", item)
    check("승인 시 영어 이름 반영", bool(item) and item["name_en"] == "Reported Ramyun", item)
    check("승인 시 가격 반영", bool(item) and item["price"] == {"bag": 1500, "cup": 1800}, item["price"] if item else None)
    check("승인 시 맛 지표 반영", bool(item) and item["taste"]["heat"] == 5 and item["taste"]["arom"] == 1,
          item["taste"] if item else None)
    check("제보 사진이 포스터로", bool(item) and str(item["poster_url"]).startswith("data:image/jpeg"),
          str(item["poster_url"])[:40] if item else None)

    # 이미 승인된 라면 편집 (포스터 추가)
    page.click('[data-adtab="dex"]')
    page.fill("#adSearch", "테스트라면B")
    page.wait_for_timeout(300)
    page.click('[data-aditem="b"]')
    page.wait_for_selector("#adPosterUrl")
    check("승인 항목 편집기에 포스터 없음 표시", "포스터 없음" in page.inner_text("#adPosterBox") or not page.is_visible("#adPosterBox img"))
    page.fill("#adPosterUrl", "https://example.com/b-poster.jpg")
    page.fill("#adNameKo", "테스트라면B 수정")
    page.eval_on_selector("#adPriceBag", "e => { e.value = '1300'; }")
    page.click("#adSave")
    page.wait_for_timeout(1500)
    it_b = page.evaluate("window.__FAKE.db.ramen_items.filter(i => i.id === 'b')[0]")
    check("승인된 라면 포스터 교체", bool(it_b) and it_b["poster_url"] == "https://example.com/b-poster.jpg",
          it_b.get("poster_url") if it_b else None)
    check("승인된 라면 이름 수정", bool(it_b) and it_b["name_ko"] == "테스트라면B 수정", it_b)
    check("승인된 라면 가격 수정", bool(it_b) and it_b["price"] == {"bag": 1300}, it_b["price"] if it_b else None)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-admin-dex.png"))

    # 관리자 피드백 탭
    page.click('[data-adtab="fb"]')
    page.wait_for_timeout(900)
    check("관리자 피드백 탭에 내용", "필터" in page.inner_text("#adminInner"), page.inner_text("#adminInner")[:80])
    check("관리자 피드백 탭에 작성자", "tester@example.com" in page.inner_text("#adminInner"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-admin-feedback.png"))
    page.click("[data-aclose]")
    page.click('[data-tab="dex"]')
    page.wait_for_timeout(400)
    check("화면 도감 11종", page.eval_on_selector_all("#grid [data-open]", "els => els.length") == 11,
          page.eval_on_selector_all("#grid [data-open]", "els => els.length"))
    check("승인 라면 노출", "제보라면" in page.inner_html("#grid"))
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-dex-4.png"))

    # 올림픽 우승 기록 → DB
    page.click('[data-tab="olympics"]')
    page.click('[data-olycat="all"]')
    page.click('[data-olysize="8"]')
    page.click("#olyStart")
    for _ in range(10):
        if page.is_visible("#olyWin"):
            break
        page.click("#olyPlay [data-oly]")
    page.wait_for_timeout(800)
    oly = page.evaluate("window.__FAKE.db.olympics_history")
    check("올림픽 기록이 DB에 저장", len(oly) == 1 and oly[0]["user_id"] == "admin1" and oly[0]["size"] == 8, oly)
    check("올림픽 기록 화면 유지", len(page.inner_text("#olyHist")) > 5)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-olympics.png"))

    # 로그아웃
    page.click("#acctBtn")
    page.wait_for_selector("#authSheet.open")
    page.wait_for_timeout(450)
    page.screenshot(path=os.path.join(SHOTS, "ramen-cloud-account.png"))
    page.click('[data-auth="signout"]')
    page.wait_for_function("document.querySelector('#acctTxt').textContent.indexOf('로그인') >= 0", timeout=15000)
    page.wait_for_timeout(500)
    check("로그아웃 후 계정 표시", "로그인" in page.inner_text("#acctTxt"), page.inner_text("#acctTxt"))
    check("로그아웃 시 로컬 캐시 삭제", page.evaluate("localStorage.getItem('ramenDex:v3')") is None)
    check("로그아웃 후 관리자 버튼 숨김", not page.is_visible("#openAdmin"))
    check("클라우드 콘솔 오류 없음", not errors, errors[:5])
    ctx.close()


def main():
    httpd, port = serve()
    base = "http://127.0.0.1:%d" % port
    print("serving", WEB, "at", base)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            run_local(browser, base)
            run_cloud(browser, base)
        finally:
            browser.close()
    httpd.shutdown()
    print("\n검사 %d개 · 실패 %d개" % (CHECKS[0], len(FAILS)))
    if FAILS:
        for f in FAILS:
            print(" -", f)
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
