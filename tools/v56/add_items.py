# -*- coding: utf-8 -*-
"""v56: 신규 12종(국내 3 + 일본 5 + 해외 4) 추가,
‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 추가(7개국어), 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v56/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v56 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "popmie-goreng-cabe-ijo-cup-id":"IDR", "cj-ohya-mi-goreng-ayam-pedas-id":"IDR"
};'''
CUR_NEW = '''  "popmie-goreng-cabe-ijo-cup-id":"IDR", "cj-ohya-mi-goreng-ayam-pedas-id":"IDR",
  /* v56 신규 12종 중 해외·일본 10종의 현지 통화 가격 */
  "seven-premium-tomita-buta-mazesoba":"JPY", "seven-premium-sumire-allstars-miso":"JPY",
  "seven-premium-ninniku-shoyu-mazesoba":"JPY", "maruchan-tanakashoten-karaoni-tonkotsu":"JPY",
  "nongshim-bowl-noodle-chipotle-shrimp-us":"USD", "nongshim-bowl-noodle-spicy-cheese-us":"USD",
  "weilih-cup-noodle-stewed-beef-tw":"TWD", "vedan-suiyuan-mala-milk-hotpot-noodle-tw":"TWD",
  "weilih-cup-noodle-hot-sour-shrimp-tw":"TWD"
};'''

S_OLD = '''  pkP100Badge:["100g당","per 100 g"],
'''
S_NEW = S_OLD + '''  /* v56: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 */
  t5P100Avg:["TOP 5 100g당 평균","TOP 5 per-100 g avg"],
  t5P100Base:["TOP 5 중 100g당 지표 {n}종 기준","across {n} of your TOP 5 with per-100 g data"],
'''

T5_JS = '''/* ---------- v56: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 ----------
   TOP 5에 담은 라면 중 v46 PER100 보유 종만 v54 listP100Avg()로 집계해
   100g당 평균 kcal·나트륨과 도감 전체 평균(PER100_AVG) 대비 ±% 칩(dp100Delta 재사용)을 보여 준다.
   TOP 5가 비었거나 PER100 보유 종이 0종이면 줄 자체를 숨기고,
   나트륨 값이 있는 항목이 없으면 칼로리만 표시한다. */
function t5P100HTML() {
  const list = top5List();
  if (!list.length) return "";
  const s = listP100Avg(list.map(find).filter(Boolean));
  if (s.n <= 0) return "";
  let h = '<span class="t5-p100-lbl">' + esc(t("t5P100Avg")) + '</span>';
  if (s.kcal !== null) {
    h += '<span class="t5-p100-i" data-t5p100="kcal"><b>' + num(s.kcal) + '</b>kcal' + dp100Delta(s.kcal, PER100_AVG.kcal) + '</span>';
  }
  if (s.na !== null) {
    if (s.kcal !== null) h += '<span class="t5-p100-sep" aria-hidden="true">·</span>';
    h += '<span class="t5-p100-i" data-t5p100="na"><b>' + num(s.na) + '</b>mg' + dp100Delta(s.na, PER100_AVG.na) + '</span>';
  }
  h += '<span class="t5-p100-base" data-t5p100="base">' + esc(t("t5P100Base").replace("{n}", num(s.n))) + '</span>';
  return h;
}
function renderT5P100() {
  if (!el.t5P100) return;
  const h = t5P100HTML();
  el.t5P100.innerHTML = h;
  el.t5P100.hidden = !h;
}
'''

T5_OLD = '''function renderTop5Picker() {'''
T5_NEW = T5_JS + '''function renderTop5Picker() {'''

SUM_OLD = '''  el.t5Sum.innerHTML = '<span class="cnt">' + esc(t("t5Count").replace("{n}", list.length)) + '</span>' +
    (list.length ? '<span class="live"><i></i>' + esc(t("t5Live")) + '</span>' : '');
'''
SUM_NEW = SUM_OLD + '''  renderT5P100();
'''

EL_OLD = '''  el.t5Badge = $("#t5Badge"); el.t5List = $("#t5List"); el.t5Legend = $("#t5Legend"); el.t5Sum = $("#t5Sum");
'''
EL_NEW = EL_OLD + '''  el.t5P100 = $("#t5P100");
'''

HTML_OLD = '''    <div class="t5-sum" id="t5Sum"></div>
'''
HTML_NEW = HTML_OLD + '''    <div class="t5-p100" id="t5P100" hidden></div>
'''

CSS_ANCHOR = '''.t5-sum .live i{width:6px;height:6px;border-radius:50%;background:var(--green);display:block}'''
CSS_NEW = CSS_ANCHOR + '''
/* v56: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄 */
.t5-p100{display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px;margin:8px 16px 0;padding:7px 10px;border-radius:10px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:11px;font-weight:800;color:var(--ink2);line-height:1.35;min-width:0;max-width:100%}
.t5-p100[hidden]{display:none}
.t5-p100-lbl{color:#1D4E89;font-weight:900}
.t5-p100-i{display:inline-flex;align-items:center;gap:2px;white-space:nowrap;font-variant-numeric:tabular-nums}
.t5-p100-i b{font-size:13px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.t5-p100-i .dp100-d{margin-left:2px}
.t5-p100-base{font-size:9.5px;font-weight:700;color:#8A8F98}
.t5-p100-sep{color:#B7C6D9}
@media (max-width:400px){.t5-p100{margin:8px 12px 0;padding:6px 8px;gap:3px 5px;font-size:10.5px}.t5-p100-i b{font-size:12px}}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v56 TOP 5 100g당 평균 요약 줄
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, EL_OLD, EL_NEW)
    app = rep(app, T5_OLD, T5_NEW)
    app = rep(app, SUM_OLD, SUM_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v55","Ramen Dex · v55"],', '  foot:["Ramen Dex · v56","Ramen Dex · v56"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".t5-p100{" not in css:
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
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=55")
    if n_v < 4:
        raise SystemExit("index.html ?v=55 count %d" % n_v)
    html = html.replace("?v=55", "?v=56")
    html = rep(html, '<span id="footNote">Ramen Dex · v55</span>', '<span id="footNote">Ramen Dex · v56</span>')
    html = rep(html, HTML_OLD, HTML_NEW)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=56 count", html.count("?v=56"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 729 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 728종 시드 (v55: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 740종 시드 (v56: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
