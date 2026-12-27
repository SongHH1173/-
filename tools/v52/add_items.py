# -*- coding: utf-8 -*-
"""v52: 신규 13종(국내 3 + 일본 5 + 해외 5) 추가,
도감 분포 카드에 ‘국가별 100g당 평균 지표’ 토글 패널(7개국어·국가 필터 연동) 추가,
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v52/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v52 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "haohao-premium-mi-tron-sa-te-tom-tac-vn":"VND"
};'''
CUR_NEW = '''  "haohao-premium-mi-tron-sa-te-tom-tac-vn":"VND",
  /* v52 신규 13종 중 해외·일본 10종의 현지 통화 가격 */
  "yamadai-sugomen-kyoto-fushimi-sakekasu-miso":"JPY", "yamadai-sugomen-chiba-takeoka-shoyu":"JPY",
  "maruchan-zubaan-ninniku-uma-buta-shoyu":"JPY", "maruka-peyoung-paella-yakisoba":"JPY",
  "sugakiya-shioramen-shinka-ao-togarashi-shio":"JPY",
  "maruchan-saucy-noods-sweet-cheese-us":"USD", "maruchan-saucy-noods-spicy-chicken-us":"USD",
  "indomie-hype-abis-nyemek-jogja-rendang-id":"IDR",
  "mama-spicy-chicken-korean-sauce-th":"THB", "unipresident-ramendo-tokunou-tonkotsu-tw":"TWD"
};'''

# v52: 국가별 100g당 평균 지표 — PER100 국가별 집계·증감 함수·토글 상태
FN_OLD = '''    '<span class="d-p100-note">' + esc(t("p100Note").replace("{n}", avg.n)) + '</span></div>';
}
'''
FN_NEW = FN_OLD + '''
/* ---------- v52: 국가별 100g당 평균 지표 ----------
   PER100의 100g당 값이 있는 라면을 국가별로 모아 평균 kcal·나트륨을 계산한다.
   종수가 많은 국가부터 보여 주고, 도감 전체 평균(PER100_AVG) 대비 ±%로 높낮음을 표시한다. */
let distP100Cache = null;
function distP100List() {
  if (distP100Cache) return distP100Cache;
  const m = {};
  RAMEN.forEach(r => {
    const v = per100Of(r);
    if (!v) return;
    const c = nationOf(r);
    const o = m[c] || (m[c] = {code:c, n:0, kc:0, ka:0, na:0, naN:0});
    o.n++;
    o.kc += v.kcal; o.ka++;
    if (v.na !== null) { o.na += v.na; o.naN++; }
  });
  distP100Cache = Object.keys(m).map(k => {
    const o = m[k];
    return {code:o.code, n:o.n, kcal:o.ka ? Math.round(o.kc / o.ka) : null, na:o.naN ? Math.round(o.na / o.naN) : null};
  }).sort((a, b) => (b.n - a.n) || (a.code === "KR" ? -1 : (b.code === "KR" ? 1 : 0)));
  return distP100Cache;
}
/* 도감 평균 대비 ±% 칩 (높으면 빨강, 낮으면 파랑) */
function dp100Delta(v, avg) {
  if (!avg || !v) return "";
  const d = Math.round((v - avg) / avg * 100);
  const full = esc(per100Delta(v, avg));
  if (d === 0) return '<span class="dp100-d same" title="' + full + '">±0%</span>';
  return '<span class="dp100-d ' + (d > 0 ? "up" : "down") + '" title="' + full + '">' + (d > 0 ? "+" : "") + d + '%</span>';
}
let distP100Open = false;
'''

DIST_OLD = '''        '<div class="dist-sub"><span class="dist-sub-t">' + esc(t("distCountry")) + '</span>' +
        '<div class="dist-bars dist-ctry">' + countryBars + '</div></div>';
    })();
}'''
DIST_NEW = '''        '<div class="dist-sub"><span class="dist-sub-t">' + esc(t("distCountry")) + '</span>' +
        '<div class="dist-bars dist-ctry">' + countryBars + '</div></div>';
    })() +
    /* v52: 국가별 100g당 평균 지표 — 토글을 누르면 국가별 평균 kcal·나트륨과 도감 평균 대비 ±%를 보여 준다.
       국가 행을 누르면 기존 국가 필터와 같은 동작(data-country)을 한다. */
    (() => {
      const open = distP100Open;
      let out = '<div class="dist-sub"><button class="dist-p100-btn' + (open ? " on" : "") + '" type="button" data-distp100="1" aria-expanded="' + open + '" aria-controls="distP100">' +
        '<span>' + esc(t("distP100Title")) + '</span><span class="dist-p100-caret" aria-hidden="true">' + (open ? "▴" : "▾") + '</span></button>';
      if (open) {
        const base = '<div class="dp100-row dp100-base"><span class="dp100-lbl">' + esc(t("distP100All")) +
          '<span class="dp100-n">' + esc(t("distP100Count").replace("{n}", PER100_AVG.n)) + '</span></span>' +
          '<span class="dp100-m dp100-k"><b>' + num(PER100_AVG.kcal) + '</b> kcal</span>' +
          '<span class="dp100-m dp100-na"><b>' + num(PER100_AVG.na) + '</b> mg</span></div>';
        const rows = distP100List().map(c => {
          const on = ui.country === c.code;
          const dk = dp100Delta(c.kcal, PER100_AVG.kcal);
          const dn = c.na !== null ? dp100Delta(c.na, PER100_AVG.na) : '<span class="dp100-d same">' + esc(t("distP100NoNa")) + '</span>';
          return '<button class="dp100-row' + (on ? " on" : "") + '" type="button" data-country="' + c.code + '" data-dp100row="' + c.code + '" aria-pressed="' + on + '">' +
            '<span class="dp100-lbl">' + esc(nationFlag(c.code) + " " + nationName(c.code)) + '<span class="dp100-n">' + esc(t("distP100Count").replace("{n}", c.n)) + '</span></span>' +
            '<span class="dp100-m dp100-k"><b>' + num(c.kcal) + '</b> kcal' + dk + '</span>' +
            '<span class="dp100-m dp100-na"><b>' + (c.na !== null ? num(c.na) : "–") + '</b> mg' + dn + '</span></button>';
        }).join("");
        out += '<div class="dist-p100" id="distP100"><span class="dp100-note">' + esc(t("distP100Note").replace("{n}", PER100_AVG.n)) + '</span>' +
          '<div class="dp100-head"><span></span><span>' + esc(t("distP100KcalLbl")) + '</span><span>' + esc(t("distP100NaLbl")) + '</span></div>' +
          base + rows + '</div>';
      }
      out += '</div>';
      return out;
    })();
}'''

CLICK_OLD = '''    const heatChip = e.target.closest("[data-heat]");'''
CLICK_NEW = '''    const dP100Btn = e.target.closest("[data-distp100]");
    if (dP100Btn) { distP100Open = !distP100Open; renderDist(); return; }

    const heatChip = e.target.closest("[data-heat]");'''

S_OLD = '''  statsP100Count:["{n}종 기준","based on {n} items"],
'''
S_NEW = S_OLD + '''  /* v52: 국가별 100g당 평균 지표 */
  distP100Title:["국가별 100g당 평균","Per-100 g country averages"],
  distP100Note:["100g당 지표가 있는 {n}종 기준 · 국가를 누르면 그 나라만 모아 봐요","Based on {n} items with per-100 g data · tap a country to filter"],
  distP100All:["도감 전체 평균","Dex overall average"],
  distP100Count:["{n}종","{n} items"],
  distP100KcalLbl:["kcal/100g","kcal/100 g"],
  distP100NaLbl:["mg/100g","mg/100 g"],
  distP100NoNa:["나트륨 미확인","sodium n/a"],
'''

CSS_ANCHOR = '''/* v49: 2종 비교 · 100g당 지표 행 */
.cmp-table tr.cmp-p100-row th{color:#1D4E89}
.cmp-table tr.cmp-p100-row td{border-bottom:1px dashed #DCE6F2}'''
CSS_NEW = CSS_ANCHOR + '''
/* v52: 국가별 100g당 평균 지표 토글 패널 */
.dist-p100-btn{display:flex;align-items:center;justify-content:space-between;gap:6px;width:100%;border:0;background:#F3F7FC;border-radius:9px;padding:5px 8px;font:inherit;font-size:10.5px;font-weight:900;color:var(--ink2);cursor:pointer;text-align:left}
.dist-p100-btn:hover{background:#E8F0FA}
.dist-p100-btn.on{background:#1B1B1F;color:#fff}
.dist-p100-caret{font-size:9px;opacity:.8}
.dist-p100{margin-top:5px;display:flex;flex-direction:column;gap:3px}
.dp100-note{font-size:9px;line-height:1.45;color:#8A9099;font-weight:700}
.dp100-head{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:6px;font-size:8.5px;font-weight:900;color:#8A9099;padding:0 5px}
.dp100-head span:nth-child(2),.dp100-head span:nth-child(3){text-align:right;min-width:64px}
.dp100-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,auto) minmax(0,auto);align-items:center;gap:4px 6px;border:0;background:transparent;padding:3px 5px;border-radius:7px;cursor:pointer;font:inherit;text-align:left;width:100%}
.dp100-row:hover{background:#FAF8F3}
.dp100-row.on{background:var(--ink,#1B1B1F);color:#fff}
.dp100-row.on .dp100-lbl,.dp100-row.on .dp100-m b{color:#fff}
.dp100-row.on .dp100-n{background:rgba(255,255,255,.2);color:#fff}
.dp100-row.dp100-base{background:#F3F7FC;border:1px solid #D9E4F2;cursor:default}
.dp100-row.dp100-base:hover{background:#F3F7FC}
.dp100-lbl{display:flex;align-items:center;gap:4px;min-width:0;font-size:10px;font-weight:900;color:var(--ink2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dp100-n{flex:0 0 auto;font-size:8.5px;font-weight:800;color:#8A9099;background:#F1EFEA;border-radius:999px;padding:1px 5px}
.dp100-m{display:flex;align-items:baseline;justify-content:flex-end;gap:2px;font-size:8.5px;font-weight:800;color:#8A9099;white-space:nowrap;font-variant-numeric:tabular-nums;min-width:64px}
.dp100-m b{font-size:10.5px;font-weight:900;color:var(--ink2)}
.dp100-d{font-size:8px;font-weight:900;padding:1px 4px;border-radius:999px;margin-left:2px}
.dp100-d.up{color:#C0392B;background:#FCE9E6}
.dp100-d.down{color:#1F6FB2;background:#E6F1FA}
.dp100-d.same{color:#6B7280;background:#F1F2F4}
@media (max-width:400px){
  .dp100-row{grid-template-columns:minmax(0,1fr) auto;row-gap:1px}
  .dp100-row .dp100-na{grid-column:1 / -1}
  .dp100-head{display:none}
  .dp100-m{min-width:0}
}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v52: 국가별 100g당 평균 지표
    app = rep(app, FN_OLD, FN_NEW)
    app = rep(app, DIST_OLD, DIST_NEW)
    app = rep(app, CLICK_OLD, CLICK_NEW)
    app = rep(app, S_OLD, S_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v51","Ramen Dex · v51"],', '  foot:["Ramen Dex · v52","Ramen Dex · v52"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".dist-p100-btn{" not in css:
        css = rep(css, CSS_ANCHOR, CSS_NEW)
        io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 6) i18n.js — 이름·제조사·UI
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
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=51")
    if n_v < 4:
        raise SystemExit("index.html ?v=51 count %d" % n_v)
    html = html.replace("?v=51", "?v=52")
    html = rep(html, '<span id="footNote">Ramen Dex · v51</span>', '<span id="footNote">Ramen Dex · v52</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=52 count", html.count("?v=52"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 677 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 676종 시드 (v51: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 689종 시드 (v52: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
