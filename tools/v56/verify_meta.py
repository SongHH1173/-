# -*- coding: utf-8 -*-
"""v56 정적 메타 검증 — 종수 740·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v56 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v56 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 740종", len(ids) == 740, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v56", 'foot:["Ramen Dex · v56","Ramen Dex · v56"]' in app)
check("index ?v=56 4곳", html.count("?v=56") == 4, html.count("?v=56"))
check("index ?v=55 0곳", html.count("?v=55") == 0, html.count("?v=55"))
check("index footNote v56", '<span id="footNote">Ramen Dex · v56</span>' in html)
check("seed 헤더 v56", "기본 740종 시드 (v56: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 740", ins == 740, ins)
check("seed sort_no 729~740", all((", 'seed', %d)" % n) in seed for n in range(729, 741)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v56 기능 — ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄
check("t5P100HTML 정의", "function t5P100HTML()" in app)
check("renderT5P100 정의", "function renderT5P100()" in app)
check("listP100Avg·PER100_AVG·dp100Delta 재사용",
      "const s = listP100Avg(list.map(find).filter(Boolean));" in app
      and "dp100Delta(s.kcal, PER100_AVG.kcal)" in app and "dp100Delta(s.na, PER100_AVG.na)" in app)
check("TOP 5 비었거나 지표 0종이면 빈 문자열", 'if (!list.length) return "";' in app and 'if (s.n <= 0) return "";' in app)
check("나트륨 없으면 칼로리만(if (s.na !== null))", "if (s.na !== null) {" in app)
check("renderTop5가 renderT5P100 호출", "renderT5P100();" in app)
check("index #t5P100 자리", '<div class="t5-p100" id="t5P100" hidden></div>' in html)
check("el.t5P100 등록", 'el.t5P100 = $("#t5P100");' in app)
check("S 키 t5P100Avg/t5P100Base ko/en", 't5P100Avg:["TOP 5 100g당 평균","TOP 5 per-100 g avg"]' in app and 't5P100Base:["TOP 5 중 100g당 지표 {n}종 기준","across {n} of your TOP 5 with per-100 g data"]' in app)
check("styles .t5-p100", ".t5-p100{" in css and ".t5-p100[hidden]{display:none}" in css and ".t5-p100-i b{" in css and ".t5-p100-base{" in css)
check("400px 미디어쿼리", "@media (max-width:400px){.t5-p100{" in css)
check("분포 배지 700종 돌파 유지", 'distBadge:["700종 돌파","Past 700"]' in app)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

# 통화 맵 (해외·일본 9종)
cur = [("seven-premium-tomita-buta-mazesoba", "JPY"), ("seven-premium-sumire-allstars-miso", "JPY"),
       ("seven-premium-ninniku-shoyu-mazesoba", "JPY"), ("maruchan-tanakashoten-karaoni-tonkotsu", "JPY"),
       ("myojo-bakuabura-haitoku-aburasoba", "JPY"),
       ("nongshim-bowl-noodle-chipotle-shrimp-us", "USD"), ("nongshim-bowl-noodle-spicy-cheese-us", "USD"),
       ("weilih-cup-noodle-stewed-beef-tw", "TWD"), ("vedan-suiyuan-mala-milk-hotpot-noodle-tw", "TWD"),
       ("weilih-cup-noodle-hot-sour-shrimp-tw", "TWD")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["cu-cheatkey-myeolchi-kalguksu", "seven-select-squid-alive-bokkeum-myeon", "gs25-teumsae-bigim-myeon"]:
    check("국내 신규 원화 유지 %s" % k, ('"%s":' % k) not in curblock)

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
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 700 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破700种", "700種突破", "700 ชนิด", "Vượt 700", "Más de 700"]))

# 신규 12종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 10종 데이터 있음, 1종(치트키 멸치칼국수) 미확인, 1종(とみ田) 총중량 미확인
expect_p100 = {
    "seven-select-squid-alive-bokkeum-myeon": (402, 1140),
    "gs25-teumsae-bigim-myeon": (434, 1372),
    "seven-premium-sumire-allstars-miso": (321, 2218),
    "seven-premium-ninniku-shoyu-mazesoba": (460, 1543),
    "maruchan-tanakashoten-karaoni-tonkotsu": (457, 2183),
    "nongshim-bowl-noodle-chipotle-shrimp-us": (453, 2116),
    "nongshim-bowl-noodle-spicy-cheese-us": (442, 2128),
    "weilih-cup-noodle-stewed-beef-tw": (461, 2611),
    "weilih-cup-noodle-hot-sour-shrimp-tw": (460, 2723),
    "vedan-suiyuan-mala-milk-hotpot-noodle-tw": (479, 2042),
}
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    na = re.search(r"나트륨\s*[\d,]+\s*mg", ko)
    if it["id"] == "cu-cheatkey-myeolchi-kalguksu":
        check("%s 열량·나트륨 비움" % it["id"], kcal is None and na is None and "미확인" in ko)
    elif it["id"] == "seven-premium-tomita-buta-mazesoba":
        check("%s 열량·나트륨 표기·총중량 미확인" % it["id"], kcal is not None and na is not None and "총 중량은 확인되지 않아 미확인" in ko)
        w = re.search(r"(\d+(?:\.\d+)?)\s*g\s*\(?[^)]{0,12}\)?\s*(\d[\d,]*)\s*kcal", ko)
        check("%s 100g당 오인식 없음(면 130g 앞 750kcal 아님)" % it["id"], w is None)
    else:
        only_release_unknown = (it["released"] == "" and "출시일은 확인되지 않아 미확인" in ko)
        check("%s 열량·나트륨 표기" % it["id"], kcal is not None and na is not None and ("미확인" not in ko or only_release_unknown))
        w = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal", ko)
        check("%s 100g당 패턴" % it["id"], bool(w))
        if w:
            k100 = round(int(w.group(2).replace(",", "")) / float(w.group(1)) * 100)
            check("%s 100g kcal %d" % (it["id"], expect_p100[it["id"]][0]), k100 == expect_p100[it["id"]][0], k100)

# README / DEPLOY 동기화
check("README 740종", "740종" in readme)
check("README v56", "v56" in readme)
check("README i18n 661키", "UI 661키" in readme and "라면 이름 740종" in readme and "제조사 66곳" in readme)
check("DEPLOY 740종", "740종" in deploy and "728종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
