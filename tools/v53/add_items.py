# -*- coding: utf-8 -*-
"""v53: 신규 13종(국내 3 + 일본 5 + 해외 5) 추가,
상세 시트 100g당 비교에 ‘같은 국가 평균 대비’ 줄 추가(7개국어),
분포 배지 700종 돌파 갱신, 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v53/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v53 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "mama-spicy-chicken-korean-sauce-th":"THB", "unipresident-ramendo-tokunou-tonkotsu-tw":"TWD"
};'''
CUR_NEW = '''  "mama-spicy-chicken-korean-sauce-th":"THB", "unipresident-ramendo-tokunou-tonkotsu-tw":"TWD",
  /* v53 신규 13종 중 해외·일본 10종의 현지 통화 가격 */
  "maruchan-ganbare-jukensei-iriko-udon":"JPY", "maruchan-ganbare-jukensei-iriko-shoyu":"JPY",
  "acecook-tatelong-wakame-bancho-ninniku-shoyu":"JPY",
  "sanyo-hotate-biyori-hotate-chowder-noodle":"JPY", "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio":"JPY",
  "nissin-cup-noodles-texas-bbq-us":"USD", "nissin-cup-noodles-lemon-pepper-wings-us":"USD",
  "maruchan-gold-spicy-creamy-chicken-us":"USD",
  "unipresident-dabutie-bianjiang-mayouji-tw":"TWD",
  "indomie-hype-abis-nyemek-banglahdese-kari-id":"IDR"
};'''

# v53: 상세 시트 100g당 비교에 ‘같은 국가 평균 대비’ 줄 추가
P100_OLD = '''  if (!row) return "";
  return '<div class="d-p100" id="per100"><span class="d-p100-t">' + esc(t("p100Title")) + '</span>' +
    '<div class="d-p100-row">' + row + '</div>' +
    '<span class="d-p100-note">' + esc(t("p100Note").replace("{n}", avg.n)) + '</span></div>';
}
'''
P100_NEW = '''  if (!row) return "";
  return '<div class="d-p100" id="per100"><span class="d-p100-t">' + esc(t("p100Title")) + '</span>' +
    '<div class="d-p100-row">' + row + '</div>' +
    per100CountryRow(item) +
    '<span class="d-p100-note">' + esc(t("p100Note").replace("{n}", avg.n)) + '</span></div>';
}
/* ---------- v53: 같은 국가 평균 대비 100g당 비교 ----------
   v52의 distP100List() 국가별 집계를 그대로 재사용한다.
   해당 국가에 100g당 지표가 있는 라면이 2종 이상일 때만 보여 주고,
   나트륨은 제품에 값이 있을 때만 비교한다(없으면 칼로리만). */
function per100CountryRow(item) {
  const v = per100Of(item);
  if (!v) return "";
  const code = nationOf(item);
  const list = distP100List();
  let c = null;
  for (let i = 0; i < list.length; i++) if (list[i].code === code) { c = list[i]; break; }
  if (!c || c.n < 2) return "";
  let chips = "";
  if (c.kcal && v.kcal) {
    chips += '<span class="d-p100-ci" data-cp100="kcal"><span class="d-p100-ci-v"><b>' + num(c.kcal) + '</b> kcal</span>' + dp100Delta(v.kcal, c.kcal) + '</span>';
  }
  if (c.na && v.na !== null) {
    chips += '<span class="d-p100-ci" data-cp100="na"><span class="d-p100-ci-v"><b>' + num(c.na) + '</b> mg</span>' + dp100Delta(v.na, c.na) + '</span>';
  }
  if (!chips) return "";
  return '<div class="d-p100-ctry" id="p100Ctry" data-p100ctry="' + esc(code) + '">' +
    '<span class="d-p100-ctry-t">' + esc(t("p100CtryLabel").replace("{c}", nationFlag(code) + " " + nationName(code))) + '</span>' +
    '<div class="d-p100-ctry-row">' + chips + '</div></div>';
}
'''

S_OLD = '''  distP100NoNa:["나트륨 미확인","sodium n/a"],
'''
S_NEW = S_OLD + '''  /* v53: 같은 국가 평균 대비 100g당 비교 */
  p100CtryLabel:["{c} 평균 대비","vs {c} average"],
'''

BADGE_OLD = '''  distBadge:["650종 돌파","Past 650"],'''
BADGE_NEW = '''  distBadge:["700종 돌파","Past 700"],'''

CSS_ANCHOR = '''.dp100-d.same{color:#6B7280;background:#F1F2F4}
@media (max-width:400px){
  .dp100-row{grid-template-columns:minmax(0,1fr) auto;row-gap:1px}
  .dp100-row .dp100-na{grid-column:1 / -1}
  .dp100-head{display:none}
  .dp100-m{min-width:0}
}'''
CSS_NEW = CSS_ANCHOR + '''
/* v53: 상세 시트 같은 국가 평균 대비 100g당 비교 줄 */
.d-p100-ctry{margin-top:8px;padding:7px 9px;border-radius:9px;background:#F3F7FC;border:1px solid #D9E4F2}
.d-p100-ctry-t{display:block;font-size:10px;font-weight:900;color:#1D4E89;margin-bottom:4px;word-break:keep-all}
.d-p100-ctry-row{display:flex;flex-wrap:wrap;gap:5px}
.d-p100-ci{display:inline-flex;align-items:center;gap:3px;padding:2px 6px 2px 7px;border-radius:999px;background:#fff;border:1px solid #DCE6F2;font-size:10px;font-weight:800;color:var(--ink2);white-space:nowrap;font-variant-numeric:tabular-nums}
.d-p100-ci-v b{font-size:11px;font-weight:900;color:var(--ink,#1B1B1F)}
.d-p100-ctry .dp100-d{margin-left:1px}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v53: 같은 국가 평균 대비
    app = rep(app, P100_OLD, P100_NEW)
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, BADGE_OLD, BADGE_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v52","Ramen Dex · v52"],', '  foot:["Ramen Dex · v53","Ramen Dex · v53"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".d-p100-ctry{" not in css:
        css = rep(css, CSS_ANCHOR, CSS_NEW)
        io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 6) i18n.js — 이름·UI·distBadge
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

    i18n = rep(i18n,
               '    distBadge:  {zh:"突破650种", ja:"650種突破", th:"เกิน 650 ชนิด", vi:"Vượt 650 loại", es:"Más de 650"},',
               '    distBadge:  {zh:"突破700种", ja:"700種突破", th:"เกิน 700 ชนิด", vi:"Vượt 700 loại", es:"Más de 700"},')

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=52")
    if n_v < 4:
        raise SystemExit("index.html ?v=52 count %d" % n_v)
    html = html.replace("?v=52", "?v=53")
    html = rep(html, '<span id="footNote">Ramen Dex · v52</span>', '<span id="footNote">Ramen Dex · v53</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=53 count", html.count("?v=53"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 690 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 689종 시드 (v52: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 702종 시드 (v53: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
