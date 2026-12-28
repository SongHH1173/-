# -*- coding: utf-8 -*-
"""v54 정적 메타 검증 — 종수 715·신규 13종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v54 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v54 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 715종", len(ids) == 715, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v54", 'foot:["Ramen Dex · v54","Ramen Dex · v54"]' in app)
check("index ?v=54 4곳", html.count("?v=54") == 4, html.count("?v=54"))
check("index footNote v54", '<span id="footNote">Ramen Dex · v54</span>' in html)
check("seed 헤더 v54", "기본 715종 시드 (v54: 신규 13종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 715", ins == 715, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# v54 기능 — 도감 필터 결과 100g당 평균 요약 줄
check("listFilterCount 정의", "function listFilterCount()" in app)
check("listP100Avg 정의", "function listP100Avg(list)" in app)
check("listSummaryHTML 정의", "function listSummaryHTML(list)" in app)
check("renderListSummary 정의", "function renderListSummary(list)" in app)
check("renderList에서 요약 줄 렌더", "const list = visibleList();\n  renderListSummary(list);" in app)
check("PER100·per100Of·PER100_AVG·dp100Delta 재사용",
      "const v = per100Of(list[i]);" in app and "dp100Delta(s.kcal, PER100_AVG.kcal)" in app and "dp100Delta(s.na, PER100_AVG.na)" in app)
check("100g 데이터 없으면 수치 숨김(if (s.n > 0))", "if (s.n > 0) {" in app and "if (s.na !== null) {" in app)
check("필터 없음·전체 목록이면 숨김", "const show = listFilterCount() > 0 || list.length !== RAMEN.length;" in app)
check("index #listSum 자리", '<div class="flist-sum" id="listSum" hidden></div>' in html)
check("cache el.listSum", 'el.listSum = $("#listSum")' in app)
check("styles .flist-sum", ".flist-sum{" in css and ".flist-sum-val" in css and ".flist-sum[hidden]" in css)
for k in ["listSumCount", "listSumAvg", "listSumBase"]:
    check("S 키 %s ko/en" % k, (k + ':["') in app)
check("분포 배지 700종 돌파 유지", 'distBadge:["700종 돌파","Past 700"]' in app)

# 통화 맵
for k, cur in [("sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon", "JPY"), ("nissin-cupnoodle-shiromiso", "JPY"),
               ("nissin-donbei-benishoga-tenso", "JPY"),
               ("maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba", "JPY"),
               ("myojo-ippei-chan-kansai-okonomiyaki-yakisoba", "JPY"),
               ("samyang-buldak-taco-us", "USD"), ("jif-peanut-butter-ramen-us", "USD"),
               ("jif-pad-thai-ramen-us", "USD"),
               ("yumyum-sooded-scramble-egg-shrimp-dry-th", "THB"),
               ("yumyum-sooded-pork-ribs-bbq-dry-th", "THB")]:
    check("통화 맵 %s=%s" % (k, cur), ('"%s":"%s"' % (k, cur)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["mijungdang-cream-curry-napjak-dangmyeon", "ottogi-garak-saeng-udon-2p", "ottogi-kkalkkal-jjamppong-kaljebi-2p"]:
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
        check("제조사 i18n.js %s.%s" % (k, l), v[l] in i18n)
for k, v in UI.items():
    for l in langs:
        check("UI 키 %s.%s" % (k, l), bool(v.get(l)) and not H.search(v[l]))
    check("i18n.js 에 %s 있음" % k, (k + ":") in i18n)
    if k != "listSumAvg":
        check("i18n.js %s 에 {n}" % k, all("{n}" in v[l] for l in langs))
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 700 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破700种", "700種突破", "700 ชนิด", "Vượt 700", "Más de 700"]))

# 신규 13종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 9종 데이터 있음, 4종 미확인(비움)
expect_p100 = {
    "mijungdang-cream-curry-napjak-dangmyeon": (235, 615),
    "ottogi-garak-saeng-udon-2p": (258, 1578),
    "ottogi-kkalkkal-jjamppong-kaljebi-2p": (277, 1145),
    "sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon": (439, 2580),
    "nissin-cupnoodle-shiromiso": (488, 2414),
    "myojo-ippei-chan-kansai-okonomiyaki-yakisoba": (448, 1385),
    "samyang-buldak-taco-us": (385, 1222),
    "jif-peanut-butter-ramen-us": (440, 1280),
    "jif-pad-thai-ramen-us": (440, 1387),
}
blank = {"nissin-donbei-benishoga-tenso", "maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba",
         "yumyum-sooded-scramble-egg-shrimp-dry-th", "yumyum-sooded-pork-ribs-bbq-dry-th"}
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    na = re.search(r"나트륨\s*[\d,]+\s*mg", ko)
    if it["id"] in blank:
        check("%s 열량·나트륨 비움" % it["id"], kcal is None and na is None)
    else:
        check("%s 열량·나트륨 표기" % it["id"], kcal is not None and na is not None)

# README / DEPLOY 동기화
check("README 715종", "715종" in readme)
check("README v54", "v54" in readme)
check("DEPLOY 715종", "715종" in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
