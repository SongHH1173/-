# -*- coding: utf-8 -*-
"""v49: 신규 12종(국내 2 + 일본 5 + 해외 5) 추가, 2종 비교 모달에 100g당 지표 행(7개국어),
삼양라면 소컵 단품 컷 교체, 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v49/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v49 import ITEMS, NAMES, BRANDS, UI, CMP_WIN_HINT  # noqa: E402


def js_item(it):
    poster = ('    posterUrl:%s,\n    posterFrom:%s,\n' % (json.dumps(it["poster"], ensure_ascii=False), json.dumps(it["posterFrom"], ensure_ascii=False))) if it["poster"] else ""
    taste = "{" + ", ".join("%s:%d" % (k, it["taste"][k]) for k in ["heat", "salt", "savor", "nutty", "sweet", "body", "noodle", "arom"]) + "}"
    price = '{"bag":%s, "cup":%s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    d = it["desc"]
    desc = "    desc:{ko:%s,\n          en:%s,\n          zh:%s,\n          ja:%s,\n          th:%s,\n          vi:%s,\n          es:%s},\n" % tuple(json.dumps(d[k], ensure_ascii=False) for k in ["ko", "en", "zh", "ja", "th", "vi", "es"])
    pts = "    points:{\n      ko:[%s],\n      en:[%s]},\n" % (", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["ko"]),
                                                        ", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["en"]))
    revs = []
    for u, s, sp, ko, en in it["reviews"]:
        revs.append('      {u:%s, s:%d, sp:%d, t:{ko:%s,en:%s}}' % (json.dumps(u, ensure_ascii=False), s, sp, json.dumps(ko, ensure_ascii=False), json.dumps(en, ensure_ascii=False)))
    rev = "    reviews:[\n" + ",\n".join(revs) + "]\n"
    rel = "    releasedAt:%s,\n" % json.dumps(it["released"]) if it["released"] else ""
    return ('  {\n    id:%s, name:{ko:%s,en:%s}, brand:{ko:%s,en:%s},\n'
            '    cat:%s, formats:[%s], country:%s,\n%s%s'
            '    tone:%s,\n    taste:%s,\n    price:%s,\n%s%s%s  },\n') % (
        json.dumps(it["id"]), json.dumps(it["ko"], ensure_ascii=False), json.dumps(it["en"], ensure_ascii=False),
        json.dumps(it["brand_ko"], ensure_ascii=False), json.dumps(it["brand_en"], ensure_ascii=False),
        json.dumps(it["cat"]), ", ".join(json.dumps(f) for f in it["formats"]), json.dumps(it["country"]), poster, rel,
        json.dumps(it["tone"]), taste, price, desc, pts, rev)


def q(s):
    return "$rm$%s$rm$" % s


def seed_item(it, sort_no):
    taste = "{" + ", ".join('"%s": %d' % (k, it["taste"][k]) for k in ["heat", "salt", "savor", "nutty", "sweet", "body", "noodle", "arom"]) + "}"
    price = '{"bag": %s, "cup": %s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    pts = json.dumps({"ko": it["points"]["ko"], "en": it["points"]["en"]}, ensure_ascii=False)
    revs = [{"u": u, "s": s, "sp": sp, "t": {"ko": ko, "en": en}} for u, s, sp, ko, en in it["reviews"]]
    rel = q(it["released"]) if it["released"] else "null"
    poster = q(it["poster"]) if it["poster"] else q("")
    pfrom = q(it["posterFrom"] or "")
    return ("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values ("
            "%s, %s, %s, %s, %s, %s, '{%s}', %s, %s, null, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb, %s, 'seed', %d)\n  on conflict (id) do nothing;") % (
        q(it["id"]), q(it["ko"]), q(it["en"]), q(it["brand_ko"]), q(it["brand_en"]), q(it["cat"]),
        ",".join(it["formats"]), poster, pfrom,
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)


def rep(text, old, new, count=1):
    if old not in text:
        raise SystemExit("REPLACE NOT FOUND:\n" + old[:300])
    return text.replace(old, new, count)


P100_CMP_VARS_OLD = '''  const naA = nutA.na === undefined ? null : nutA.na;
  const naB = nutB.na === undefined ? null : nutB.na;
'''
P100_CMP_VARS_NEW = '''  const naA = nutA.na === undefined ? null : nutA.na;
  const naB = nutB.na === undefined ? null : nutB.na;
  /* v49: 100g당 지표 — 중량이 다른 두 제품을 같은 기준으로 견준다. */
  const p100A = per100Of(a), p100B = per100Of(b);
  const k100A = p100A ? p100A.kcal : null;
  const k100B = p100B ? p100B.kcal : null;
  const na100A = p100A ? p100A.na : null;
  const na100B = p100B ? p100B.na : null;
'''

P100_CMP_ROWS_OLD = '''    {key:"cmpRowNa", txt:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : na; },
     html:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : naHTML; }, side: cmpPairWin(naA, naB, true)},
'''
P100_CMP_ROWS_NEW = '''    {key:"cmpRowNa", txt:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : na; },
     html:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : naHTML; }, side: cmpPairWin(naA, naB, true)},
    /* v49: 100g당 지표 행 — 더 낮은 쪽을 우세로 표시하고 합계에도 반영한다. */
    {key:"cmpRowP100Kcal", cls:"cmp-p100-row", txt:it => { const v = per100Of(it); return v ? num(v.kcal) + " kcal / 100 g" : na; },
     html:it => { const v = per100Of(it); return v ? esc(num(v.kcal) + " kcal / 100 g") : naHTML; }, side: cmpPairWin(k100A, k100B, true)},
    {key:"cmpRowP100Na", cls:"cmp-p100-row", txt:it => { const v = per100Of(it); return v && v.na !== null ? num(v.na) + " mg / 100 g" : na; },
     html:it => { const v = per100Of(it); return v && v.na !== null ? esc(num(v.na) + " mg / 100 g") : naHTML; }, side: cmpPairWin(na100A, na100B, true)},
'''

P100_CMP_RET_OLD = '''    return {key:d.key, side:d.side || null, txt:[d.txt(a), d.txt(b)], html:[d.html(a), d.html(b)]};
'''
P100_CMP_RET_NEW = '''    return {key:d.key, cls:d.cls || null, side:d.side || null, txt:[d.txt(a), d.txt(b)], html:[d.html(a), d.html(b)]};
'''

P100_CMP_TR_OLD = '''  const rows = data.rows.map(r =>
    '<tr><th scope="row">' + esc(t(r.key)) + '</th>' +
'''
P100_CMP_TR_NEW = '''  const rows = data.rows.map(r =>
    '<tr' + (r.cls ? ' class="' + r.cls + '"' : '') + '><th scope="row">' + esc(t(r.key)) + '</th>' +
'''

S_OLD = '''  cmpRowNa:["나트륨","Sodium"],
  cmpRowHeat:["맵기","Heat"],'''
S_NEW = '''  cmpRowNa:["나트륨","Sodium"],
  /* v49: 100g당 지표 비교 행 */
  cmpRowP100Kcal:["100g당 칼로리","Calories per 100 g"],
  cmpRowP100Na:["100g당 나트륨","Sodium per 100 g"],
  cmpRowHeat:["맵기","Heat"],'''

HINT_OLD = '''  cmpWinHint:["표시한 쪽이 그 항목에서 우세해요. 칼로리·나트륨은 제품 1개 기준이에요.","The marked side wins that row. Calories and sodium are per pack."],'''
HINT_NEW = '''  cmpWinHint:[%s,%s],''' % (json.dumps(CMP_WIN_HINT["ko"], ensure_ascii=False), json.dumps(CMP_WIN_HINT["en"], ensure_ascii=False))

CUR_OLD = '''  "mama-ok-rose-high-protein-th":"THB", "mama-dried-squid-soup-th":"THB"
};'''
CUR_NEW = '''  "mama-ok-rose-high-protein-th":"THB", "mama-dried-squid-soup-th":"THB",
  /* v49 신규 12종 중 해외·일본 항목의 현지 통화 가격 */
  "nissin-isekai-seafood-gohandesuyo":"JPY", "nissin-isekai-curry-karamucho":"JPY",
  "acecook-jut-wonton-malatang":"JPY", "myojo-ippei-stamina-kimchi":"JPY",
  "acecook-mengaumai-miso-oomori":"JPY",
  "nissin-bold-tokyo-dan-dan-us":"USD", "nissin-bold-tokyo-tonkotsu-us":"USD",
  "nissin-bold-tokyo-spicy-miso-us":"USD",
  "nissin-sg-yokohama-tonkotsu":"SGD", "nissin-th-hot-chili-carbonara":"THB"
};'''

I18N_HINT_OLD = '''    cmpWinHint: {"zh": "标色的一侧在该项占优。热量、钠为每份包装基准。", "ja": "色付きの側がその項目で優勢。カロリー・ナトリウムは1個あたりの表示値。", "th": "ด้านที่มีสีคือฝ่ายที่เหนือกว่าในรายการนั้น แคลอรีและโซเดียมเป็นค่าต่อหนึ่งซอง", "vi": "Bên được tô màu là bên nhỉnh hơn ở mục đó. Calo và natri tính theo một gói.", "es": "El lado resaltado gana esa fila. Calorías y sodio son por envase."},'''
I18N_HINT_NEW = '''    cmpWinHint: {"zh": %s, "ja": %s, "th": %s, "vi": %s, "es": %s},''' % tuple(json.dumps(CMP_WIN_HINT[k], ensure_ascii=False) for k in ["zh", "ja", "th", "vi", "es"])


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵에 신규 해외·일본 항목 추가
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v49: 2종 비교 모달 100g당 지표 행
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, HINT_OLD, HINT_NEW)
    app = rep(app, P100_CMP_VARS_OLD, P100_CMP_VARS_NEW)
    app = rep(app, P100_CMP_ROWS_OLD, P100_CMP_ROWS_NEW)
    app = rep(app, P100_CMP_RET_OLD, P100_CMP_RET_NEW)
    app = rep(app, P100_CMP_TR_OLD, P100_CMP_TR_NEW)

    # 4) 삼양라면 소컵 포스터 출처 교체(단품 컵 컷)
    app = rep(app, 'posterFrom:"G마켓 제품컷(6입 박스)"', 'posterFrom:"Ktown4u 제품컷(단품 컵)"')

    # 5) 버전
    app = rep(app, '  foot:["Ramen Dex · v48","Ramen Dex · v48"],', '  foot:["Ramen Dex · v49","Ramen Dex · v49"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 6) i18n.js — 이름·UI·cmpWinHint
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    i18n = rep(i18n, I18N_HINT_OLD, I18N_HINT_NEW)
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) styles.css — 100g당 지표 행 스타일
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    css += ("\n/* v49: 2종 비교 · 100g당 지표 행 */\n"
            ".cmp-table tr.cmp-p100-row th{color:#1D4E89}\n"
            ".cmp-table tr.cmp-p100-row td{border-bottom:1px dashed #DCE6F2}\n")
    io.open(css_path, "w", encoding="utf-8").write(css)

    # 8) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=48")
    if n_v < 4:
        raise SystemExit("index.html ?v=48 count %d" % n_v)
    html = html.replace("?v=48", "?v=49")
    html = rep(html, '<span id="footNote">Ramen Dex · v48</span>', '<span id="footNote">Ramen Dex · v49</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=49 count", html.count("?v=49"))

    # 9) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 640 + i) for i, it in enumerate(ITEMS))
    upd = "update public.ramen_items set poster_from = $rm$Ktown4u 제품컷(단품 컵)$rm$ where id = $rm$samyang-ramyun-small-cup$rm$;\n"
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + "\n" + upd + seed[at:]
    old_h = "기본 639종 시드 (v48: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 651종 시드 (v49: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
