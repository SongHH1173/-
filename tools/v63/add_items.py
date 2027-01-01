# -*- coding: utf-8 -*-
"""v63: 신규 14종(국내 4 + 일본 5 + 해외 5) 추가,
‘나만의 TOP 5’ 각 행 100g당 지표 칩(도감 평균 대비 ±%) · 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v63/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v63 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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
        raise SystemExit("REPLACE NOT FOUND:\n" + old[:400])
    return text.replace(old, new, count)


CUR_OLD = '''  "nissin-th-korean-hot-chili-carbonara-cup":"THB"
};'''
CUR_NEW = '''  "nissin-th-korean-hot-chili-carbonara-cup":"THB",
  /* v63 신규 14종 중 일본 5종·해외 5종의 현지 통화 가격 */
  "seven-premium-okura-mekabu-katsuokombu-udon":"JPY",
  "lawson-yoshimuraya-tonkotsu-shoyu":"JPY", "lawson-wakamusha-tokunou-umakara-tori-taiwan":"JPY",
  "lawson-sapporo-ebisoba-ichigen-ebimiso":"JPY", "famima-niboshimania-kake-niboshi-soba":"JPY",
  "tw-ttl-huadiao-chicken-noodle-bowl":"TWD", "tw-unipresident-shiaoguang-spicy-mushroom-bag":"TWD",
  "tw-unipresident-rouzao-flavor-bag":"TWD", "mama-thai-connext-pad-thai-90g":"HKD",
  "nissin-us-cup-noodles-stir-fry-sweet-chili":"USD"
};'''

T5FN_OLD = '''function renderTop5() {'''
T5FN_NEW = '''/* v63: ‘나만의 TOP 5’ 각 행 100g당 지표 칩 — per100Of·dp100Delta·PER100_AVG·pkP100Badge 재사용,
   PER100 없으면 생략, 나트륨 null이면 칼로리만(구분점 생략) */
function t5RowP100HTML(it) {
  const v = per100Of(it);
  if (!v || !v.kcal) return "";
  let inner = '<span class="t5-row-p100-t">' + esc(t("pkP100Badge")) + '</span>';
  inner += '<span class="t5-row-p100-i" data-t5rowp100="kcal"><b>' + num(v.kcal) + '</b>kcal' + dp100Delta(v.kcal, PER100_AVG.kcal) + '</span>';
  if (v.na !== null) {
    inner += '<span class="t5-row-p100-sep" aria-hidden="true">·</span>' +
      '<span class="t5-row-p100-i" data-t5rowp100="na"><b>' + num(v.na) + '</b>mg' + dp100Delta(v.na, PER100_AVG.na) + '</span>';
  }
  return '<span class="t5-row-p100" data-t5rowp100="1">' + inner + '</span>';
}

function renderTop5() {'''

T5ROW_OLD = """        '<span class="t5-main"><span class="t5-name">' + esc(nm(it.name)) + '</span>' +
          '<span class="t5-sub">' + esc(nm(it.brand)) + ' · ★' + fm(avgOf(it)) + '</span></span>' +"""
T5ROW_NEW = """        '<span class="t5-main"><span class="t5-name">' + esc(nm(it.name)) + '</span>' +
          '<span class="t5-sub">' + esc(nm(it.brand)) + ' · ★' + fm(avgOf(it)) + '</span>' +
          t5RowP100HTML(it) + '</span>' +"""

CSS_ADD = '''
/* v63: ‘나만의 TOP 5’ 각 행 100g당 지표 칩 (도감 평균 대비 ±%) */
.t5-row-p100{display:inline-flex;flex-wrap:wrap;align-items:center;gap:1px 4px;max-width:100%;min-width:0;margin-top:2px;padding:2px 5px;border-radius:7px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:9px;font-weight:800;color:var(--ink2);line-height:1.25;box-sizing:border-box;white-space:normal}
.t5-row-p100-t{font-size:7.5px;font-weight:900;color:#1D4E89;white-space:nowrap}
.t5-row-p100-i{display:inline-flex;align-items:center;gap:1px;white-space:nowrap;font-variant-numeric:tabular-nums}
.t5-row-p100-i b{font-size:10.5px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.t5-row-p100-i .dp100-d{margin-left:1px;font-size:7px}
.t5-row-p100-sep{color:#B7C6D9}
@media (max-width:360px){.t5-row-p100{gap:1px 3px;padding:2px 4px;font-size:8.5px}.t5-row-p100-t{font-size:7px}.t5-row-p100-i b{font-size:10px}.t5-row-p100-i .dp100-d{font-size:6.5px}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 14종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v63 기능 — 나만의 TOP 5 각 행 100g당 지표 칩
    app = rep(app, T5FN_OLD, T5FN_NEW)
    app = rep(app, T5ROW_OLD, T5ROW_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v62","Ramen Dex · v62"],', '  foot:["Ramen Dex · v63","Ramen Dex · v63"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·브랜드
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    if BRANDS:
        badd = []
        for k, v in BRANDS.items():
            badd.append('    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
        anchor2 = "\n  },\n  countries: {"
        at2 = i18n.index(anchor2)
        i18n = i18n[:at2] + "\n" + "\n".join(badd) + i18n[at2:]

    if UI:
        uadd = []
        for k, v in UI.items():
            uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
        anchor3 = "    // __MORE_UI__\n"
        at3 = i18n.index(anchor3)
        i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=62")
    if n_v < 4:
        raise SystemExit("index.html ?v=62 count %d" % n_v)
    html = html.replace("?v=62", "?v=63")
    html = rep(html, '<span id="footNote">Ramen Dex · v62</span>', '<span id="footNote">Ramen Dex · v63</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=63 count", html.count("?v=63"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".t5-row-p100{" not in css:
        css = css + CSS_ADD
    io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 821 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 820종 시드 (v62: 신규 14종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 834종 시드 (v63: 신규 14종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
