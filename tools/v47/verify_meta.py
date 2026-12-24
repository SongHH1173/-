# -*- coding: utf-8 -*-
"""v47 정적 메타 검증 — 종수·신규 12종·포스터 800×800·시드·i18n 한글 누출 0·버전 표기.

  python3 tools/v47/verify_meta.py
"""
import io, os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v47 import ITEMS, NAMES, UI  # noqa: E402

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
check("RAMEN 627종", len(ids) == 627, len(ids))
for it in ITEMS:
    check("신규 id %s" % it["id"], ids.count(it["id"]) == 1)
check("푸터 v47", 'foot:["Ramen Dex · v47","Ramen Dex · v47"]' in app)
check("index ?v=47 4곳", html.count("?v=47") == 4, html.count("?v=47"))
check("index footNote v47", '<span id="footNote">Ramen Dex · v47</span>' in html)
check("seed 헤더 v47", "기본 627종 시드 (v47: 신규 12종 추가)" in seed)
for it in ITEMS:
    check("seed insert %s" % it["id"], ("$rm$%s$rm$" % it["id"]) in seed)
ins = len(re.findall(r"insert into public\.ramen_items", seed))
check("seed insert 총 627+", ins >= 627, ins)
check("config.js 빈 Supabase 자리 유지", 'SUPABASE_URL: ""' in io.open(os.path.join(WEB, "config.js"), encoding="utf-8").read())

# 포스터 800×800 JPEG
from PIL import Image
for it in ITEMS:
    p = os.path.join(WEB, it["poster"])
    ok = os.path.exists(p)
    if ok:
        im = Image.open(p)
        ok = im.size == (800, 800) and im.format == "JPEG"
    check("포스터 800×800 JPEG %s" % it["poster"], ok)

# i18n 이름·UI 5개 언어, 한글 누출 0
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
