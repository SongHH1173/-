# -*- coding: utf-8 -*-
"""v50: 신규 12종(국내 2 + 일본 5 + 해외 5) 추가,
‘오늘 뭐 먹지?’ 조건 뽑기에 100g당 저칼로리·저나트륨 토글(7개국어), 분포 배지 650종 돌파,
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v50/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v50 import ITEMS, NAMES, BRANDS, UI, DIST_BADGE  # noqa: E402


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


CUR_OLD = '''  "nissin-sg-yokohama-tonkotsu":"SGD", "nissin-th-hot-chili-carbonara":"THB"
};'''
CUR_NEW = '''  "nissin-sg-yokohama-tonkotsu":"SGD", "nissin-th-hot-chili-carbonara":"THB",
  /* v50 신규 12종 중 해외·일본 10종의 현지 통화 가격 */
  "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu":"JPY", "myojo-wakashachiya-koku-uma-curry-udon":"JPY",
  "acecook-konshin-ippin-tokusei-wantan-miso-oomori":"JPY", "maruchan-qtta-kankoku-rose-cream":"JPY",
  "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka":"JPY",
  "nongshim-kpdh-shin-ramyun-zoey-us":"USD", "nongshim-kpdh-zoey-burger-hero-us":"USD",
  "cj-ohya-mi-goreng-creamy-pedas-id":"IDR", "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id":"IDR",
  "taiwan-ttl-guai-five-spice-teppan-dry-noodle":"TWD"
};'''

# 100g당 기준 상수 (PER100_AVG 뒤에 추가)
AVG_OLD = '''  return {kcal: avg(kc), na: avg(na), n: vals.length};
})();
'''
AVG_NEW = '''  return {kcal: avg(kc), na: avg(na), n: vals.length};
})();
/* v50: ‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글 기준 (중량을 맞춘 100g당 값) */
const P100_LOW_KCAL_MAX = 350;
const P100_LOW_NA_MAX = 1200;
function isP100LowKcal(item) { const v = per100Of(item); return !!(v && v.kcal <= P100_LOW_KCAL_MAX); }
function isP100LowNa(item) { const v = per100Of(item); return !!(v && v.na !== null && v.na <= P100_LOW_NA_MAX); }
'''

S_OLD = '''  pkLight:["저칼로리 (400kcal 이하)","Low-calorie (≤ 400 kcal)"],
'''
S_NEW = '''  pkLight:["저칼로리 (400kcal 이하)","Low-calorie (≤ 400 kcal)"],
  /* v50: 100g당 저칼로리·저나트륨 토글 */
  pkP100KcalLow:["100g당 저칼로리 (350kcal 이하)","Low kcal per 100 g (≤ 350 kcal)"],
  pkP100NaLow:["100g당 저나트륨 (1,200mg 이하)","Low sodium per 100 g (≤ 1,200 mg)"],
  pkP100Tip:["100g당 350kcal 이하","350 kcal or less per 100 g"],
  pkP100NaTip:["100g당 1,200mg 이하","1,200 mg or less per 100 g"],
'''

PK_INIT_OLD = '''  pk:{fmt:"any", cat:"any", heat:"any", unseen:false, recent:false, micro:false, lowNa:false, value:false, light:false, id:null}'''
PK_INIT_NEW = '''  pk:{fmt:"any", cat:"any", heat:"any", unseen:false, recent:false, micro:false, lowNa:false, value:false, light:false, p100kcal:false, p100na:false, id:null}'''

POOL_OLD = '''    if (p.light && !isLightPick(r)) return false;
    return true;'''
POOL_NEW = '''    if (p.light && !isLightPick(r)) return false;
    /* v50: 100g당 저칼로리·저나트륨 토글 */
    if (p.p100kcal && !isP100LowKcal(r)) return false;
    if (p.p100na && !isP100LowNa(r)) return false;
    return true;'''

BRAND_OLD = '''        '<span class="pk-brand">' + esc(nm(picked.brand)) + ' · ' + esc(t(CAT[picked.cat])) +
          ' · ' + esc(t("spice")) + ' ' + picked.taste.heat + '/5' +
          (best ? ' · ' + esc(priceText(picked, best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + '</span>' +'''
BRAND_NEW = '''        '<span class="pk-brand">' + esc(nm(picked.brand)) + ' · ' + esc(t(CAT[picked.cat])) +
          ' · ' + esc(t("spice")) + ' ' + picked.taste.heat + '/5' +
          (best ? ' · ' + esc(priceText(picked, best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + p100PickTag(picked) + '</span>' +'''

TOGGLE_OLD = '''      '<button class="pk-toggle' + (ui.pk.light ? " on" : "") + '" type="button" data-pktoggle="light" aria-pressed="' + (!!ui.pk.light) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.light ? "✓" : "") + '</span>' + esc(t("pkLight")) + '</button>' +
'''
TOGGLE_NEW = '''      '<button class="pk-toggle' + (ui.pk.light ? " on" : "") + '" type="button" data-pktoggle="light" aria-pressed="' + (!!ui.pk.light) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.light ? "✓" : "") + '</span>' + esc(t("pkLight")) + '</button>' +
      /* v50: 100g당 저칼로리·저나트륨 토글 */
      '<button class="pk-toggle' + (ui.pk.p100kcal ? " on" : "") + '" type="button" data-pktoggle="p100kcal" aria-pressed="' + (!!ui.pk.p100kcal) + '" title="' + esc(t("pkP100Tip")) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.p100kcal ? "✓" : "") + '</span>' + esc(t("pkP100KcalLow")) + '</button>' +
      '<button class="pk-toggle' + (ui.pk.p100na ? " on" : "") + '" type="button" data-pktoggle="p100na" aria-pressed="' + (!!ui.pk.p100na) + '" title="' + esc(t("pkP100NaTip")) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.p100na ? "✓" : "") + '</span>' + esc(t("pkP100NaLow")) + '</button>' +
'''

TAG_FN_OLD = '''function rollPicker() {'''
TAG_FN_NEW = '''/* v50: 100g당 토글이 켜져 있을 때 뽑힌 카드에 100g당 수치를 함께 보여 준다. */
function p100PickTag(item) {
  if (!ui.pk.p100kcal && !ui.pk.p100na) return "";
  const v = per100Of(item);
  if (!v) return "";
  let s = "";
  if (ui.pk.p100kcal) s += ' · ' + num(v.kcal) + ' kcal / 100 g';
  if (ui.pk.p100na && v.na !== null) s += ' · ' + num(v.na) + ' mg / 100 g';
  return s;
}
function rollPicker() {'''

SETPK_OLD = '''  if (key === "unseen" || key === "recent" || key === "micro" || key === "lowNa" || key === "value" || key === "light") {'''
SETPK_NEW = '''  if (key === "unseen" || key === "recent" || key === "micro" || key === "lowNa" || key === "value" || key === "light" || key === "p100kcal" || key === "p100na") {'''

BADGE_OLD = '''  distBadge:["600종 돌파","Past 600"],'''
BADGE_NEW = '''  distBadge:[%s,%s],''' % (json.dumps(DIST_BADGE["ko"], ensure_ascii=False), json.dumps(DIST_BADGE["en"], ensure_ascii=False))

I18N_BADGE_OLD = '''    distBadge:  {zh:"突破600种", ja:"600種突破", th:"เกิน 600 ชนิด", vi:"Vượt 600 loại", es:"Más de 600"},'''
I18N_BADGE_NEW = '''    distBadge:  {zh:%s, ja:%s, th:%s, vi:%s, es:%s},''' % tuple(json.dumps(DIST_BADGE[k], ensure_ascii=False) for k in ["zh", "ja", "th", "vi", "es"])


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵에 신규 해외·일본 항목 추가
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v50: ‘오늘 뭐 먹지?’ 100g당 저칼로리·저나트륨 토글
    app = rep(app, AVG_OLD, AVG_NEW)
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, PK_INIT_OLD, PK_INIT_NEW)
    app = rep(app, POOL_OLD, POOL_NEW)
    app = rep(app, BRAND_OLD, BRAND_NEW)
    app = rep(app, TOGGLE_OLD, TOGGLE_NEW)
    app = rep(app, TAG_FN_OLD, TAG_FN_NEW)
    app = rep(app, SETPK_OLD, SETPK_NEW)
    app = rep(app, BADGE_OLD, BADGE_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v49","Ramen Dex · v49"],', '  foot:["Ramen Dex · v50","Ramen Dex · v50"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·브랜드·UI·distBadge
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    badd = []
    for k, v in BRANDS.items():
        badd.append('    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    banchor = "\n  },\n  countries: {"
    bat = i18n.index(banchor)
    i18n = i18n[:bat] + ",\n" + "\n".join(badd) + i18n[bat:]
    i18n = i18n.replace("\n  },\n  countries: {\n    KR:", "\n  },\n  countries: {\n    KR:", 1)

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    i18n = rep(i18n, I18N_BADGE_OLD, I18N_BADGE_NEW)
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=49")
    if n_v < 4:
        raise SystemExit("index.html ?v=49 count %d" % n_v)
    html = html.replace("?v=49", "?v=50")
    html = rep(html, '<span id="footNote">Ramen Dex · v49</span>', '<span id="footNote">Ramen Dex · v50</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=50 count", html.count("?v=50"))

    # 7) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 652 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 651종 시드 (v49: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 663종 시드 (v50: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
