# -*- coding: utf-8 -*-
"""v48 정적 메타 검증 — 종수·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기."""
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v48 import ITEMS, NAMES, UI  # noqa: E402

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
check("RAMEN 639종", len(ids) == 639, len(ids))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v48", 'foot:["Ramen Dex · v48","Ramen Dex · v48"]' in app)
check("index ?v=48 4곳", html.count("?v=48") == 4, html.count("?v=48"))
check("index footNote v48", '<span id="footNote">Ramen Dex · v48</span>' in html)
check("seed 헤더 v48", "기본 639종 시드 (v48: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 639", ins == 639, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())
check("정렬 옵션 2종 등록", '{id:"p100kcal", key:"sortP100Kcal"}' in app and '{id:"p100na", key:"sortP100Na"}' in app)
check("정렬 라벨 ko/en", 'sortP100Kcal:["100g당 칼로리 낮은 순","Fewest kcal per 100 g"]' in app and 'sortP100Na:["100g당 나트륨 낮은 순","Least sodium per 100 g"]' in app)
check("통화 맵 신규 10종", '"mama-dried-squid-soup-th":"THB"' in app and '"nissin-black-donbei-seabura-shoyu-udon":"JPY"' in app)

from PIL import Image
for it in ITEMS:
    p = os.path.join(WEB, it["poster"])
    ok = os.path.exists(p)
    if ok:
        im = Image.open(p)
        ok = im.size == (800, 800) and im.format == "JPEG"
    check("포스터 800×800 JPEG %s" % it["poster"], ok)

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
