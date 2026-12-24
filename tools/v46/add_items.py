# -*- coding: utf-8 -*-
"""v46: 신규 12종(국내 2 + 일본 4 + 해외 6) 추가, 상세 시트 100g당 비교 지표(7개국어),
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v46/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v46 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


PER100_ANCHOR = "const microCount = () => RAMEN.filter(r => isMicro(r)).length;\n"

PER100_JS = r'''/* ---------- v46: 100g당 비교 지표 ----------
   설명(desc.ko)에 적힌 '###g ... ###kcal' 표기를 읽어 100g당 칼로리·나트륨을 계산한다.
   같은 문장에 적힌 나트륨(mg)까지 100g 기준으로 환산해 도감 평균과 비교한다.
   중량·열량이 함께 확인된 항목에만 표시하고, 없는 항목은 비워 둔다. */
const PER100 = (() => {
  const out = {};
  const pats = [
    /(\d+(?:\.\d+)?)\s*g\s*당\s*(\d[\d,]*)\s*kcal/,
    /1인분[^.]{0,16}?(\d+(?:\.\d+)?)\s*g[^.]{0,8}?(\d[\d,]*)\s*kcal/,
    /(\d+(?:\.\d+)?)\s*g(?:\s*\([^)]*\))?\s*[·,]?\s*(\d[\d,]*)\s*kcal/
  ];
  RAMEN.forEach(r => {
    const src = (r.desc && r.desc.ko) || "";
    let m = null;
    for (let i = 0; i < pats.length; i++) {
      const c = pats[i].exec(src);
      if (c && (!m || c.index < m.index)) m = c;
    }
    if (!m) return;
    const w = Number(m[1]), kc = Number(m[2].replace(/,/g, ""));
    if (!(w >= 20 && w <= 1500) || !(kc > 0)) return;
    const k100 = Math.round(kc / w * 100);
    if (k100 < 80 || k100 > 700) return;
    let n100 = null;
    const tail = src.slice(m.index + m[0].length, m.index + m[0].length + 48);
    const stop = tail.search(/[.)]/);
    const seg = stop >= 0 ? tail.slice(0, stop) : tail;
    const nm = /나트륨\s*([\d,]+)\s*mg/.exec(seg);
    if (nm) {
      const v = Math.round(Number(nm[1].replace(/,/g, "")) / w * 100);
      if (v >= 100 && v <= 5000) n100 = v;
    }
    out[r.id] = {kcal: k100, na: n100};
  });
  return out;
})();
const per100Of = item => (item && PER100[item.id]) || null;
const PER100_AVG = (() => {
  const vals = Object.keys(PER100).map(k => PER100[k]);
  const kc = vals.filter(v => v.kcal > 0).map(v => v.kcal);
  const na = vals.filter(v => v.na !== null).map(v => v.na);
  const avg = a => a.length ? Math.round(a.reduce((s, x) => s + x, 0) / a.length) : null;
  return {kcal: avg(kc), na: avg(na), n: vals.length};
})();
function per100Delta(v, avg) {
  if (!avg || !v) return "";
  const d = Math.round((v - avg) / avg * 100);
  if (d === 0) return t("p100Same");
  return t(d < 0 ? "p100Low" : "p100High").replace("{p}", Math.abs(d));
}
function per100ItemHTML(key, val, unit, avgVal) {
  const delta = per100Delta(val, avgVal);
  return '<div class="d-p100-item" data-p100="' + key + '"><span class="d-p100-k">' + esc(t(key === "kcal" ? "p100Kcal" : "p100Na")) + '</span>' +
    '<span class="d-p100-v"><b>' + num(val) + '</b><span>' + unit + '</span></span>' +
    '<span class="d-p100-avg">' + esc(t("p100Avg").replace("{v}", num(avgVal) + " " + unit)) +
      (delta ? ' · ' + esc(delta) : '') + '</span></div>';
}
function per100HTML(item) {
  const v = per100Of(item);
  if (!v) return "";
  const avg = PER100_AVG;
  let row = "";
  if (avg.kcal) row += per100ItemHTML("kcal", v.kcal, "kcal", avg.kcal);
  if (v.na !== null && avg.na) row += per100ItemHTML("na", v.na, "mg", avg.na);
  if (!row) return "";
  return '<div class="d-p100" id="per100"><span class="d-p100-t">' + esc(t("p100Title")) + '</span>' +
    '<div class="d-p100-row">' + row + '</div>' +
    '<span class="d-p100-note">' + esc(t("p100Note").replace("{n}", avg.n)) + '</span></div>';
}
'''

CSS_V46 = r'''
/* v46: 100g당 비교 지표 */
.d-p100{margin-top:10px;border:1px solid var(--line2);border-radius:12px;padding:10px 12px;background:#FCFBF8}
.d-p100-t{display:block;font-size:11px;font-weight:900;letter-spacing:.02em;color:var(--ink2);margin-bottom:6px}
.d-p100-row{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.d-p100-item{display:flex;flex-direction:column;gap:1px;padding:7px 9px;border-radius:9px;background:#F4F1EA;border:1px solid var(--line2);min-width:0}
.d-p100-k{font-size:10px;font-weight:800;color:var(--ink2)}
.d-p100-v{display:flex;align-items:baseline;gap:3px}
.d-p100-v b{font-size:19px;font-weight:900;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:var(--ink,#1B1B1F)}
.d-p100-v span{font-size:10px;font-weight:800;color:var(--ink2)}
.d-p100-avg{font-size:10px;font-weight:700;color:var(--ink2);line-height:1.35;word-break:keep-all}
.d-p100-note{display:block;margin-top:6px;font-size:10px;line-height:1.45;color:#8A8F98}
@media (max-width:400px){.d-p100-row{grid-template-columns:1fr}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v46 100g당 비교 지표 + 버전
    app = rep(app,
              '  distCountry:["국가별 분포","By country"],\n',
              '  distCountry:["국가별 분포","By country"],\n'
              '  /* v46: 100g당 비교 지표 */\n'
              '  p100Title:["100g당 비교","Per 100 g"],\n'
              '  p100Kcal:["칼로리 / 100g","Calories / 100 g"],\n'
              '  p100Na:["나트륨 / 100g","Sodium / 100 g"],\n'
              '  p100Avg:["도감 평균 {v}","Dex average {v}"],\n'
              '  p100Low:["평균보다 {p}% 낮음","{p}% below average"],\n'
              '  p100High:["평균보다 {p}% 높음","{p}% above average"],\n'
              '  p100Same:["도감 평균과 같음","At the dex average"],\n'
              '  p100Note:["설명에 적힌 1회분 중량과 영양 표기를 100g으로 환산했어요. 도감 {n}종에서 계산한 평균과 비교합니다.","Converted to 100 g from the serving weight and nutrition in the description; compared with the dex average across {n} items."],\n')
    app = rep(app, '  foot:["Ramen Dex · v45","Ramen Dex · v45"],', '  foot:["Ramen Dex · v46","Ramen Dex · v46"],')

    # 3) PER100 계산·표시 함수
    app = rep(app, PER100_ANCHOR, PER100_ANCHOR + "\n" + PER100_JS)

    # 4) 상세 시트에 100g당 비교 지표 삽입 (1일 기준치 아래)
    app = rep(app, "      dailyRefHTML(item) +\n", "      dailyRefHTML(item) +\n      per100HTML(item) +\n")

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

    badd = []
    for k, v in BRANDS.items():
        badd.append('    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    kanchor = "\n  }\n  ,countries: {"
    kb = i18n.index(kanchor)
    i18n = i18n[:kb] + ",\n" + ",\n".join(badd) + i18n[kb:]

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
    n_v = html.count("?v=45")
    if n_v < 4:
        raise SystemExit("index.html ?v=45 count %d" % n_v)
    html = html.replace("?v=45", "?v=46")
    html = rep(html, '<span id="footNote">Ramen Dex · v45</span>', '<span id="footNote">Ramen Dex · v46</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=46 count", html.count("?v=46"))

    # 7) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".d-p100{" not in css:
        css += CSS_V46
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 604 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 603종 시드 (v45: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 615종 시드 (v46: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
