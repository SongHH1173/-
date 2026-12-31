# -*- coding: utf-8 -*-
"""v60: 신규 12종(국내 4 + 일본 4 + 해외 4) 추가,
라면 올림픽 대결 카드(A vs B) 100g당 지표 비교 칩(기존 pkP100Badge·dp100Delta·PER100_AVG 재사용, 낮은 쪽 강조) · 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v60/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v60 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "popmie-pokemon-chicken-yuzu-id":"IDR", "popmie-pokemon-spicy-torimen-id":"IDR"
};'''
CUR_NEW = '''  "popmie-pokemon-chicken-yuzu-id":"IDR", "popmie-pokemon-spicy-torimen-id":"IDR",
  /* v60 신규 12종 중 일본 4종·해외 4종의 현지 통화 가격 */
  "seven-premium-edamame-salmon-cream-udon":"JPY", "seven-premium-ebi-bisque-noodle":"JPY",
  "maruchan-seimen-cup-korean-seafood-chanpon":"JPY", "seven-premium-tororo-konbu-ume-udon":"JPY",
  "nissin-cup-noodles-protein-rich-savory-beef-us":"USD", "nissin-cup-noodles-protein-rich-savory-chicken-us":"USD",
  "haohao-sa-te-hanh-tim-vn":"VND", "shuishui-zaoka-numbing-milky-beef-noodle-tw":"TWD"
};'''

CARD_OLD = '''function olyCardHTML(it) {
  return '<button class="oly-card" type="button" data-oly="' + esc(it.id) + '" aria-label="' +
    esc(t("olyPickAria").replace("{name}", nm(it.name))) + '">' +
    '<span class="oly-art">' + posterHTML(it, {cls:"oly-poster"}) + '</span>' +
    '<span class="oly-name">' + esc(nm(it.name)) + '</span>' +
    '<span class="oly-brand">' + esc(nm(it.brand)) + '</span>' +
    '<span class="oly-fmt">' + fmtPills(it, false) + '</span>' +
    '<span class="oly-desc">' + esc(nm(it.desc)) + '</span>' +
    '<span class="oly-pick">' + esc(t("olyPickHint")) + '</span></button>';
}'''
CARD_NEW = '''/* ---------- v60: 올림픽 대결 카드 100g당 지표 비교 칩 ----------
   v46 PER100·PER100_AVG·dp100Delta()와 v55 pkP100Badge 라벨을 그대로 재사용한다.
   두 후보(rival) 모두 같은 수치를 가지면 더 낮은 쪽에 .win 강조를 붙이고,
   나트륨이 null이면 칼로리만, PER100이 없으면 칩을 통째로 생략한다. */
function olyP100HTML(it, rival) {
  const v = per100Of(it);
  if (!v || !v.kcal) return "";
  const rv = per100Of(rival);
  let inner = '<span class="oly-p100-t">' + esc(t("pkP100Badge")) + '</span>';
  const kWin = (rv && rv.kcal && v.kcal < rv.kcal) ? " win" : "";
  inner += '<span class="oly-p100-i' + kWin + '" data-olyp100="kcal"><b>' + num(v.kcal) + '</b>kcal' + dp100Delta(v.kcal, PER100_AVG.kcal) + '</span>';
  if (v.na !== null) {
    const nWin = (rv && rv.na !== null && v.na < rv.na) ? " win" : "";
    inner += '<span class="oly-p100-sep" aria-hidden="true">·</span>' +
      '<span class="oly-p100-i' + nWin + '" data-olyp100="na"><b>' + num(v.na) + '</b>mg' + dp100Delta(v.na, PER100_AVG.na) + '</span>';
  }
  return '<span class="oly-p100" data-olyp100="1">' + inner + '</span>';
}
function olyCardHTML(it, rival) {
  return '<button class="oly-card" type="button" data-oly="' + esc(it.id) + '" aria-label="' +
    esc(t("olyPickAria").replace("{name}", nm(it.name))) + '">' +
    '<span class="oly-art">' + posterHTML(it, {cls:"oly-poster"}) + '</span>' +
    '<span class="oly-name">' + esc(nm(it.name)) + '</span>' +
    '<span class="oly-brand">' + esc(nm(it.brand)) + '</span>' +
    olyP100HTML(it, rival) +
    '<span class="oly-fmt">' + fmtPills(it, false) + '</span>' +
    '<span class="oly-desc">' + esc(nm(it.desc)) + '</span>' +
    '<span class="oly-pick">' + esc(t("olyPickHint")) + '</span></button>';
}'''

VS_OLD = '''    '<div class="oly-vs">' + olyCardHTML(a) +
      '<span class="oly-vsbadge" aria-hidden="true">VS</span>' + olyCardHTML(b) + '</div>' +'''
VS_NEW = '''    '<div class="oly-vs">' + olyCardHTML(a, b) +
      '<span class="oly-vsbadge" aria-hidden="true">VS</span>' + olyCardHTML(b, a) + '</div>' +'''

CSS_ADD = '''
/* v60: 올림픽 대결 카드 100g당 지표 비교 칩 */
.oly-p100{display:flex;flex-wrap:wrap;align-items:center;gap:2px 4px;margin-top:5px;padding:3px 5px;border-radius:8px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:9.5px;font-weight:800;color:var(--ink2);line-height:1.25;min-width:0;max-width:100%}
.oly-p100-t{font-size:8px;font-weight:900;color:#1D4E89;white-space:nowrap}
.oly-p100-i{display:inline-flex;align-items:center;gap:1px;white-space:nowrap;font-variant-numeric:tabular-nums;border-radius:6px;padding:1px 3px}
.oly-p100-i b{font-size:11px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.oly-p100-i .dp100-d{margin-left:2px;font-size:7.5px}
.oly-p100-i.win{background:#F2FBF4;color:#12724B;box-shadow:inset 0 0 0 1px #BFE5CC}
.oly-p100-i.win b{color:#12724B}
.oly-p100-sep{color:#B7C6D9}
@media (max-width:360px){.oly-p100{gap:1px 3px;padding:2px 4px;font-size:9px}.oly-p100-t{font-size:7.5px}.oly-p100-i b{font-size:10.5px}.oly-p100-i .dp100-d{font-size:7px}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v60 기능 — 올림픽 대결 카드 100g당 칩
    app = rep(app, CARD_OLD, CARD_NEW)
    app = rep(app, VS_OLD, VS_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v59","Ramen Dex · v59"],', '  foot:["Ramen Dex · v60","Ramen Dex · v60"],')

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
    n_v = html.count("?v=59")
    if n_v < 4:
        raise SystemExit("index.html ?v=59 count %d" % n_v)
    html = html.replace("?v=59", "?v=60")
    html = rep(html, '<span id="footNote">Ramen Dex · v59</span>', '<span id="footNote">Ramen Dex · v60</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=60 count", html.count("?v=60"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".oly-p100{" not in css:
        css = css + CSS_ADD
    io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 782 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 781종 시드 (v59: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 793종 시드 (v60: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
