# -*- coding: utf-8 -*-
"""v52 정적 메타 검증 — 종수 689·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v52 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v52 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 689종", len(ids) == 689, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v52", 'foot:["Ramen Dex · v52","Ramen Dex · v52"]' in app)
check("index ?v=52 4곳", html.count("?v=52") == 4, html.count("?v=52"))
check("index footNote v52", '<span id="footNote">Ramen Dex · v52</span>' in html)
check("seed 헤더 v52", "기본 689종 시드 (v52: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 689", ins == 689, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v52 기능 — 국가별 100g당 평균 지표 토글 패널
check("distP100List 정의", "function distP100List()" in app and "distP100List().map(c => {" in app)
check("distP100Cache 지연 집계", "let distP100Cache = null;" in app and "distP100Cache = Object.keys(m).map" in app)
check("dp100Delta 정의", "function dp100Delta(v, avg)" in app and "dp100-d " in app)
check("distP100Open 토글 상태", "let distP100Open = false;" in app and "distP100Open = !distP100Open; renderDist(); return;" in app)
check("distP100 버튼·패널 id", 'data-distp100="1"' in app and 'id="distP100"' in app and 'data-dp100row="' in app)
check("distP100 S 키 ko/en", 'distP100Title:["국가별 100g당 평균","Per-100 g country averages"]' in app
      and 'distP100All:["도감 전체 평균","Dex overall average"]' in app
      and 'distP100NoNa:["나트륨 미확인","sodium n/a"]' in app)
check("styles .dist-p100-btn/.dp100-row", ".dist-p100-btn{" in css and ".dp100-row{" in css and ".dp100-d.up{" in css and "@media (max-width:400px){" in css)
check("분포 배지 650종 돌파 ko/en", 'distBadge:["650종 돌파","Past 650"]' in app)

# 통화 맵
for k, cur in [("yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "JPY"), ("yamadai-sugomen-chiba-takeoka-shoyu", "JPY"),
               ("maruchan-zubaan-ninniku-uma-buta-shoyu", "JPY"), ("maruka-peyoung-paella-yakisoba", "JPY"),
               ("sugakiya-shioramen-shinka-ao-togarashi-shio", "JPY"),
               ("maruchan-saucy-noods-sweet-cheese-us", "USD"), ("maruchan-saucy-noods-spicy-chicken-us", "USD"),
               ("indomie-hype-abis-nyemek-jogja-rendang-id", "IDR"),
               ("mama-spicy-chicken-korean-sauce-th", "THB"), ("unipresident-ramendo-tokunou-tonkotsu-tw", "TWD")]:
    check("통화 맵 %s=%s" % (k, cur), ('"%s":"%s"' % (k, cur)) in app)
for k in ["hanil-gangneung-soondubu-udon", "hanil-paju-chicken-kalguksu", "ottogi-jin-ramen-slightly-spicy-small-cup"]:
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
check("i18n.js 에 스가키야 있음", '"스가키야":' in i18n)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 650", bool(dbm) and all(x in dbm.group(1) for x in ["突破650种", "650種突破", "650 ชนิด", "Vượt 650", "Más de 650"]))

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
