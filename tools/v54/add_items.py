# -*- coding: utf-8 -*-
"""v54: 신규 13종(국내 3 + 일본 5 + 해외 5) 추가,
도감 필터 결과 ‘100g당 평균’ 요약 줄 추가(7개국어), 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v54/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v54 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "indomie-hype-abis-nyemek-banglahdese-kari-id":"IDR"
};'''
CUR_NEW = '''  "indomie-hype-abis-nyemek-banglahdese-kari-id":"IDR",
  /* v54 신규 13종 중 해외·일본 10종의 현지 통화 가격 */
  "sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon":"JPY", "nissin-cupnoodle-shiromiso":"JPY",
  "nissin-donbei-benishoga-tenso":"JPY",
  "maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba":"JPY",
  "myojo-ippei-chan-kansai-okonomiyaki-yakisoba":"JPY",
  "samyang-buldak-taco-us":"USD", "jif-peanut-butter-ramen-us":"USD",
  "jif-pad-thai-ramen-us":"USD",
  "yumyum-sooded-scramble-egg-shrimp-dry-th":"THB",
  "yumyum-sooded-pork-ribs-bbq-dry-th":"THB"
};'''

S_OLD = '''  p100CtryLabel:["{c} 평균 대비","vs {c} average"],
'''
S_NEW = S_OLD + '''  /* v54: 도감 필터 결과 100g당 평균 요약 줄 */
  listSumCount:["현재 {n}종","Showing {n}"],
  listSumAvg:["100g당 평균","per-100 g avg"],
  listSumBase:["100g당 지표 {n}종 기준","across {n} items with per-100 g data"],
'''

CACHE_OLD = '''  el.tabs = $("#tabs"); el.chips = $("#chips"); el.grid = $("#grid");
'''
CACHE_NEW = '''  el.tabs = $("#tabs"); el.chips = $("#chips"); el.grid = $("#grid"); el.listSum = $("#listSum");
'''

SUMMARY_JS = '''/* ---------- v54: 도감 필터 결과 ‘100g당 평균’ 요약 줄 ----------
   검색·국가·분류·제조사·형태·맵기·가격대·빠른 컬렉션·원산·출시·나트륨 필터가 하나라도
   걸려 있거나 목록이 전체 도감과 다르면 그리드 위에 한 줄로 보여 준다.
   v46 PER100·PER100_AVG·dp100Delta()를 그대로 재사용하고,
   100g당 데이터가 없는 목록이면 개수만, 나트륨이 0건이면 나트륨 수치는 숨긴다. */
function listFilterCount() {
  let n = 0;
  if (ui.q && ui.q.trim()) n++;
  if (ui.filter !== "all") n++;
  if (ui.brand !== "all") n++;
  if (ui.fmt !== "all") n++;
  if (ui.priceBand !== "all") n++;
  if (ui.heat !== "all") n++;
  if (ui.fresh !== "all") n++;
  if (ui.origin !== "all") n++;
  if (ui.country !== "all") n++;
  if (ui.sodium !== "all") n++;
  return n;
}
function listP100Avg(list) {
  let kc = 0, kn = 0, na = 0, nan = 0;
  for (let i = 0; i < list.length; i++) {
    const v = per100Of(list[i]);
    if (!v) continue;
    if (v.kcal > 0) { kc += v.kcal; kn++; }
    if (v.na !== null) { na += v.na; nan++; }
  }
  return {n: kn, kcal: kn ? Math.round(kc / kn) : null, na: nan ? Math.round(na / nan) : null};
}
function listSummaryHTML(list) {
  const s = listP100Avg(list);
  let h = '<span class="flist-sum-item flist-sum-cnt" data-lsum="count">' + esc(t("listSumCount").replace("{n}", num(list.length))) + '</span>';
  if (s.n > 0) {
    h += '<span class="flist-sum-sep" aria-hidden="true">·</span><span class="flist-sum-lbl">' + esc(t("listSumAvg")) + '</span>';
    if (s.kcal !== null) {
      h += '<span class="flist-sum-item flist-sum-val" data-lsum="kcal"><b>' + num(s.kcal) + '</b>kcal' + dp100Delta(s.kcal, PER100_AVG.kcal) + '</span>';
    }
    if (s.na !== null) {
      h += '<span class="flist-sum-item flist-sum-val" data-lsum="na"><b>' + num(s.na) + '</b>mg' + dp100Delta(s.na, PER100_AVG.na) + '</span>';
    }
    h += '<span class="flist-sum-base" data-lsum="base">' + esc(t("listSumBase").replace("{n}", num(s.n))) + '</span>';
  }
  return h;
}
function renderListSummary(list) {
  if (!el.listSum) return;
  const show = listFilterCount() > 0 || list.length !== RAMEN.length;
  el.listSum.hidden = !show;
  el.listSum.innerHTML = show ? listSummaryHTML(list) : "";
}
'''

RENDER_OLD = '''function renderList() {
  const list = visibleList();
'''
RENDER_NEW = SUMMARY_JS + '''function renderList() {
  const list = visibleList();
  renderListSummary(list);
'''

CSS_ANCHOR = '''.d-p100-ctry .dp100-d{margin-left:1px}'''
CSS_NEW = CSS_ANCHOR + '''
/* v54: 도감 필터 결과 100g당 평균 요약 줄 */
.flist-sum{display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px;margin:2px 0 8px;padding:7px 10px;border-radius:10px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:11px;font-weight:800;color:var(--ink2);line-height:1.35;min-width:0}
.flist-sum[hidden]{display:none}
.flist-sum-item{display:inline-flex;align-items:center;gap:2px;white-space:nowrap;font-variant-numeric:tabular-nums}
.flist-sum-cnt{font-weight:900;color:var(--ink,#1B1B1F)}
.flist-sum-lbl{color:#1D4E89;font-weight:900}
.flist-sum-val b{font-size:13px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.flist-sum-val .dp100-d{margin-left:2px}
.flist-sum-base{font-size:9.5px;font-weight:700;color:#8A8F98}
.flist-sum-sep{color:#B7C6D9}
@media (max-width:400px){.flist-sum{padding:6px 8px;gap:3px 5px;font-size:10.5px}.flist-sum-val b{font-size:12px}}'''

GRID_OLD = '''    <main class="grid" id="grid"></main>'''
GRID_NEW = '''    <div class="flist-sum" id="listSum" hidden></div>

    <main class="grid" id="grid"></main>'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v54 요약 줄
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, CACHE_OLD, CACHE_NEW)
    app = rep(app, RENDER_OLD, RENDER_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v53","Ramen Dex · v53"],', '  foot:["Ramen Dex · v54","Ramen Dex · v54"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".flist-sum{" not in css:
        css = rep(css, CSS_ANCHOR, CSS_NEW)
        io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 6) i18n.js — 이름·브랜드·UI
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
    anchor2 = "\n  },\n  countries: {"
    at2 = i18n.index(anchor2)
    i18n = i18n[:at2] + "\n" + "\n".join(badd) + i18n[at2:]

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
    n_v = html.count("?v=53")
    if n_v < 4:
        raise SystemExit("index.html ?v=53 count %d" % n_v)
    html = html.replace("?v=53", "?v=54")
    html = rep(html, '<span id="footNote">Ramen Dex · v53</span>', '<span id="footNote">Ramen Dex · v54</span>')
    html = rep(html, GRID_OLD, GRID_NEW)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=54 count", html.count("?v=54"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 703 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 702종 시드 (v53: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 715종 시드 (v54: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
