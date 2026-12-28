# -*- coding: utf-8 -*-
"""v55 정적 메타 검증 — 종수 728·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v55 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v55 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 728종", len(ids) == 728, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v55", 'foot:["Ramen Dex · v55","Ramen Dex · v55"]' in app)
check("index ?v=55 4곳", html.count("?v=55") == 4, html.count("?v=55"))
check("index ?v=54 0곳", html.count("?v=54") == 0, html.count("?v=54"))
check("index footNote v55", '<span id="footNote">Ramen Dex · v55</span>' in html)
check("seed 헤더 v55", "기본 728종 시드 (v55: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 728", ins == 728, ins)
check("seed sort_no 716~728", all((", 'seed', %d)" % n) in seed for n in range(716, 729)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v55 기능 — ‘오늘 뭐 먹지?’ 결과 카드 100g당 지표 배지
check("pickP100HTML 정의", "function pickP100HTML(item)" in app)
check("pickP100HTML가 per100Of·PER100_AVG·dp100Delta 재사용",
      "const v = per100Of(item);" in app and "dp100Delta(v.kcal, PER100_AVG.kcal)" in app and "dp100Delta(v.na, PER100_AVG.na)" in app)
check("PER100 없으면 빈 문자열", 'if (!v) return "";' in app)
check("나트륨 없으면 칼로리만(if (v.na !== null))", "if (v.na !== null) {" in app)
check("renderPicker가 pickP100HTML 호출", "pickP100HTML(picked) +" in app)
check("v50 토글 연결(ui.pk.p100kcal || ui.pk.p100na)", "const hi = ui.pk.p100kcal || ui.pk.p100na;" in app and "data-pk100on=\"1\"" in app)
check("S 키 pkP100Badge ko/en", 'pkP100Badge:["100g당","per 100 g"]' in app)
check("styles .pk-p100", ".pk-p100{" in css and ".pk-p100.hi{" in css and ".pk-p100-i b{" in css and ".pk-p100-i[data-pk100on]" in css)
check("360px 미디어쿼리", "@media (max-width:360px){.pk-p100{" in css)
check("분포 배지 700종 돌파 유지", 'distBadge:["700종 돌파","Past 700"]' in app)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())

# 통화 맵 (해외·일본 10종)
cur = [("famima-yasai-tantanmen", "JPY"), ("seven-premium-rayu-niku-soba", "JPY"),
       ("ikemori-kuro-kakumei-soba", "JPY"), ("famima-junren-kaori-shoyu-ramen", "JPY"),
       ("lawson-kitsune-udon-150", "JPY"),
       ("kingcar-kavalan-whisky-beef-noodle-tw", "TWD"), ("vedan-shuangxiangpao-scallion-beef-noodle-tw", "TWD"),
       ("weilih-supiaoxiang-coriander-radish-noodle-tw", "TWD"),
       ("popmie-goreng-cabe-ijo-cup-id", "IDR"), ("cj-ohya-mi-goreng-ayam-pedas-id", "IDR")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["ottogi-jinhan-jang-kaljebi-2p", "mishi-mapssa-cup", "ottogi-cupnoodle-jjasullang"]:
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

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 9종 데이터 있음, 4종 미확인(비움)
expect_p100 = {
    "ottogi-jinhan-jang-kaljebi-2p": (257, 962),
    "mishi-mapssa-cup": (393, 1246),
    "ottogi-cupnoodle-jjasullang": (402, 902),
    "famima-yasai-tantanmen": (365, 2548),
    "seven-premium-rayu-niku-soba": (470, 2288),
    "ikemori-kuro-kakumei-soba": (292, 1983),
    "famima-junren-kaori-shoyu-ramen": (437, 2457),
    "lawson-kitsune-udon-150": (436, 1790),
    "kingcar-kavalan-whisky-beef-noodle-tw": (264, 1132),
}
blank = {"vedan-shuangxiangpao-scallion-beef-noodle-tw", "popmie-goreng-cabe-ijo-cup-id",
         "cj-ohya-mi-goreng-ayam-pedas-id", "weilih-supiaoxiang-coriander-radish-noodle-tw"}
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    na = re.search(r"나트륨\s*[\d,]+\s*mg", ko)
    if it["id"] in blank:
        check("%s 열량·나트륨 비움" % it["id"], kcal is None and na is None and "미확인" in ko)
    else:
        check("%s 열량·나트륨 표기" % it["id"], kcal is not None and na is not None and "미확인" not in ko)
        w = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal", ko)
        if w:
            k100 = round(int(w.group(2).replace(",", "")) / float(w.group(1)) * 100)
            check("%s 100g kcal %d" % (it["id"], expect_p100[it["id"]][0]), k100 == expect_p100[it["id"]][0], k100)

# README / DEPLOY 동기화
check("README 728종", "728종" in readme)
check("README v55", "v55" in readme)
check("README i18n 659키", "UI 659키" in readme and "라면 이름 728종" in readme and "제조사 66곳" in readme)
check("DEPLOY 728종", "728종" in deploy and "기본 715종" not in deploy and "도감 715종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
