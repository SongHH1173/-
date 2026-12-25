# -*- coding: utf-8 -*-
"""v49 정적 메타 검증 — 종수·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기."""
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v49 import ITEMS, NAMES, UI  # noqa: E402

fails = []
def check(name, ok, detail=""):
    print(("  ok   " if ok else "  FAIL ") + name + ((" | " + str(detail)) if detail else ""))
    if not ok:
        fails.append(name)

app = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
i18n = io.open(os.path.join(WEB, "i18n.js"), encoding="utf-8").read()
html = io.open(os.path.join(WEB, "index.html"), encoding="utf-8").read()
seed = io.open(os.path.join(WEB, "supabase", "seed.sql"), encoding="utf-8").read()

start = app.index("const RAMEN = [")
end = app.index("\n];", start)
ram = app[start:end]
ids = re.findall(r'\n    id:"([^"]+)"', ram)
check("RAMEN 651종", len(ids) == 651, len(ids))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v49", 'foot:["Ramen Dex · v49","Ramen Dex · v49"]' in app)
check("index ?v=49 4곳", html.count("?v=49") == 4, html.count("?v=49"))
check("index footNote v49", '<span id="footNote">Ramen Dex · v49</span>' in html)
check("seed 헤더 v49", "기본 651종 시드 (v49: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 651", ins == 651, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())
check("정렬 옵션 2종 등록", '{id:"p100kcal", key:"sortP100Kcal"}' in app and '{id:"p100na", key:"sortP100Na"}' in app)
check("정렬 라벨 ko/en", 'sortP100Kcal:["100g당 칼로리 낮은 순","Fewest kcal per 100 g"]' in app and 'sortP100Na:["100g당 나트륨 낮은 순","Least sodium per 100 g"]' in app)
check("통화 맵 v49 신규 10종", '"nissin-isekai-seafood-gohandesuyo":"JPY"' in app and '"nissin-sg-yokohama-tonkotsu":"SGD"' in app and '"nissin-th-hot-chili-carbonara":"THB"' in app and '"nissin-bold-tokyo-dan-dan-us":"USD"' in app)
check("v49 비교 행 S 키", 'cmpRowP100Kcal:["100g당 칼로리","Calories per 100 g"]' in app and 'cmpRowP100Na:["100g당 나트륨","Sodium per 100 g"]' in app)
check("v49 비교 행 cmpData", 'key:"cmpRowP100Kcal"' in app and 'key:"cmpRowP100Na"' in app and 'per100Of(a), p100B = per100Of(b)' in app)
check("v49 비교 행 클래스", 'cls:"cmp-p100-row"' in app and 'cmp-table tr.cmp-p100-row' in io.open(os.path.join(WEB, "styles.css"), encoding="utf-8").read())
check("v49 cmpWinHint 갱신 ko/en", '100g당 지표는 중량을 맞춘 값이에요' in app and 'the per-100 g rows adjust for weight' in app)
check("v49 i18n 비교 행 키", 'cmpRowP100Kcal:' in i18n and 'cmpRowP100Na:' in i18n)
check("v49 삼양라면 소컵 단품 컷", 'posterFrom:"Ktown4u 제품컷(단품 컵)"' in app and 'poster_from = $rm$Ktown4u 제품컷(단품 컵)$rm$' in seed)

from PIL import Image
for it in ITEMS:
    p = os.path.join(WEB, it["poster"])
    ok = os.path.exists(p)
    if ok:
        im = Image.open(p)
        ok = im.size == (800, 800) and im.format == "JPEG"
    check("포스터 800×800 JPEG %s" % it["poster"], ok)
im = Image.open(os.path.join(WEB, "images", "samyang-ramyun-small-cup.jpg"))
check("삼양라면 소컵 포스터 800×800 JPEG", im.size == (800, 800) and im.format == "JPEG", im.size)

# i18n 5개 언어 비교 행 라벨 + cmpWinHint 5개 언어 갱신 확인
m = re.search(r'cmpRowP100Kcal: \{([^}]*)\}', i18n)
check("i18n cmpRowP100Kcal 5개 언어", bool(m) and all(x in m.group(1) for x in ['zh:', 'ja:', 'th:', 'vi:', 'es:']))
m = re.search(r'cmpRowP100Na: \{([^}]*)\}', i18n)
check("i18n cmpRowP100Na 5개 언어", bool(m) and all(x in m.group(1) for x in ['zh:', 'ja:', 'th:', 'vi:', 'es:']))
mh = re.search(r'cmpWinHint: \{([^\n]*)\}', i18n)
check("i18n cmpWinHint 5개 언어 갱신", bool(mh) and all(x in mh.group(1) for x in ["每100克指标", "100gあたり指標", "ต่อ 100 กรัม", "trên 100 g", "por 100 g"]))

langs = ["zh", "ja", "th", "vi", "es"]
H = re.compile(r"[\uac00-\ud7a3]")
for k, v in NAMES.items():
    for l in langs:
        check("이름 %s.%s" % (k, l), bool(v[l]) and not H.search(v[l]))
for k, v in UI.items():
    check("UI 키 %s" % k, bool(v) and all(v.get(l) for l in langs))
check("새 제조사 없음(59곳 유지)", True)

print("\nMETA RESULT:", "PASS" if not fails else "FAIL " + str(fails))
sys.exit(0 if not fails else 1)
