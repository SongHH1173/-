# -*- coding: utf-8 -*-
"""v63 정적 메타 검증 — 종수 834·신규 14종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·순위 행 100g당 칩."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v63 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        fails.append(name)

app = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
i18n = io.open(os.path.join(WEB, "i18n.js"), encoding="utf-8").read()
html = io.open(os.path.join(WEB, "index.html"), encoding="utf-8").read()
seed = io.open(os.path.join(WEB, "supabase", "seed.sql"), encoding="utf-8").read()
css = io.open(os.path.join(WEB, "styles.css"), encoding="utf-8").read()
readme = io.open(os.path.join(WEB, "README.md"), encoding="utf-8").read()
deploy = io.open(os.path.join(WEB, "DEPLOY.md"), encoding="utf-8").read()

start = app.index("const RAMEN = [")
end = app.index("\n];", start)
ram = app[start:end]
ids = re.findall(r'\n    id:"([^"]+)"', ram)
check("RAMEN 834종", len(ids) == 834, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v63", 'foot:["Ramen Dex · v63","Ramen Dex · v63"]' in app)
check("index ?v=63 4곳", html.count("?v=63") == 4, html.count("?v=63"))
check("index ?v=62 0곳", html.count("?v=62") == 0, html.count("?v=62"))
check("index footNote v63", '<span id="footNote">Ramen Dex · v63</span>' in html)
check("seed 헤더 v63", "기본 834종 시드 (v63: 신규 14종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 834", ins == 834, ins)
check("seed sort_no 821~834", all((", 'seed', %d)" % n) in seed for n in range(821, 835)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 800종 돌파 배지 유지
check("distBadge 800 ko/en 유지", 'distBadge:["800종 돌파","Past 800"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 800 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破800种", "800種突破", "เกิน 800 ชนิด", "Vượt 800 loại", "Más de 800"]))

# v63 기능 — ‘나만의 TOP 5’ 각 행 100g당 지표 칩
check("t5RowP100HTML 정의", "function t5RowP100HTML(it)" in app)
fn = app[app.index("function t5RowP100HTML(it)"):app.index("function renderTop5()")]
check("t5RowP100HTML per100Of·PER100_AVG·dp100Delta·pkP100Badge 재사용", "per100Of(it)" in fn and "PER100_AVG.kcal" in fn and "PER100_AVG.na" in fn and "dp100Delta(" in fn and 't("pkP100Badge")' in fn)
check("t5RowP100HTML data-t5rowp100 kcal/na/1", 'data-t5rowp100="kcal"' in fn and 'data-t5rowp100="na"' in fn and 'data-t5rowp100="1"' in fn)
check("t5RowP100HTML PER100 없으면 생략", 'if (!v || !v.kcal) return "";' in fn)
check("t5RowP100HTML 나트륨 null이면 칼로리만", "if (v.na !== null)" in fn and "t5-row-p100-sep" in fn)
t5 = app[app.index("function renderTop5()"):app.index("/* ---------- v56: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄")]
check("renderTop5 각 행 t5RowP100HTML(it) 삽입", t5.count("t5RowP100HTML(it)") == 1, t5.count("t5RowP100HTML(it)"))
check("styles .t5-row-p100 규칙", ".t5-row-p100{" in css and ".t5-row-p100-t{" in css and ".t5-row-p100-i{" in css and ".t5-row-p100-sep{" in css)
check("styles .t5-row-p100 flex-wrap·360px", "flex-wrap:wrap" in css[css.index(".t5-row-p100{"):css.index(".t5-row-p100{")+400] and "@media (max-width:360px){.t5-row-p100{" in css)
check("v62 rankP100HTML 유지", "function rankP100HTML(it)" in app)
check("v62 .rank-p100 규칙 유지", ".rank-p100{" in css and ".rank-p100-t{" in css)
check("v61 olyP100HTML 유지", "function olyP100HTML(it, rival)" in app)
check("v60 .oly-p100 규칙 유지", ".oly-p100{" in css and ".oly-p100-t{" in css)
check("가격 통화 맵 유지·p100SortFlag 유지", "function p100SortFlag(item)" in app and "const PRICE_CUR_BY_ID" in app)
check("확정 로고·낙관 도장 유지", 'id="app-logo-mark"' in html and "data:image/" in html and "brand-mark" in html)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

cur = [("seven-premium-okura-mekabu-katsuokombu-udon", "JPY"),
       ("lawson-yoshimuraya-tonkotsu-shoyu", "JPY"), ("lawson-wakamusha-tokunou-umakara-tori-taiwan", "JPY"),
       ("lawson-sapporo-ebisoba-ichigen-ebimiso", "JPY"), ("famima-niboshimania-kake-niboshi-soba", "JPY"),
       ("tw-ttl-huadiao-chicken-noodle-bowl", "TWD"), ("tw-unipresident-shiaoguang-spicy-mushroom-bag", "TWD"),
       ("tw-unipresident-rouzao-flavor-bag", "TWD"), ("mama-thai-connext-pad-thai-90g", "HKD"),
       ("nissin-us-cup-noodles-stir-fry-sweet-chili", "USD")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for it in ITEMS:
    if it["country"] == "KR":
        check("국내 신규 원화 유지 %s" % it["id"], ('"%s":' % it["id"]) not in curblock)

for it in ITEMS:
    p = os.path.join(WEB, it["poster"])
    ok = os.path.exists(p)
    if ok:
        im = Image.open(p)
        ok = im.size == (800, 800) and im.format == "JPEG"
    check("포스터 800×800 JPEG %s" % it["poster"], ok)

langs = ["zh", "ja", "th", "vi", "es"]
H = re.compile(r"[\uac00-\ud7a3]")
for k, v in NAMES.items():
    for l in langs:
        check("이름 %s.%s" % (k, l), bool(v[l]) and not H.search(v[l]))
        check("이름 i18n.js %s.%s" % (k, l), v[l] in i18n)
for k, v in BRANDS.items():
    for l in langs:
        check("제조사 %s.%s" % (k, l), bool(v[l]) and not H.search(v[l]))
        check("제조사 i18n.js %s.%s" % (k, l), v[l] in i18n)
for k, v in UI.items():
    for l in langs:
        check("UI 키 %s.%s" % (k, l), bool(v.get(l)) and not H.search(v[l]) and v[l] in i18n)

for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

expect_p100 = {
    "nongshim-shin-ramyun-haemul-eomuk": (426, 1380),
    "gs25-ghwahchun-aju-maeun-jjamppong": (455, 1573),
    "gs25-hong-ramyeon-maeun-cheese-bokkeum": (416, 975),
    "gs25-ghwahchun-jjajang-gopbaei-cup": (324, 535),
    "seven-premium-okura-mekabu-katsuokombu-udon": (352, 2495),
    "lawson-yoshimuraya-tonkotsu-shoyu": (348, 3235),
    "lawson-wakamusha-tokunou-umakara-tori-taiwan": (483, 2379),
    "lawson-sapporo-ebisoba-ichigen-ebimiso": (465, 2386),
    "famima-niboshimania-kake-niboshi-soba": (329, 2358),
    "tw-ttl-huadiao-chicken-noodle-bowl": (269, 1268),
    "tw-unipresident-shiaoguang-spicy-mushroom-bag": None,
    "tw-unipresident-rouzao-flavor-bag": (491, 1920),
    "mama-thai-connext-pad-thai-90g": None,
    "nissin-us-cup-noodles-stir-fry-sweet-chili": (451, 1378),
}
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    wid = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal", ko)
    exp = expect_p100[it["id"]]
    if exp is None:
        check("%s PER100 제외(열량 미확인)" % it["id"], kcal is None and wid is None and "미확인" in ko)
    else:
        check("%s 열량 표기" % it["id"], kcal is not None)
        check("%s 100g당 패턴" % it["id"], bool(wid))
        if wid:
            k100 = int(int(wid.group(2).replace(",", "")) / float(wid.group(1)) * 100 + 0.5)
            check("%s 100g kcal %d" % (it["id"], exp[0]), k100 == exp[0], k100)
            tail = ko[wid.end():wid.end() + 56]
            stop = re.search(r"[.)]", tail)
            seg = tail[:stop.start()] if stop else tail
            nm = re.search(r"나트륨\s*([\d,]+)\s*mg", seg)
            n100 = int(int(nm.group(1).replace(",", "")) / float(wid.group(1)) * 100 + 0.5) if nm else None
            check("%s 100g 나트륨 %s" % (it["id"], exp[1]), n100 == exp[1], n100)

check("README 834종", "834종" in readme)
check("README v63", "v63" in readme)
check("README i18n 661키·834종·77곳", "UI 661키" in readme and "라면 이름 834종" in readme and "제조사 77곳" in readme)
check("DEPLOY 834종", "834종" in deploy and "806종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
