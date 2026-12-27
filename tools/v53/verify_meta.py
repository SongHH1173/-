# -*- coding: utf-8 -*-
"""v53 정적 메타 검증 — 종수 702·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v53 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v53 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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

start = app.index("const RAMEN = [")
end = app.index("\n];", start)
ram = app[start:end]
ids = re.findall(r'\n    id:"([^"]+)"', ram)
check("RAMEN 702종", len(ids) == 702, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v53", 'foot:["Ramen Dex · v53","Ramen Dex · v53"]' in app)
check("index ?v=53 4곳", html.count("?v=53") == 4, html.count("?v=53"))
check("index footNote v53", '<span id="footNote">Ramen Dex · v53</span>' in html)
check("seed 헤더 v53", "기본 702종 시드 (v53: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 702", ins == 702, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v53 기능 — 상세 시트 ‘같은 국가 평균 대비’ 100g당 비교
check("per100CountryRow 정의", "function per100CountryRow(item)" in app)
check("per100HTML 국가 줄 연결", "per100CountryRow(item) +" in app)
check("distP100List 재사용", "const list = distP100List();" in app and "if (!c || c.n < 2) return \"\";" in app)
check("국가 비교 칩 data-cp100", 'data-cp100="kcal"' in app and 'data-cp100="na"' in app)
check("국가 비교 줄 id·data", 'id="p100Ctry"' in app and 'data-p100ctry="' in app)
check("나트륨 없으면 칼로리만", "if (c.na && v.na !== null)" in app)
check("p100CtryLabel S 키 ko/en", 'p100CtryLabel:["{c} 평균 대비","vs {c} average"]' in app)
check("styles .d-p100-ctry", ".d-p100-ctry{" in css and ".d-p100-ci{" in css)
check("분포 배지 700종 돌파 ko/en", 'distBadge:["700종 돌파","Past 700"]' in app)
check("650 배지 잔재 없음(ko/en)", "650종 돌파" not in app and "Past 650" not in app)

# 통화 맵
for k, cur in [("maruchan-ganbare-jukensei-iriko-udon", "JPY"), ("maruchan-ganbare-jukensei-iriko-shoyu", "JPY"),
               ("acecook-tatelong-wakame-bancho-ninniku-shoyu", "JPY"),
               ("sanyo-hotate-biyori-hotate-chowder-noodle", "JPY"), ("sanyo-sapporo-ichiban-ramen-hisui-jidori-shio", "JPY"),
               ("nissin-cup-noodles-texas-bbq-us", "USD"), ("nissin-cup-noodles-lemon-pepper-wings-us", "USD"),
               ("maruchan-gold-spicy-creamy-chicken-us", "USD"),
               ("unipresident-dabutie-bianjiang-mayouji-tw", "TWD"),
               ("indomie-hype-abis-nyemek-banglahdese-kari-id", "IDR")]:
    check("통화 맵 %s=%s" % (k, cur), ('"%s":"%s"' % (k, cur)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["ottogi-light-cupnoodle-rose", "ottogi-light-cupnoodle-jjimdak", "hanil-jinhan-sagol-tteokkalguksu"]:
    check("국내 신규 원화 유지 %s" % k, ('"%s":' % k) not in curblock)

# 포스터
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
for k, v in UI.items():
    for l in langs:
        check("UI 키 %s.%s" % (k, l), bool(v.get(l)) and not H.search(v[l]))
for k, v in UI.items():
    check("i18n.js 에 %s 있음" % k, (k + ":") in i18n)
check("i18n.js p100CtryLabel 에 {c}", 'p100CtryLabel: {zh:"与{c}平均值相比"' in i18n)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 700", bool(dbm) and all(x in dbm.group(1) for x in ["突破700种", "700種突破", "700 ชนิด", "Vượt 700", "Más de 700"]))
check("i18n distBadge 650 잔재 없음", bool(dbm) and "650" not in dbm.group(1))

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서로 계산되는 신규 항목(한일 떡칼국수 제외 12종)
for it in ITEMS:
    p100 = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal", it["desc"]["ko"])
    if it["id"] == "hanil-jinhan-sagol-tteokkalguksu":
        check("한일 떡칼국수 열량 미확인(PER100 없음)", p100 is None)
    else:
        check("PER100 파싱 %s" % it["id"], p100 is not None)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
