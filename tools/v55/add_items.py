# -*- coding: utf-8 -*-
"""v55: 신규 13종(국내 3 + 일본 5 + 해외 5) 추가,
‘오늘 뭐 먹지?’ 결과 카드 100g당 지표 배지 추가(7개국어), 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v55/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v55 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "yumyum-sooded-pork-ribs-bbq-dry-th":"THB"
};'''
CUR_NEW = '''  "yumyum-sooded-pork-ribs-bbq-dry-th":"THB",
  /* v55 신규 13종 중 해외·일본 10종의 현지 통화 가격 */
  "famima-yasai-tantanmen":"JPY", "seven-premium-rayu-niku-soba":"JPY",
  "ikemori-kuro-kakumei-soba":"JPY", "famima-junren-kaori-shoyu-ramen":"JPY",
  "lawson-kitsune-udon-150":"JPY",
  "kingcar-kavalan-whisky-beef-noodle-tw":"TWD", "vedan-shuangxiangpao-scallion-beef-noodle-tw":"TWD",
  "weilih-supiaoxiang-coriander-radish-noodle-tw":"TWD",
  "popmie-goreng-cabe-ijo-cup-id":"IDR", "cj-ohya-mi-goreng-ayam-pedas-id":"IDR"
};'''

S_OLD = '''  p100CtryLabel:["{c} 평균 대비","vs {c} average"],
'''
S_NEW = S_OLD + '''  /* v55: ‘오늘 뭐 먹지?’ 결과 카드 100g당 배지 */
  pkP100Badge:["100g당","per 100 g"],
'''

PICK_JS = '''/* ---------- v55: ‘오늘 뭐 먹지?’ 결과 카드 100g당 지표 배지 ----------
   v46 PER100·PER100_AVG·dp100Delta()를 그대로 재사용한다.
   나트륨 값이 없으면 칼로리만, PER100 데이터가 아예 없으면 배지 줄 자체를 숨긴다.
   v50 100g당 저칼로리·저나트륨 토글이 켜지면 배지가 강조되고 해당 항목에 표시가 붙는다. */
function pickP100HTML(item) {
  const v = per100Of(item);
  if (!v) return "";
  const hi = ui.pk.p100kcal || ui.pk.p100na;
  let inner = '<span class="pk-p100-t">' + esc(t("pkP100Badge")) + '</span>';
  let n = 0;
  if (v.kcal > 0) {
    n++;
    inner += '<span class="pk-p100-i" data-pk100="kcal"' + (ui.pk.p100kcal ? ' data-pk100on="1"' : '') + '><b>' + num(v.kcal) + '</b> kcal' + dp100Delta(v.kcal, PER100_AVG.kcal) + '</span>';
  }
  if (v.na !== null) {
    n++;
    inner += '<span class="pk-p100-i" data-pk100="na"' + (ui.pk.p100na ? ' data-pk100on="1"' : '') + '><b>' + num(v.na) + '</b> mg' + dp100Delta(v.na, PER100_AVG.na) + '</span>';
  }
  if (!n) return "";
  return '<span class="pk-p100' + (hi ? ' hi' : '') + '" id="pkP100">' + inner + '</span>';
}
'''

PICK_OLD = '''function rollPicker() {'''
PICK_NEW = PICK_JS + '''function rollPicker() {'''

RENDER_OLD = '''          (best ? ' · ' + esc(priceText(picked, best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + p100PickTag(picked) + '</span>' +
        '<span class="pk-desc">' + esc(nm(picked.desc)) + '</span></span>' +'''
RENDER_NEW = '''          (best ? ' · ' + esc(priceText(picked, best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + p100PickTag(picked) + '</span>' +
        pickP100HTML(picked) +
        '<span class="pk-desc">' + esc(nm(picked.desc)) + '</span></span>' +'''

CSS_ANCHOR = '''.pk-brand{font-size:10px;font-weight:700;color:var(--muted2)}'''
CSS_NEW = CSS_ANCHOR + '''
/* v55: 뽑기 결과 카드 100g당 지표 배지 */
.pk-p100{display:flex;flex-wrap:wrap;align-items:center;gap:3px 5px;margin-top:3px;padding:3px 6px;border-radius:8px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:10px;font-weight:800;color:var(--ink2);line-height:1.3;min-width:0;max-width:100%}
.pk-p100.hi{background:#FFF4EE;border-color:#F6CDBF}
.pk-p100-t{font-size:9px;font-weight:900;color:#1D4E89;white-space:nowrap}
.pk-p100.hi .pk-p100-t{color:#C0392B}
.pk-p100-i{display:inline-flex;align-items:center;gap:1px;white-space:nowrap;font-variant-numeric:tabular-nums}
.pk-p100-i b{font-size:11.5px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.pk-p100-i .dp100-d{margin-left:2px;font-size:8px}
.pk-p100-i[data-pk100on]{color:#C0392B}
@media (max-width:360px){.pk-p100{gap:2px 4px;padding:3px 5px;font-size:9.5px}.pk-p100-i b{font-size:11px}}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v55 뽑기 결과 100g당 배지
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, PICK_OLD, PICK_NEW)
    app = rep(app, RENDER_OLD, RENDER_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v54","Ramen Dex · v54"],', '  foot:["Ramen Dex · v55","Ramen Dex · v55"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".pk-p100{" not in css:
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
    n_v = html.count("?v=54")
    if n_v < 4:
        raise SystemExit("index.html ?v=54 count %d" % n_v)
    html = html.replace("?v=54", "?v=55")
    html = rep(html, '<span id="footNote">Ramen Dex · v54</span>', '<span id="footNote">Ramen Dex · v55</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=55 count", html.count("?v=55"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 716 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 715종 시드 (v54: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 728종 시드 (v55: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
