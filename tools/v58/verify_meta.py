# -*- coding: utf-8 -*-
"""v58 정적 메타 검증 — 종수 769·신규 14종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v58 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v58 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 769종", len(ids) == 769, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v58", 'foot:["Ramen Dex · v58","Ramen Dex · v58"]' in app)
check("index ?v=58 4곳", html.count("?v=58") == 4, html.count("?v=58"))
check("index ?v=57 0곳", html.count("?v=57") == 0, html.count("?v=57"))
check("index footNote v58", '<span id="footNote">Ramen Dex · v58</span>' in html)
check("seed 헤더 v58", "기본 769종 시드 (v58: 신규 14종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 769", ins == 769, ins)
check("seed sort_no 756~769", all((", 'seed', %d)" % n) in seed for n in range(756, 770)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 750종 돌파 배지 유지
check("distBadge 750 ko/en 유지", 'distBadge:["750종 돌파","Past 750"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 750 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破750种", "750種突破", "เกิน 750 ชนิด", "Vượt 750 loại", "Más de 750"]))

# v58 기능 — ‘같은 맛, 더 가벼운 선택’ 추천 카드 100g당 지표 칩
check("simP100HTML 정의", "function simP100HTML(r)" in app)
check("simP100HTML per100Of 사용·PER100 없으면 빈 문자열", "const v = per100Of(r);" in app and 'if (!v || !v.kcal) return "";' in app)
check("simP100HTML dp100Delta·PER100_AVG 재사용", "dp100Delta(v.kcal, PER100_AVG.kcal)" in app and "dp100Delta(v.na, PER100_AVG.na)" in app)
check("simP100HTML 나트륨 없으면 칼로리만(if (v.na !== null))", "if (v.na !== null) {" in app)
sim_fn = app[app.index("function simHTML(item)"):app.index("const LIGHTER_KCAL")]
check("simHTML이 simP100HTML 호출", "simP100HTML(r) +" in sim_fn)
lt_fn = app[app.index("function lighterHTML(item)"):app.index("/* ---------- render: list")]
check("lighterHTML이 simP100HTML 호출", "simP100HTML(r) +" in lt_fn)
check("lighterHTML 카드에 sim-delta 유지", "sim-delta" in lt_fn and "tags.map" in lt_fn)
check("styles .sim-p100 규칙 유지", ".sim-p100{" in css and ".sim-p100-t{" in css and ".sim-p100-i b{" in css and ".sim-p100-sep{" in css)
check("360px 미디어쿼리 유지", "@media (max-width:360px){.sim-p100{" in css)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())
check("확정 로고(낙관 도장) 마크 유지", 'id="app-logo-mark"' in html and "brand-mark" in html and "data:image/" in html)

# 통화 맵 (일본 5·해외 5)
cur = [("seven-premium-iidashoten-wantan-shoyu", "JPY"), ("seven-premium-moukotanmen-nakamoto-karashibi-miso", "JPY"),
       ("seven-premium-santoka-asahikawa-tonkotsu-shio", "JPY"), ("seven-premium-ippudo-akamaru-shinmi", "JPY"),
       ("seven-premium-sumire-sapporo-nokomiso", "JPY"),
       ("arih-modern-noodle-doenjang-butter-us", "USD"), ("sun-noodle-jiro-style-garlic-shoyu-us", "USD"),
       ("nissin-thai-signature-spicy-basil-dry-th", "THB"), ("kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", "TWD"),
       ("mama-cup-tom-saep-th", "THB")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["ottogi-oramyeon", "ottogi-jjajangmyeon", "ottogi-odongtongmyeon-cup", "ottogi-snackmyeon-cup"]:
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

# 신규 14종 desc 7개 언어 한글 누출 0 (ko 제외)
for it in ITEMS:
    for l in ["en", "zh", "ja", "th", "vi", "es"]:
        check("desc %s.%s 한글 누출 0" % (it["id"], l), bool(it["desc"][l]) and not H.search(it["desc"][l]))

# 100g당 지표 파서: 11종 데이터 있음, 3종 미확인(열량 없음) → PER100 제외
expect_p100 = {
    "ottogi-oramyeon": (429, 1433),
    "ottogi-jjajangmyeon": (433, 778),
    "ottogi-odongtongmyeon-cup": (415, 1550),
    "ottogi-snackmyeon-cup": (419, 2194),
    "seven-premium-iidashoten-wantan-shoyu": (337, 1978),
    "seven-premium-moukotanmen-nakamoto-karashibi-miso": (444, 1998),
    "seven-premium-santoka-asahikawa-tonkotsu-shio": (386, 2068),
    "seven-premium-ippudo-akamaru-shinmi": (382, 2437),
    "seven-premium-sumire-sapporo-nokomiso": (399, 2195),
    "sun-noodle-jiro-style-garlic-shoyu-us": (205, 729),
    "nissin-thai-signature-spicy-basil-dry-th": (455, 2061),
}
excluded = ["arih-modern-noodle-doenjang-butter-us", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", "mama-cup-tom-saep-th"]
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    na = re.search(r"나트륨\s*[\d,]+\s*mg", ko)
    wid = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\([^)]*\))?\s*·?\s*(\d[\d,]*)\s*kcal", ko)
    if it["id"] in expect_p100:
        check("%s 열량·나트륨 표기" % it["id"], kcal is not None and na is not None and "열량은 미확인" not in ko and "나트륨은 미확인" not in ko and "나트륨 미확인" not in ko)
        w = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal", ko)
        check("%s 100g당 패턴" % it["id"], bool(w))
        if w:
            k100 = int(int(w.group(2).replace(",", "")) / float(w.group(1)) * 100 + 0.5)
            check("%s 100g kcal %d" % (it["id"], expect_p100[it["id"]][0]), k100 == expect_p100[it["id"]][0], k100)
            tail = ko[w.end():w.end() + 48]
            stop = re.search(r"[.)]", tail)
            seg = tail[:stop.start()] if stop else tail
            nm = re.search(r"나트륨\s*([\d,]+)\s*mg", seg)
            n100 = int(int(nm.group(1).replace(",", "")) / float(w.group(1)) * 100 + 0.5) if nm else None
            check("%s 100g 나트륨 %d" % (it["id"], expect_p100[it["id"]][1]), n100 == expect_p100[it["id"]][1], n100)
    else:
        check("%s PER100 제외(열량 미확인)" % it["id"], kcal is None and wid is None and "미확인" in ko)
        if it["id"] == "arih-modern-noodle-doenjang-butter-us":
            check("%s 나트륨 1,420mg 표기" % it["id"], "1,420mg" in ko)
        if it["id"] == "mama-cup-tom-saep-th":
            check("%s 나트륨 1,460mg 표기" % it["id"], "1,460mg" in ko)

# README / DEPLOY 동기화
check("README 769종", "769종" in readme)
check("README v58", "v58" in readme)
check("README i18n 661키·769종·72곳", "UI 661키" in readme and "라면 이름 769종" in readme and "제조사 72곳" in readme)
check("DEPLOY 769종", "769종" in deploy and "755종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
