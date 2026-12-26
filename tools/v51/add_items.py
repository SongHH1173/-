# -*- coding: utf-8 -*-
"""v51: 신규 13종(국내 3 + 일본 5 + 해외 5) 추가,
‘내 수집 통계 요약 모달’에 100g당 평균 지표(7개국어)·복사 텍스트 반영,
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v51/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v51 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "taiwan-ttl-guai-five-spice-teppan-dry-noodle":"TWD"
};'''
CUR_NEW = '''  "taiwan-ttl-guai-five-spice-teppan-dry-noodle":"TWD",
  /* v51 신규 13종 중 해외·일본 10종의 현지 통화 가격 */
  "acecook-otoriyose-nippon-hanasaki-crab-shoyu":"JPY", "acecook-otoriyose-nippon-ise-ebi-miso":"JPY",
  "acecook-otoriyose-nippon-oma-tuna-shio":"JPY", "acecook-supercup-1-5-shibire-tantanmen":"JPY",
  "myojo-ippei-chan-omori-kohaku-mayo":"JPY",
  "nissin-cup-noodles-wings-spicy-buffalo-ranch-us":"USD", "nissin-cup-noodles-wings-garlic-parmesan-us":"USD",
  "mie-sedaap-cup-goreng-pedas-dinamit-id":"IDR", "cj-ohya-mi-kuah-ayam-bawang-id":"IDR",
  "haohao-premium-mi-tron-sa-te-tom-tac-vn":"VND"
};'''

# v51: 내 수집 통계 100g당 평균 — collectionStats 계산부
CS_OLD = '''  let heat = 0, kcal = 0, kcalN = 0;
  eaten.forEach(r => {
    catN[r.cat] = (catN[r.cat] || 0) + 1;
    (r.formats || []).forEach(f => { if (formN[f] !== undefined) formN[f]++; });
    heat += (r.taste && r.taste.heat) || 0;
    const v = nutriOf(r);
    if (v && v.kcal) { kcal += v.kcal; kcalN++; }
  });'''
CS_NEW = '''  let heat = 0, kcal = 0, kcalN = 0;
  /* v51: 먹어본 항목 중 100g당 지표가 있는 라면의 평균 kcal·나트륨 */
  let p100K = 0, p100KN = 0, p100Na = 0, p100NaN = 0;
  eaten.forEach(r => {
    catN[r.cat] = (catN[r.cat] || 0) + 1;
    (r.formats || []).forEach(f => { if (formN[f] !== undefined) formN[f]++; });
    heat += (r.taste && r.taste.heat) || 0;
    const v = nutriOf(r);
    if (v && v.kcal) { kcal += v.kcal; kcalN++; }
    const q = per100Of(r);
    if (q) {
      if (q.kcal) { p100K += q.kcal; p100KN++; }
      if (q.na !== null) { p100Na += q.na; p100NaN++; }
    }
  });'''

RET_OLD = '''    avgHeat: n ? heat / n : null,
    avgKcal: kcalN ? Math.round(kcal / kcalN) : null,
    recent: RECENT.slice(0, 5).map(find).filter(Boolean)
  };'''
RET_NEW = '''    avgHeat: n ? heat / n : null,
    avgKcal: kcalN ? Math.round(kcal / kcalN) : null,
    /* v51: 먹어본 100g당 평균 (도감 평균 PER100_AVG 와 비교) */
    p100N: p100KN,
    p100Kcal: p100KN ? Math.round(p100K / p100KN) : null,
    p100Na: p100NaN ? Math.round(p100Na / p100NaN) : null,
    recent: RECENT.slice(0, 5).map(find).filter(Boolean)
  };'''

SHARE_OLD = '''    lines.push(t("statsAvgHeat") + ": " + fm(s.avgHeat) + "/5" +
      (s.avgKcal ? " · " + t("statsAvgKcal") + ": " + s.avgKcal + " kcal" : ""));
  }'''
SHARE_NEW = '''    lines.push(t("statsAvgHeat") + ": " + fm(s.avgHeat) + "/5" +
      (s.avgKcal ? " · " + t("statsAvgKcal") + ": " + s.avgKcal + " kcal" : ""));
    /* v51: 100g당 평균 지표와 도감 평균 대비 증감 */
    if (s.p100Kcal !== null || s.p100Na !== null) {
      let p100txt = "";
      if (s.p100Kcal !== null) p100txt += t("p100Kcal") + " " + num(s.p100Kcal) + " kcal (" + per100Delta(s.p100Kcal, PER100_AVG.kcal) + ")";
      if (s.p100Na !== null && PER100_AVG.na) {
        if (p100txt) p100txt += " · ";
        p100txt += t("p100Na") + " " + num(s.p100Na) + " mg (" + per100Delta(s.p100Na, PER100_AVG.na) + ")";
      }
      lines.push(t("statsP100Line") + ": " + p100txt + " · " + t("statsP100Count").replace("{n}", s.p100N));
    }
  }'''

FN_OLD = '''let statsModalRef = null;'''
FN_NEW = '''/* v51: 내 수집 통계 모달의 100g당 평균 지표 HTML. 먹어본 100g당 데이터가 없으면 안내만 보여 준다. */
function statsP100HTML(s) {
  const head = '<b class="st-p100-t">' + esc(t("statsP100Title")) + '</b>';
  if (s.p100Kcal === null && s.p100Na === null) {
    return '<div class="st-p100" id="statsP100">' + head +
      '<p class="st-p100-need">' + esc(t("statsP100Need")) + '</p></div>';
  }
  let row = "";
  if (s.p100Kcal !== null && PER100_AVG.kcal) {
    const dk = per100Delta(s.p100Kcal, PER100_AVG.kcal);
    row += '<div class="st-p100-item" data-stp100="kcal"><span class="st-p100-k">' + esc(t("p100Kcal")) + '</span>' +
      '<span class="st-p100-v"><b>' + num(s.p100Kcal) + '</b><span> kcal</span></span>' +
      '<span class="st-p100-avg">' + esc(t("p100Avg").replace("{v}", num(PER100_AVG.kcal) + " kcal")) + (dk ? ' · ' + esc(dk) : '') + '</span></div>';
  }
  if (s.p100Na !== null && PER100_AVG.na) {
    const dn = per100Delta(s.p100Na, PER100_AVG.na);
    row += '<div class="st-p100-item" data-stp100="na"><span class="st-p100-k">' + esc(t("p100Na")) + '</span>' +
      '<span class="st-p100-v"><b>' + num(s.p100Na) + '</b><span> mg</span></span>' +
      '<span class="st-p100-avg">' + esc(t("p100Avg").replace("{v}", num(PER100_AVG.na) + " mg")) + (dn ? ' · ' + esc(dn) : '') + '</span></div>';
  }
  return '<div class="st-p100" id="statsP100">' + head + '<div class="st-p100-row">' + row + '</div>' +
    '<span class="st-p100-note">' + esc(t("statsP100Count").replace("{n}", s.p100N)) + ' · ' + esc(t("p100Note").replace("{n}", PER100_AVG.n)) + '</span></div>';
}
let statsModalRef = null;'''

GRID_OLD = '''    '<div class="t-grid st-grid">' + tiles + '</div>' + recent +'''
GRID_NEW = '''    '<div class="t-grid st-grid">' + tiles + '</div>' + statsP100HTML(s) + recent +'''

S_OLD = '''  statsCountryLine:["국가 완주 {done}/{total}","Countries {done}/{total} completed"],
'''
S_NEW = '''  statsCountryLine:["국가 완주 {done}/{total}","Countries {done}/{total} completed"],
  /* v51: 내 수집 통계 100g당 평균 지표 */
  statsP100Title:["먹어본 100g당 평균","Your per-100 g average"],
  statsP100Need:["100g당 정보가 있는 라면을 먹어보면 도감 평균과 비교해 드려요","Try a ramen with per-100 g data to compare with the dex average"],
  statsP100Line:["먹어본 100g당 평균","Per-100 g average tried"],
  statsP100Count:["{n}종 기준","based on {n} items"],
'''

CSS_ANCHOR = '''@media (max-width:460px){.st-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}'''
CSS_NEW = CSS_ANCHOR + '''
/* v51: 내 수집 통계 100g당 평균 지표 */
.st-p100{background:#F3F7FC;border:1px solid #D9E4F2;border-radius:12px;padding:10px 11px;margin:0 0 10px}
.st-p100-t{display:block;font-size:10.5px;font-weight:900;color:#5A6B84;margin-bottom:6px}
.st-p100-row{display:flex;flex-direction:column;gap:6px}
.st-p100-item{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px}
.st-p100-k{font-size:10px;font-weight:900;color:#5A6B84;min-width:72px}
.st-p100-v b{font-size:15px;font-weight:900}
.st-p100-v span{font-size:9.5px;font-weight:800;color:#8A9099}
.st-p100-avg{font-size:9.5px;font-weight:800;color:#5A6B84}
.st-p100-note{display:block;margin-top:6px;font-size:9px;line-height:1.5;color:#8A9099;font-weight:700}
.st-p100-need{margin:0;font-size:11px;line-height:1.55;color:var(--muted2)}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v51: 내 수집 통계 100g당 평균 지표
    app = rep(app, CS_OLD, CS_NEW)
    app = rep(app, RET_OLD, RET_NEW)
    app = rep(app, SHARE_OLD, SHARE_NEW)
    app = rep(app, FN_OLD, FN_NEW)
    app = rep(app, GRID_OLD, GRID_NEW)
    app = rep(app, S_OLD, S_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v50","Ramen Dex · v50"],', '  foot:["Ramen Dex · v51","Ramen Dex · v51"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".st-p100{" not in css:
        css = rep(css, CSS_ANCHOR, CSS_NEW)
        io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 6) i18n.js — 이름·UI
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
        banchor = "\n  },\n  countries: {"
        bat = i18n.index(banchor)
        i18n = i18n[:bat] + ",\n" + "\n".join(badd) + i18n[bat:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    uadd.append('    statsP100Count: {zh:"按{n}种计算", ja:"{n}種基準", th:"อิงจาก {n} รายการ", vi:"dựa trên {n} món", es:"sobre {n} productos"},')
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=50")
    if n_v < 4:
        raise SystemExit("index.html ?v=50 count %d" % n_v)
    html = html.replace("?v=50", "?v=51")
    html = rep(html, '<span id="footNote">Ramen Dex · v50</span>', '<span id="footNote">Ramen Dex · v51</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=51 count", html.count("?v=51"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 664 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 663종 시드 (v50: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 676종 시드 (v51: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
