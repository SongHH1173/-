# -*- coding: utf-8 -*-
"""v50 정적 메타 검증 — 종수 663·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v50 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v50 import ITEMS, NAMES, BRANDS, UI, DIST_BADGE  # noqa: E402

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
check("RAMEN 663종", len(ids) == 663, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v50", 'foot:["Ramen Dex · v50","Ramen Dex · v50"]' in app)
check("index ?v=50 4곳", html.count("?v=50") == 4, html.count("?v=50"))
check("index footNote v50", '<span id="footNote">Ramen Dex · v50</span>' in html)
check("seed 헤더 v50", "기본 663종 시드 (v50: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 663", ins == 663, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v50 기능 — ‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글
check("p100 기준 상수", "const P100_LOW_KCAL_MAX = 350;" in app and "const P100_LOW_NA_MAX = 1200;" in app)
check("isP100LowKcal/isP100LowNa", "function isP100LowKcal(item)" in app and "function isP100LowNa(item)" in app)
check("pickerPool p100 필터", "if (p.p100kcal && !isP100LowKcal(r)) return false;" in app and "if (p.p100na && !isP100LowNa(r)) return false;" in app)
check("ui.pk p100kcal/p100na 초기값", 'light:false, p100kcal:false, p100na:false, id:null}' in app)
check("토글 버튼 2개", 'data-pktoggle="p100kcal"' in app and 'data-pktoggle="p100na"' in app)
check("p100PickTag", "function p100PickTag(item)" in app and "p100PickTag(picked)" in app)
check("setPk 토글 키", 'key === "light" || key === "p100kcal" || key === "p100na"' in app)
check("pkP100 S 키 ko/en", 'pkP100KcalLow:["100g당 저칼로리 (350kcal 이하)","Low kcal per 100 g (≤ 350 kcal)"]' in app and 'pkP100NaLow:["100g당 저나트륨 (1,200mg 이하)","Low sodium per 100 g (≤ 1,200 mg)"]' in app)
check("분포 배지 650종 돌파 ko/en", 'distBadge:["650종 돌파","Past 650"]' in app)

# 통화 맵
for k, cur in [("nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "JPY"), ("myojo-wakashachiya-koku-uma-curry-udon", "JPY"),
               ("acecook-konshin-ippin-tokusei-wantan-miso-oomori", "JPY"), ("maruchan-qtta-kankoku-rose-cream", "JPY"),
               ("maruchan-shinjun-ya-honjo-kinjiki-tori-chuka", "JPY"),
               ("nongshim-kpdh-shin-ramyun-zoey-us", "USD"), ("nongshim-kpdh-zoey-burger-hero-us", "USD"),
               ("cj-ohya-mi-goreng-creamy-pedas-id", "IDR"), ("cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id", "IDR"),
               ("taiwan-ttl-guai-five-spice-teppan-dry-noodle", "TWD")]:
    check("통화 맵 %s=%s" % (k, cur), ('"%s":"%s"' % (k, cur)) in app)
for k in ["ottogi-cupnoodle-tomyum-rice-noodle", "cu-heyroo-ramyeon-deuktem"]:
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
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 650", bool(dbm) and all(x in dbm.group(1) for x in ["突破650种", "650種突破", "650 ชนิด", "Vượt 650", "Más de 650"]))

# 신규 12종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
