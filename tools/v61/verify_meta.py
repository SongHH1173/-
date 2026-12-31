# -*- coding: utf-8 -*-
"""v61 정적 메타 검증 — 종수 806·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·800종 돌파 배지·v61 올림픽 우승 칩."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v61 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 806종", len(ids) == 806, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v61", 'foot:["Ramen Dex · v61","Ramen Dex · v61"]' in app)
check("index ?v=61 4곳", html.count("?v=61") == 4, html.count("?v=61"))
check("index ?v=60 0곳", html.count("?v=60") == 0, html.count("?v=60"))
check("index footNote v61", '<span id="footNote">Ramen Dex · v61</span>' in html)
check("seed 헤더 v61", "기본 806종 시드 (v61: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 806", ins == 806, ins)
check("seed sort_no 794~806", all((", 'seed', %d)" % n) in seed for n in range(794, 807)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 800종 돌파 배지
check("distBadge 800 ko/en", 'distBadge:["800종 돌파","Past 800"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 800", bool(dbm) and all(x in dbm.group(1) for x in ["突破800种", "800種突破", "เกิน 800 ชนิด", "Vượt 800 loại", "Más de 800"]))
check("distBadge 750 잔존 0", ("750종 돌파" not in app) and ("750種突破" not in i18n) and ("突破750种" not in i18n))

# v61 기능 — 올림픽 우승 카드·최근 우승 기록 100g당 지표 칩
check("olyP100HTML 정의 유지", "function olyP100HTML(it, rival)" in app)
oly = app[app.index("function olyP100HTML(it, rival)"):app.index("function olyCardHTML(it, rival)")]
check("olyP100HTML per100Of·PER100_AVG·dp100Delta·pkP100Badge 재사용", "per100Of(it)" in oly and "PER100_AVG.kcal" in oly and "PER100_AVG.na" in oly and "dp100Delta(" in oly and 't("pkP100Badge")' in oly)
win = app[app.index("function renderOlyWin()"):app.index("function renderOlympics()")]
check("renderOlyWin olyP100HTML(it, null) 사용", "const winP = olyP100HTML(it, null);" in win)
check("renderOlyWin winp100 래퍼", "winP ? '<div class=\"oly-winp100\">' + winP + '</div>' : ''" in win)
check("renderOlyWin 브랜드–메타 사이 삽입", win.index("oly-winbrand") < win.index("oly-winp100") < win.index("oly-winmeta"))
check("renderOlyWin PER100 없으면 생략", "(winP ?" in win)
hist = app[app.index("function renderOlyHist()"):app.index("function renderOlyHome()")]
check("renderOlyHist 행마다 olyP100HTML(hit, null)", "const hit = r && r.w ? find(r.w) : null;" in hist and "(hit ? olyP100HTML(hit, null) : '')" in hist)
check("styles .oly-winp100 규칙", ".oly-winp100{" in css and ".oly-winp100 .oly-p100{" in css)
check("styles .oly-row .oly-p100 규칙", ".oly-row .oly-p100{" in css and ".oly-row{flex-wrap:wrap" in css)
check("v60 .oly-p100 규칙 유지", ".oly-p100{" in css and ".oly-p100-t{" in css and ".oly-p100-i.win{" in css)
check("v59 p100SortFlag 유지", "function p100SortFlag(item)" in app and "p100SortFlag(item)" in app)
check("v48~v58 sim-p100·simP100HTML 유지", "function simP100HTML(r)" in app and ".sim-p100{" in css)
check("확정 로고·낙관 도장 유지", 'id="app-logo-mark"' in html and "data:image/" in html and "brand-mark" in html)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

# 통화 맵 (일본 4·해외 5)
cur = [("acecook-omotenashi-kuroshichimi-chukasoba", "JPY"), ("acecook-omotenashi-kuroshichimi-udon", "JPY"),
       ("sanyo-cupstar-karaguchi-onomichi-chukasoba", "JPY"), ("sanyo-newtantan-misotan-tatebig", "JPY"),
       ("waiwai-wow-moopad-cumin-th", "THB"), ("waiwai-wow-pork-ribs-black-pepper-th", "THB"),
       ("waiwai-wow-spicy-crispy-chicken-th", "THB"),
       ("haohao-mixao-tom-xao-chua-ngot-vn", "VND"), ("weilih-yiduzan-cilantro-beef-noodle-tw", "TWD")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for it in ITEMS:
    if it["country"] == "KR":
        check("국내 신규 원화 유지 %s" % it["id"], ('"%s":' % it["id"]) not in curblock)

# 포스터 800×800 JPEG
for it in ITEMS:
    p = os.path.join(WEB, it["poster"])
    ok = os.path.exists(p)
    if ok:
        im = Image.open(p)
        ok = im.size == (800, 800) and im.format == "JPEG"
    check("포스터 800×800 JPEG %s" % it["poster"], ok)

# i18n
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

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 12종 데이터 있음, 와이와이 와우 바삭 닭고기는 열량·나트륨 미확인 → PER100 제외
expect_p100 = {
    "nongshim-shin-cup-newyear-2027": (462, 1985),
    "gs25-bonjang-buldak-udon": (167, 837),
    "samyang-basil-cream-buldak-udon": (180, 539),
    "gs25-bonjang-instant-spicy-udon": (152, 1052),
    "acecook-omotenashi-kuroshichimi-chukasoba": (432, 2000),
    "acecook-omotenashi-kuroshichimi-udon": (446, 2551),
    "sanyo-cupstar-karaguchi-onomichi-chukasoba": (447, 2947),
    "sanyo-newtantan-misotan-tatebig": (408, 2783),
    "waiwai-wow-moopad-cumin-th": (472, 1597),
    "waiwai-wow-pork-ribs-black-pepper-th": (458, 1764),
    "waiwai-wow-spicy-crispy-chicken-th": None,
    "haohao-mixao-tom-xao-chua-ngot-vn": (481, 1291),
    "weilih-yiduzan-cilantro-beef-noodle-tw": (294, 1212),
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
            tail = ko[wid.end():wid.end() + 48]
            stop = re.search(r"[.)]", tail)
            seg = tail[:stop.start()] if stop else tail
            nm = re.search(r"나트륨\s*([\d,]+)\s*mg", seg)
            n100 = int(int(nm.group(1).replace(",", "")) / float(wid.group(1)) * 100 + 0.5) if nm else None
            check("%s 100g 나트륨 %s" % (it["id"], exp[1]), n100 == exp[1], n100)

# README / DEPLOY 동기화
check("README 806종", "806종" in readme)
check("README v61", "v61" in readme)
check("README i18n 661키·806종·73곳", "UI 661키" in readme and "라면 이름 806종" in readme and "제조사 73곳" in readme)
check("DEPLOY 806종", "806종" in deploy and "793종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
