# -*- coding: utf-8 -*-
"""v60 정적 메타 검증 — 종수 793·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v60 올림픽 100g당 칩."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v60 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 793종", len(ids) == 793, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v60", 'foot:["Ramen Dex · v60","Ramen Dex · v60"]' in app)
check("index ?v=60 4곳", html.count("?v=60") == 4, html.count("?v=60"))
check("index ?v=59 0곳", html.count("?v=59") == 0, html.count("?v=59"))
check("index footNote v60", '<span id="footNote">Ramen Dex · v60</span>' in html)
check("seed 헤더 v60", "기본 793종 시드 (v60: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 793", ins == 793, ins)
check("seed sort_no 782~793", all((", 'seed', %d)" % n) in seed for n in range(782, 794)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 750종 돌파 배지 유지
check("distBadge 750 ko/en 유지", 'distBadge:["750종 돌파","Past 750"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 750 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破750种", "750種突破", "เกิน 750 ชนิด", "Vượt 750 loại", "Más de 750"]))

# v60 기능 — 올림픽 대결 카드 100g당 지표 비교 칩
check("olyP100HTML 정의", "function olyP100HTML(it, rival)" in app)
oly = app[app.index("function olyP100HTML(it, rival)"):app.index("function olyCardHTML(it, rival)")]
check("olyP100HTML per100Of·PER100_AVG·dp100Delta·pkP100Badge 재사용", "per100Of(it)" in oly and "PER100_AVG.kcal" in oly and "PER100_AVG.na" in oly and "dp100Delta(" in oly and 't("pkP100Badge")' in oly)
check("olyP100HTML PER100 없으면 생략", 'if (!v || !v.kcal) return "";' in oly)
check("olyP100HTML 나트륨 null → 칼로리만", "if (v.na !== null)" in oly and "oly-p100-sep" in oly)
check("olyP100HTML data-olyp100 kcal·na", 'data-olyp100="kcal"' in oly and 'data-olyp100="na"' in oly)
check("olyP100HTML 낮은 쪽 .win", '" win" : ""' in oly and "class=\"oly-p100-i' + kWin" in oly and "class=\"oly-p100-i' + nWin" in oly)
check("olyCardHTML(it, rival) 칩 삽입", "function olyCardHTML(it, rival)" in app and "olyP100HTML(it, rival) +" in app)
check("renderOlyMatch A/B 상호 전달", "olyCardHTML(a, b)" in app and "olyCardHTML(b, a)" in app)
check("styles .oly-p100 규칙", ".oly-p100{" in css and ".oly-p100-t{" in css and ".oly-p100-i b{" in css and ".oly-p100-i.win{" in css and "#F2FBF4" in css and "#12724B" in css)
check("styles 360px oly-p100 미디어쿼리", "@media (max-width:360px){.oly-p100{" in css)
check("v59 p100SortFlag 유지", "function p100SortFlag(item)" in app and "p100SortFlag(item)" in app)
check("v48~v58 sim-p100·simP100HTML 유지", "function simP100HTML(r)" in app and ".sim-p100{" in css)
check("확정 로고·낙관 도장 유지", 'id="app-logo-mark"' in html and "data:image/" in html and "brand-mark" in html)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

# 통화 맵 (일본 4·해외 4)
cur = [("seven-premium-edamame-salmon-cream-udon", "JPY"), ("seven-premium-ebi-bisque-noodle", "JPY"),
       ("maruchan-seimen-cup-korean-seafood-chanpon", "JPY"), ("seven-premium-tororo-konbu-ume-udon", "JPY"),
       ("nissin-cup-noodles-protein-rich-savory-beef-us", "USD"), ("nissin-cup-noodles-protein-rich-savory-chicken-us", "USD"),
       ("haohao-sa-te-hanh-tim-vn", "VND"), ("shuishui-zaoka-numbing-milky-beef-noodle-tw", "TWD")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["gs25-ghwahchun-bul-jjajang", "ottogi-yukgaejang-smallcup", "chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold"]:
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

# 신규 12종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 9종 데이터 있음, 두부면 2종은 100g당 80kcal 미만으로 도감 PER100 제외, TW 1종은 미확인(열량 없음) → 제외
expect_p100 = {
    "gs25-ghwahchun-bul-jjajang": (297, 781),
    "ottogi-yukgaejang-smallcup": (466, 1587),
    "chungjungone-kongdambaek-plus": (57, 50),
    "chungjungone-kongdambaek-gold": (20, 57),
    "seven-premium-edamame-salmon-cream-udon": (361, 2561),
    "seven-premium-ebi-bisque-noodle": (435, 2312),
    "maruchan-seimen-cup-korean-seafood-chanpon": (341, 2394),
    "seven-premium-tororo-konbu-ume-udon": (352, 2916),
    "nissin-cup-noodles-protein-rich-savory-beef-us": (444, 1931),
    "nissin-cup-noodles-protein-rich-savory-chicken-us": (444, 2056),
    "haohao-sa-te-hanh-tim-vn": (459, 2091),
    "shuishui-zaoka-numbing-milky-beef-noodle-tw": None,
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
check("README 793종", "793종" in readme)
check("README v60", "v60" in readme)
check("README i18n 661키·793종·73곳", "UI 661키" in readme and "라면 이름 793종" in readme and "제조사 73곳" in readme)
check("DEPLOY 793종", "793종" in deploy and "781종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
