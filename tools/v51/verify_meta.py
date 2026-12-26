# -*- coding: utf-8 -*-
"""v51 정적 메타 검증 — 종수 676·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v51 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v51 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 676종", len(ids) == 676, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v51", 'foot:["Ramen Dex · v51","Ramen Dex · v51"]' in app)
check("index ?v=51 4곳", html.count("?v=51") == 4, html.count("?v=51"))
check("index footNote v51", '<span id="footNote">Ramen Dex · v51</span>' in html)
check("seed 헤더 v51", "기본 676종 시드 (v51: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 676", ins == 676, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v51 기능 — 내 수집 통계 100g당 평균 지표
check("statsP100HTML 정의", "function statsP100HTML(s)" in app and "statsP100HTML(s)" in app)
check("collectionStats p100 계산", "p100Kcal: p100KN ? Math.round(p100K / p100KN) : null" in app and "p100Na: p100NaN ? Math.round(p100Na / p100NaN) : null" in app)
check("statsShareText p100 줄", 't("statsP100Line") + ": " + p100txt' in app)
check("statsP100 블록 id", 'id=\\"statsP100\\"' in app or "id=\\\"statsP100\\\"" in app or 'id="statsP100"' in app)
check("statsP100 S 키 ko/en", 'statsP100Title:["먹어본 100g당 평균","Your per-100 g average"]' in app and 'statsP100Need:["100g당 정보가 있는 라면을 먹어보면 도감 평균과 비교해 드려요"' in app and 'statsP100Count:["{n}종 기준","based on {n} items"]' in app)
check("styles .st-p100", ".st-p100{" in css and ".st-p100-need{" in css)
check("분포 배지 650종 돌파 ko/en", 'distBadge:["650종 돌파","Past 650"]' in app)

# 통화 맵
for k, cur in [("acecook-otoriyose-nippon-hanasaki-crab-shoyu", "JPY"), ("acecook-otoriyose-nippon-ise-ebi-miso", "JPY"),
               ("acecook-otoriyose-nippon-oma-tuna-shio", "JPY"), ("acecook-supercup-1-5-shibire-tantanmen", "JPY"),
               ("myojo-ippei-chan-omori-kohaku-mayo", "JPY"),
               ("nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "USD"), ("nissin-cup-noodles-wings-garlic-parmesan-us", "USD"),
               ("mie-sedaap-cup-goreng-pedas-dinamit-id", "IDR"), ("cj-ohya-mi-kuah-ayam-bawang-id", "IDR"),
               ("haohao-premium-mi-tron-sa-te-tom-tac-vn", "VND")]:
    check("통화 맵 %s=%s" % (k, cur), ('"%s":"%s"' % (k, cur)) in app)
for k in ["ottogi-deep-carbonara-jin-jjamppong", "samyang-maepteng-cool-spicy-bibim-kimchi", "ottogi-jin-ramen-slightly-spicy-big-cup"]:
    check("국내 신규 원화 유지 %s" % k, ('"%s":' % k) not in app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")])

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
for k, v in BRANDS.items():
    for l in langs:
        check("제조사 %s.%s" % (k, l), bool(v[l]) and not H.search(v[l]))
for k, v in UI.items():
    for l in langs:
        check("UI 키 %s.%s" % (k, l), bool(v.get(l)) and not H.search(v[l]))
for k, v in UI.items():
    check("i18n.js 에 %s 있음" % k, (k + ":") in i18n)
check("i18n.js 에 statsP100Count 있음", "statsP100Count:" in i18n)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 650", bool(dbm) and all(x in dbm.group(1) for x in ["突破650种", "650種突破", "650 ชนิด", "Vượt 650", "Más de 650"]))

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
