# -*- coding: utf-8 -*-
"""v59 정적 메타 검증 — 종수 781·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기·v59 기능."""
import io, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v59 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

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
check("RAMEN 781종", len(ids) == 781, len(ids))
check("RAMEN id 중복 0", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v59", 'foot:["Ramen Dex · v59","Ramen Dex · v59"]' in app)
check("index ?v=59 4곳", html.count("?v=59") == 4, html.count("?v=59"))
check("index ?v=58 0곳", html.count("?v=58") == 0, html.count("?v=58"))
check("index footNote v59", '<span id="footNote">Ramen Dex · v59</span>' in html)
check("seed 헤더 v59", "기본 781종 시드 (v59: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 781", ins == 781, ins)
check("seed sort_no 770~781", all((", 'seed', %d)" % n) in seed for n in range(770, 782)))
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 750종 돌파 배지 유지
check("distBadge 750 ko/en 유지", 'distBadge:["750종 돌파","Past 750"]' in app)
dbm = re.search(r"distBadge:\s*\{([^\n]*)\}", i18n)
check("i18n distBadge 5개 언어 750 유지", bool(dbm) and all(x in dbm.group(1) for x in ["突破750种", "750種突破", "เกิน 750 ชนิด", "Vượt 750 loại", "Más de 750"]))

# v59 기능 — 100g당 정렬(p100kcal·p100na) 카드 칩
check("p100SortFlag 정의", "function p100SortFlag(item)" in app)
flag_fn = app[app.index("function p100SortFlag(item)"):app.index("function cupCookText(item)")]
check("p100SortFlag PER100 없으면 빈 문자열", "const v = per100Of(item);" in flag_fn and 'if (!v) return "";' in flag_fn)
check("p100SortFlag pkP100Badge 라벨 재사용", 't("pkP100Badge")' in flag_fn and 'class="p100-chip-t"' in flag_fn)
check("p100SortFlag dp100Delta·PER100_AVG 재사용", "dp100Delta(v.kcal, PER100_AVG.kcal)" in flag_fn and "dp100Delta(v.na, PER100_AVG.na)" in flag_fn)
check("p100SortFlag p100na 나트륨 null 생략", 'if (v.na === null) return "";' in flag_fn)
check("p100SortFlag data-p100sort kcal/na", 'data-p100sort="kcal"' in flag_fn and 'data-p100sort="na"' in flag_fn)
check("p100SortFlag p100-flag 클래스 유지", 'class="p100-flag p100-chip"' in flag_fn)
rl = app[app.index("function renderList()"):app.index("function renderList()") + 9000]
check("renderList가 p100SortFlag 호출", "p100SortFlag(item)" in rl)
check("styles .p100-chip 규칙", ".p100-chip{" in css and ".p100-chip-t{" in css and ".p100-chip b{" in css)
check("styles 360px p100-chip 미디어쿼리", "@media (max-width:360px){.p100-chip{" in css)
check("v48 sim-p100 규칙 유지", ".sim-p100{" in css and ".sim-p100-t{" in css)
check("v57/v58 simP100HTML 유지", "function simP100HTML(r)" in app and "simP100HTML(r) +" in app)
check("확정 로고·낙관 도장 유지", 'id="app-logo-mark"' in html and "data:image/" in html)
check("국가별 순위·올림픽 구조 유지", "NATION_IDS" in app and "olympics" in app.lower())
check("확정 로고(낙관 도장) 마크 유지", 'id="app-logo-mark"' in html and "brand-mark" in html and "data:image/" in html)

# 통화 맵 (일본 4·해외 4)
cur = [("yamadai-sugomen-negimiso-udon-hen", "JPY"), ("sanyo-tenkaippin-kyoto-toripaitan-tatebig", "JPY"),
       ("acecook-jut-wonton-wasabi-shio", "JPY"), ("maruchan-aka-tanuki-ten-udon", "JPY"),
       ("yumyum-jumbo-pork-nam-tok-dry-th", "THB"), ("yumyum-cup-tom-saep-isan-th", "THB"),
       ("popmie-pokemon-chicken-yuzu-id", "IDR"), ("popmie-pokemon-spicy-torimen-id", "IDR")]
for k, c in cur:
    check("통화 맵 %s=%s" % (k, c), ('"%s":"%s"' % (k, c)) in app)
curblock = app[app.index("const PRICE_CUR_BY_ID"):app.index("function currencyOf")]
for k in ["nongshim-tteokgukmyeon", "paldo-handon-ramen", "cu-hanil-kakiage-tempura-udon", "ottogi-myeonsarang-yeol-kimchi-udon"]:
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

# 100g당 지표 파서: 10종 데이터 있음(팝미 2종은 나트륨 null), 윰윰 2종은 미확인(열량 없음) → PER100 제외
expect_p100 = {
    "nongshim-tteokgukmyeon": (363, 1513),
    "paldo-handon-ramen": (414, 1676),
    "cu-hanil-kakiage-tempura-udon": (196, 881),
    "ottogi-myeonsarang-yeol-kimchi-udon": (172, 857),
    "yamadai-sugomen-negimiso-udon-hen": (324, 2068),
    "sanyo-tenkaippin-kyoto-toripaitan-tatebig": (443, 2712),
    "acecook-jut-wonton-wasabi-shio": (440, 2358),
    "maruchan-aka-tanuki-ten-udon": (460, 2358),
    "popmie-pokemon-chicken-yuzu-id": (467, None),
    "popmie-pokemon-spicy-torimen-id": (443, None),
}
excluded = ["yumyum-jumbo-pork-nam-tok-dry-th", "yumyum-cup-tom-saep-isan-th"]
for it in ITEMS:
    ko = it["desc"]["ko"]
    kcal = re.search(r"\d[\d,]*\s*kcal", ko)
    na = re.search(r"나트륨\s*[\d,]+\s*mg", ko)
    wid = re.search(r"(\d+(?:\.\d+)?)\s*g(?:\([^)]*\))?\s*·?\s*(\d[\d,]*)\s*kcal", ko)
    if it["id"] in expect_p100:
        check("%s 열량 표기" % it["id"], kcal is not None)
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
            check("%s 100g 나트륨 %s" % (it["id"], expect_p100[it["id"]][1]), n100 == expect_p100[it["id"]][1], n100)
            if expect_p100[it["id"]][1] is None:
                check("%s 나트륨 미확인 표기" % it["id"], "나트륨 미확인" in ko)
    else:
        check("%s PER100 제외(열량 미확인)" % it["id"], kcal is None and wid is None and "미확인" in ko)

# README / DEPLOY 동기화
check("README 781종", "781종" in readme)
check("README v59", "v59" in readme)
check("README i18n 661키·781종·72곳", "UI 661키" in readme and "라면 이름 781종" in readme and "제조사 72곳" in readme)
check("DEPLOY 781종", "781종" in deploy and "769종" not in deploy)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
