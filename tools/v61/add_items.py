# -*- coding: utf-8 -*-
"""v61: 신규 13종(국내 4 + 일본 4 + 해외 5) 추가,
'800종 돌파' 분포 배지 · 라면 올림픽 우승 결과 카드·최근 우승 기록 100g당 지표 칩
(v60 olyP100HTML·per100Of·dp100Delta·PER100_AVG 재사용) · 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v61/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v61 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "haohao-sa-te-hanh-tim-vn":"VND", "shuishui-zaoka-numbing-milky-beef-noodle-tw":"TWD"
};'''
CUR_NEW = '''  "haohao-sa-te-hanh-tim-vn":"VND", "shuishui-zaoka-numbing-milky-beef-noodle-tw":"TWD",
  /* v61 신규 13종 중 일본 4종·해외 5종의 현지 통화 가격 */
  "acecook-omotenashi-kuroshichimi-chukasoba":"JPY", "acecook-omotenashi-kuroshichimi-udon":"JPY",
  "sanyo-cupstar-karaguchi-onomichi-chukasoba":"JPY", "sanyo-newtantan-misotan-tatebig":"JPY",
  "waiwai-wow-moopad-cumin-th":"THB", "waiwai-wow-pork-ribs-black-pepper-th":"THB",
  "waiwai-wow-spicy-crispy-chicken-th":"THB",
  "haohao-mixao-tom-xao-chua-ngot-vn":"VND", "weilih-yiduzan-cilantro-beef-noodle-tw":"TWD"
};'''

WIN_OLD = '''  const runner = r.runner ? find(r.runner) : null;
  el.olyWin.innerHTML =
'''
WIN_NEW = '''  const runner = r.runner ? find(r.runner) : null;
  /* v61: 우승 라면의 100g당 지표 칩 (대결 상대가 없으니 rival=null → .win 없음) */
  const winP = olyP100HTML(it, null);
  el.olyWin.innerHTML =
'''

WINBRAND_OLD = '''    '<p class="oly-winbrand">' + esc(nm(it.brand)) + '</p>' +
    '<p class="oly-winmeta">' '''
WINBRAND_NEW = '''    '<p class="oly-winbrand">' + esc(nm(it.brand)) + '</p>' +
    (winP ? '<div class="oly-winp100">' + winP + '</div>' : '') +
    '<p class="oly-winmeta">' '''

HIST_OLD = '''  s += '<div class="oly-recent">' + list.slice(0, 6).map(r =>
    '<div class="oly-row"><span class="cat">' + esc(olyCatShort(r.c)) + ' · ' + esc(olySizeLabel(r.s)) + '</span>' +
    '<span class="nm">' + esc(olyName(r)) + '</span>' +
    '<span class="d">' + esc(olyDate(r.at)) + '</span></div>'
  ).join("") + '</div>';'''
HIST_NEW = '''  /* v61: 최근 우승 기록 각 줄에도 그 라면의 100g당 지표 칩 (도감에 있는 라면만, 없으면 생략) */
  s += '<div class="oly-recent">' + list.slice(0, 6).map(r => {
    const hit = r && r.w ? find(r.w) : null;
    return '<div class="oly-row"><span class="cat">' + esc(olyCatShort(r.c)) + ' · ' + esc(olySizeLabel(r.s)) + '</span>' +
    '<span class="nm">' + esc(olyName(r)) + '</span>' +
    '<span class="d">' + esc(olyDate(r.at)) + '</span>' +
    (hit ? olyP100HTML(hit, null) : '') + '</div>';
  }).join("") + '</div>';'''

CSS_ADD = '''
/* v61: 올림픽 우승 카드·최근 우승 기록 100g당 지표 칩 */
.oly-winp100{display:flex;justify-content:center;margin-top:8px;min-width:0;max-width:100%}
.oly-winp100 .oly-p100{display:inline-flex;justify-content:center;margin-top:0;max-width:100%}
.oly-row{flex-wrap:wrap;gap:4px 7px}
.oly-row .oly-p100{flex:0 0 100%;margin-top:0;max-width:100%}
@media (max-width:360px){.oly-row{gap:3px 6px}.oly-row .oly-p100{padding:2px 4px}}
'''

BADGE_JSON_OLD = '    distBadge:  {zh:"突破750种", ja:"750種突破", th:"เกิน 750 ชนิด", vi:"Vượt 750 loại", es:"Más de 750"},'
BADGE_JSON_NEW = '    distBadge:  {zh:"突破800种", ja:"800種突破", th:"เกิน 800 ชนิด", vi:"Vượt 800 loại", es:"Más de 800"},'


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v61 기능 — 올림픽 우승 카드·최근 우승 기록 100g당 칩
    app = rep(app, WIN_OLD, WIN_NEW)
    app = rep(app, WINBRAND_OLD, WINBRAND_NEW)
    app = rep(app, HIST_OLD, HIST_NEW)

    # 4) 버전 · 800종 돌파 배지
    app = rep(app, '  foot:["Ramen Dex · v60","Ramen Dex · v60"],', '  foot:["Ramen Dex · v61","Ramen Dex · v61"],')
    app = rep(app, '  distBadge:["750종 돌파","Past 750"],', '  distBadge:["800종 돌파","Past 800"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·브랜드·UI + distBadge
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

    i18n = rep(i18n, BADGE_JSON_OLD, BADGE_JSON_NEW)

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=60")
    if n_v < 4:
        raise SystemExit("index.html ?v=60 count %d" % n_v)
    html = html.replace("?v=60", "?v=61")
    html = rep(html, '<span id="footNote">Ramen Dex · v60</span>', '<span id="footNote">Ramen Dex · v61</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=61 count", html.count("?v=61"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".oly-winp100{" not in css:
        css = css + CSS_ADD
    io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 794 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 793종 시드 (v60: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 806종 시드 (v61: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
