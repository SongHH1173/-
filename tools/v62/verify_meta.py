# -*- coding: utf-8 -*-
"""v62 정적 메타 검증 — 종수 820·신규 14종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·순위 행 100g당 칩."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v62 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 820종", len(ids) == 820, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v62", 'foot:["Ramen Dex · v62","Ramen Dex · v62"]' in app)
check("index ?v=62 4곳", html.count("?v=62") == 4, html.count("?v=62"))
check("index ?v=61 0곳", html.count("?v=61") == 0, html.count("?v=61"))
check("index footNote v62", '<span id="footNote">Ramen Dex · v62</span>' in html)
check("seed 헤더 v62", "기본 820종 시드 (v62: 신규 14종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 820", ins == 820, ins)
check("seed sort_no 807~820", all((", 'seed', %d)" % n) in seed for n in range(807, 821)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 800종 돌파 배지 유지
check("distBadge 800 ko/en 유지", 'distBadge:["800종 돌파","Past 800"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 800 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破800种", "800種突破", "เกิน 800 ชนิด", "Vượt 800 loại", "Más de 800"]))

# v62 기능 — 순위 행 100g당 지표 칩
check("rankP100HTML 정의", "function rankP100HTML(it)" in app)
fn = app[app.index("function rankP100HTML(it)"):app.index("function renderRank()")]
check("rankP100HTML per100Of·PER100_AVG·dp100Delta·pkP100Badge 재사용", "per100Of(it)" in fn and "PER100_AVG.kcal" in fn and "PER100_AVG.na" in fn and "dp100Delta(" in fn and 't("pkP100Badge")' in fn)
check("rankP100HTML data-rankp100 kcal/na/1", 'data-rankp100="kcal"' in fn and 'data-rankp100="na"' in fn and 'data-rankp100="1"' in fn)
check("rankP100HTML PER100 없으면 생략", 'if (!v || !v.kcal) return "";' in fn)
check("rankP100HTML 나트륨 null이면 칼로리만", "if (v.na !== null)" in fn and "rank-p100-sep" in fn)
rk = app[app.index("function renderRank()"):app.index("/* ---------- render: discontinued petition")]
check("renderRank 일반·맵기 행 모두 rankP100HTML(it)", rk.count("rankP100HTML(it)") == 2, rk.count("rankP100HTML(it)"))
check("styles .rank-p100 규칙", ".rank-p100{" in css and ".rank-p100-t{" in css and ".rank-p100-i.win{" not in css and ".rank-p100-sep{" in css)
check("styles .rank-p100 flex-wrap·360px", "flex:0 0 100%" in css and "@media (max-width:360px){.rank-p100{" in css)
check("v61 olyP100HTML 유지", "function olyP100HTML(it, rival)" in app)
check("v60 .oly-p100 규칙 유지", ".oly-p100{" in css and ".oly-p100-t{" in css)
check("가격 통화 맵 유지·p100SortFlag 유지", "function p100SortFlag(item)" in app and "const PRICE_CUR_BY_ID" in app)
check("확정 로고·낙관 도장 유지", 'id="app-logo-mark"' in html and "data:image/" in html and "brand-mark" in html)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

cur = [("samyang-swicy-buldak-big-cup-jp", "JPY"), ("seicomart-toridashi-shio-soba", "JPY"),
       ("seven-premium-kuro-mayu-tonkotsu", "JPY"), ("seven-premium-gold-tomita-tonkotsu-gyokai", "JPY"),
       ("seven-premium-wakame-asari-shio", "JPY"),
       ("nomi-umami-beef-us", "USD"), ("nomi-golden-chicken-us", "USD"), ("nomi-tokyo-curry-us", "USD"), ("nomi-black-garlic-us", "USD"),
       ("nissin-th-korean-hot-chili-carbonara-cup", "THB")]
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
    "homeplus-chunsam-jjajang-nonfried": (333, 1622),
    "homeplus-leebong-jjamppong-nonfried": (357, 1776),
    "nobrand-ramyeon-han-geureut": (417, 1565),
    "cu-ganjjamppong-bokkeum-noodle": None,
    "samyang-swicy-buldak-big-cup-jp": (389, 824),
    "seicomart-toridashi-shio-soba": (420, 2882),
    "seven-premium-kuro-mayu-tonkotsu": (402, 2579),
    "seven-premium-gold-tomita-tonkotsu-gyokai": (412, 2381),
    "seven-premium-wakame-asari-shio": (428, 3145),
    "nomi-umami-beef-us": (371, 1016),
    "nomi-golden-chicken-us": (355, 1129),
    "nomi-tokyo-curry-us": (355, 1065),
    "nomi-black-garlic-us": (419, 1903),
    "nissin-th-korean-hot-chili-carbonara-cup": (457, 1686),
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

check("README 820종", "820종" in readme)
check("README v62", "v62" in readme)
check("README i18n 661키·820종·75곳", "UI 661키" in readme and "라면 이름 820종" in readme and "제조사 75곳" in readme)
check("DEPLOY 820종", "820종" in deploy and "806종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
