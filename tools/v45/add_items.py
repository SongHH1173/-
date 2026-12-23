# -*- coding: utf-8 -*-
"""v45: 신규 12종(국내 2 + 일본 6 + 해외 4) 추가, 도감 분포 확장(맵기·국가별 막대),
미국(US) 국가 추가, 600종 돌파 배지, 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v45/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v45 import ITEMS, NAMES, BRANDS, UI, COUNTRIES  # noqa: E402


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


DIST_OLD = """      esc(t("distLowNa").replace("{n}", lowNaCount())) + '<span class="chip-n">' + lowNaCount() + '</span></button>' +
    '</span>';
}"""

DIST_NEW = """      esc(t("distLowNa").replace("{n}", lowNaCount())) + '<span class="chip-n">' + lowNaCount() + '</span></button>' +
    '</span>' +
    /* v45: 맵기 5단계 · 국가별 분포 막대. 막대를 누르면 해당 필터 칩과 같은 동작을 한다. */
    (() => {
      const counts = nationCounts();
      const heatBars = [1, 2, 3, 4, 5].map(lv => {
        const c = heatLevelCount(lv);
        const w = n ? Math.max(2, Math.round(c / n * 100)) : 0;
        const on = ui.heat === String(lv);
        return '<button class="dist-bar-row' + (on ? " on" : "") + '" type="button" data-heat="' + lv +
          '" aria-pressed="' + on + '"><span class="dist-bar-lbl">' + esc(t("heat" + lv)) + '</span>' +
          '<span class="dist-bar-track" aria-hidden="true"><i style="width:' + w + '%"></i></span>' +
          '<span class="dist-bar-n">' + c + '</span></button>';
      }).join("");
      const countryBars = NATIONS.filter(c => counts[c.code])
        .sort((a, b) => (counts[b.code] - counts[a.code]) || (a.code === "KR" ? -1 : (b.code === "KR" ? 1 : 0)))
        .map(c => {
          const cN = counts[c.code];
          const w = n ? Math.max(2, Math.round(cN / n * 100)) : 0;
          const on = ui.country === c.code;
          return '<button class="dist-bar-row' + (on ? " on" : "") + '" type="button" data-country="' + c.code +
            '" aria-pressed="' + on + '"><span class="dist-bar-lbl">' + esc(nationFlag(c.code) + " " + nationName(c.code)) + '</span>' +
            '<span class="dist-bar-track" aria-hidden="true"><i style="width:' + w + '%"></i></span>' +
            '<span class="dist-bar-n">' + cN + '</span></button>';
        }).join("");
      return '<div class="dist-sub"><span class="dist-sub-t">' + esc(t("distHeat")) + '</span>' +
        '<div class="dist-bars dist-heat">' + heatBars + '</div></div>' +
        '<div class="dist-sub"><span class="dist-sub-t">' + esc(t("distCountry")) + '</span>' +
        '<div class="dist-bars dist-ctry">' + countryBars + '</div></div>';
    })();
}"""

CSS_V45 = r'''
/* v45: 도감 분포 막대 (맵기 5단계 · 국가별) */
.dist-sub{margin-top:6px;border-top:1px dashed var(--line2);padding-top:6px}
.dist-sub-t{display:block;font-size:10.5px;font-weight:900;color:var(--ink2);letter-spacing:-.2px;margin-bottom:4px}
.dist-bars{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 8px}
.dist-bar-row{display:flex;align-items:center;gap:6px;border:0;background:transparent;padding:2px 3px;border-radius:7px;cursor:pointer;font:inherit;text-align:left;width:100%}
.dist-bar-row:hover{background:#FAF8F3}
.dist-bar-row.on{background:var(--ink,#1B1B1F);color:#fff}
.dist-bar-row.on .dist-bar-lbl,.dist-bar-row.on .dist-bar-n{color:#fff}
.dist-bar-row.on .dist-bar-track{background:rgba(255,255,255,.22)}
.dist-bar-row.on .dist-bar-track i{background:#fff}
.dist-bar-lbl{flex:0 0 64px;font-size:10px;font-weight:800;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dist-bar-track{flex:1 1 auto;height:5px;border-radius:999px;background:#EDEAE3;overflow:hidden;min-width:24px}
.dist-bar-track i{display:block;height:100%;border-radius:999px;background:#E4572E}
.dist-ctry .dist-bar-track i{background:#3B6FD4}
.dist-bar-n{flex:0 0 auto;font-size:10px;font-weight:900;color:var(--ink2);font-variant-numeric:tabular-nums}
@media (min-width:700px){.dist-bars{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:400px){.dist-bar-lbl{flex-basis:56px}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v45 도감 분포 문구 + 600종 배지 + 버전
    app = rep(app,
              '  qcHint:["한 번 눌러 이 테마의 라면만 보기","One tap to see only this theme"],\n',
              '  qcHint:["한 번 눌러 이 테마의 라면만 보기","One tap to see only this theme"],\n'
              '  /* v45: 도감 분포 확장 */\n'
              '  distHeat:["맵기 분포","Heat spread"],\n'
              '  distCountry:["국가별 분포","By country"],\n')
    app = rep(app, '  distBadge:["500종 돌파","Past 500"],', '  distBadge:["600종 돌파","Past 600"],')
    app = rep(app, '  foot:["Ramen Dex · v44","Ramen Dex · v44"],', '  foot:["Ramen Dex · v45","Ramen Dex · v45"],')

    # 3) NATIONS / NATION_NAMES: 미국(US) 추가
    app = rep(app,
              '{code:"PH", flag:"\\ud83c\\uddf5\\ud83c\\udded"}\n];',
              '{code:"PH", flag:"\\ud83c\\uddf5\\ud83c\\udded"}, {code:"US", flag:"\\ud83c\\uddfa\\ud83c\\uddf8"}\n];')
    app = rep(app,
              'MY:{ko:"말레이시아",en:"Malaysia"}, SG:{ko:"싱가포르",en:"Singapore"}, IN:{ko:"인도",en:"India"}, PH:{ko:"필리핀",en:"Philippines"}\n};',
              'MY:{ko:"말레이시아",en:"Malaysia"}, SG:{ko:"싱가포르",en:"Singapore"}, IN:{ko:"인도",en:"India"}, PH:{ko:"필리핀",en:"Philippines"},\n'
              '  US:{ko:"미국",en:"United States"}\n};')

    # 4) renderDist 확장
    app = rep(app, DIST_OLD, DIST_NEW)

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·브랜드·UI·국가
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
    kanchor = "\n  ,countries: {"
    kb = i18n.index(kanchor)
    i18n = i18n[:kb] + "\n" + "\n".join(badd) + i18n[kb:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    # countries US
    ph_line = '    PH: {ko:"필리핀", en:"Philippines", zh:"菲律宾", ja:"フィリピン", th:"ฟิลิปปินส์", vi:"Philippines", es:"Filipinas"}\n  }'
    us_line = '    PH: {ko:"필리핀", en:"Philippines", zh:"菲律宾", ja:"フィリピン", th:"ฟิลิปปินส์", vi:"Philippines", es:"Filipinas"},\n    US: ' + \
        '{ko:"미국", en:"United States", zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}\n  }' % (
            COUNTRIES["US"]["zh"], COUNTRIES["US"]["ja"], COUNTRIES["US"]["th"], COUNTRIES["US"]["vi"], COUNTRIES["US"]["es"])
    i18n = rep(i18n, ph_line, us_line)

    # distBadge 500 → 600
    i18n = rep(i18n,
               '    distBadge:  {zh:"突破500种", ja:"500種突破", th:"เกิน 500 ชนิด", vi:"Vượt 500 loại", es:"Más de 500"},',
               '    distBadge:  {zh:"突破600种", ja:"600種突破", th:"เกิน 600 ชนิด", vi:"Vượt 600 loại", es:"Más de 600"},')

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=44")
    if n_v < 4:
        raise SystemExit("index.html ?v=44 count %d" % n_v)
    html = html.replace("?v=44", "?v=45")
    html = rep(html, '<span id="footNote">Ramen Dex · v44</span>', '<span id="footNote">Ramen Dex · v45</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=45 count", html.count("?v=45"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".dist-sub{" not in css:
        css += CSS_V45
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 592 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 591종 시드 (v44: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 603종 시드 (v45: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
