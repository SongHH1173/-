# -*- coding: utf-8 -*-
"""v59: 신규 12종(국내 4 + 일본 4 + 해외 4) 추가,
100g당 정렬(p100kcal·p100na) 카드 칩에 pkP100Badge 라벨·PER100_AVG 대비 편차 표시(7개국어) · 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v59/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v59 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "mama-cup-tom-saep-th":"THB"
};'''
CUR_NEW = '''  "mama-cup-tom-saep-th":"THB",
  /* v59 신규 12종 중 일본 4종·해외 4종의 현지 통화 가격 */
  "yamadai-sugomen-negimiso-udon-hen":"JPY", "sanyo-tenkaippin-kyoto-toripaitan-tatebig":"JPY",
  "acecook-jut-wonton-wasabi-shio":"JPY", "maruchan-aka-tanuki-ten-udon":"JPY",
  "yumyum-jumbo-pork-nam-tok-dry-th":"THB", "yumyum-cup-tom-saep-isan-th":"THB",
  "popmie-pokemon-chicken-yuzu-id":"IDR", "popmie-pokemon-spicy-torimen-id":"IDR"
};'''

# v59 기능 — 100g당 정렬 카드 칩: pkP100Badge 라벨 + 수치 + 평균 대비 편차
FLAG_OLD = '''function p100SortFlag(item) {
  if (ui.sort !== "p100kcal" && ui.sort !== "p100na") return "";
  const v = per100Of(item);
  if (!v) return "";
  if (ui.sort === "p100kcal") return '<span class="p100-flag">' + num(v.kcal) + ' kcal / 100 g</span>';
  if (v.na === null) return "";
  return '<span class="p100-flag">' + num(v.na) + ' mg / 100 g</span>';
}'''
FLAG_NEW = '''function p100SortFlag(item) {
  if (ui.sort !== "p100kcal" && ui.sort !== "p100na") return "";
  const v = per100Of(item);
  if (!v) return "";
  const lbl = '<span class="p100-chip-t">' + esc(t("pkP100Badge")) + '</span> ';
  if (ui.sort === "p100kcal") {
    return '<span class="p100-flag p100-chip" data-p100sort="kcal">' + lbl + '<b>' + num(v.kcal) + '</b>kcal' + dp100Delta(v.kcal, PER100_AVG.kcal) + '</span>';
  }
  if (v.na === null) return "";
  return '<span class="p100-flag p100-chip" data-p100sort="na">' + lbl + '<b>' + num(v.na) + '</b>mg' + dp100Delta(v.na, PER100_AVG.na) + '</span>';
}'''

CSS_OLD = '''/* v48: 100g당 지표 정렬 시 카드 수치 칩 */
.p100-flag{display:inline-flex;align-items:center;font-size:9.5px;font-weight:800;color:#1D4E89;background:#E8F0FA;border-radius:5px;padding:1.5px 5px;letter-spacing:.1px;white-space:nowrap}'''
CSS_NEW = '''/* v48: 100g당 지표 정렬 시 카드 수치 칩 */
.p100-flag{display:inline-flex;align-items:center;font-size:9.5px;font-weight:800;color:#1D4E89;background:#E8F0FA;border-radius:5px;padding:1.5px 5px;letter-spacing:.1px;white-space:nowrap}
/* v59: 100g당 정렬 카드 칩 — 100g당 라벨 + 수치 + 평균 대비 편차 */
.p100-chip{display:inline-flex;align-items:center;gap:2px;padding:1.5px 5px;max-width:100%;font-variant-numeric:tabular-nums}
.p100-chip-t{font-size:8px;font-weight:900;color:#1D4E89;white-space:nowrap}
.p100-chip b{font-size:11px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.p100-chip .dp100-d{margin-left:1px;font-size:7.5px}
@media (max-width:360px){.p100-chip{gap:1px;padding:1.5px 4px;font-size:9px}.p100-chip-t{font-size:7.5px}.p100-chip b{font-size:10.5px}}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v59 기능 — 100g당 정렬 카드 칩
    app = rep(app, FLAG_OLD, FLAG_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v58","Ramen Dex · v58"],', '  foot:["Ramen Dex · v59","Ramen Dex · v59"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·브랜드·UI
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

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    if uadd:
        anchor3 = "    // __MORE_UI__\n"
        at3 = i18n.index(anchor3)
        i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=58")
    if n_v < 4:
        raise SystemExit("index.html ?v=58 count %d" % n_v)
    html = html.replace("?v=58", "?v=59")
    html = rep(html, '<span id="footNote">Ramen Dex · v58</span>', '<span id="footNote">Ramen Dex · v59</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=59 count", html.count("?v=59"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    css = rep(css, CSS_OLD, CSS_NEW)
    io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 770 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 769종 시드 (v58: 신규 14종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 781종 시드 (v59: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
