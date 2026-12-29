# -*- coding: utf-8 -*-
"""v57: 신규 15종(국내 5 + 일본 5 + 해외 5) 추가,
750종 돌파 배지(7개국어) · 상세 시트 추천 카드 100g당 지표 칩(7개국어) · 버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v57/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v57 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CUR_OLD = '''  "weilih-cup-noodle-hot-sour-shrimp-tw":"TWD"
};'''
CUR_NEW = '''  "weilih-cup-noodle-hot-sour-shrimp-tw":"TWD",
  /* v57 신규 15종 중 해외·일본 10종의 현지 통화 가격 */
  "sanpo-yakibuta-ramen-kotteri-tonkotsu":"JPY", "myojo-chukazanmai-jukei-hanten-maratanmen":"JPY",
  "sugakiya-karame-no-karame-karakara-uo":"JPY", "lawson-kaisen-chige-ramen":"JPY",
  "nissin-wagyumafia-ultra-raoh-seafood":"JPY",
  "laoxiezhen-ginseng-chicken-noodle-tw":"TWD", "masterspicy-green-pepper-clam-soup-noodle-tw":"TWD",
  "jif-hot-honey-peanut-butter-noodles-us":"USD", "kraft-cheesy-ramen-spicy-us":"USD",
  "mama-ok-rose-high-fiber-th":"THB"
};'''

# 750종 돌파 배지
BADGE_OLD = '''  distBadge:["700종 돌파","Past 700"],'''
BADGE_NEW = '''  distBadge:["750종 돌파","Past 750"],'''
BADGE_I18N_OLD = '''    distBadge:  {zh:"突破700种", ja:"700種突破", th:"เกิน 700 ชนิด", vi:"Vượt 700 loại", es:"Más de 700"},'''
BADGE_I18N_NEW = '''    distBadge:  {zh:"突破750种", ja:"750種突破", th:"เกิน 750 ชนิด", vi:"Vượt 750 loại", es:"Más de 750"},'''

# 상세 시트 ‘이 라면이 좋다면’ 추천 카드 100g당 지표 칩
SIM_FN = '''/* ---------- v57: 상세 시트 ‘이 라면이 좋다면’ 추천 카드 100g당 지표 칩 ----------
   v46 PER100·PER100_AVG·dp100Delta()를 재사용해 추천 라면 카드에
   100g당 kcal·나트륨과 도감 평균 대비 ±% 칩을 작고 깔끔하게 붙인다.
   PER100 보유 종만 표시하고, 없으면 빈 문자열로 깔끔하게 생략한다. */
function simP100HTML(r) {
  const v = per100Of(r);
  if (!v || !v.kcal) return "";
  let inner = '<span class="sim-p100-t">' + esc(t("pkP100Badge")) + '</span>';
  inner += '<span class="sim-p100-i" data-simp100="kcal"><b>' + num(v.kcal) + '</b>kcal' + dp100Delta(v.kcal, PER100_AVG.kcal) + '</span>';
  if (v.na !== null) {
    inner += '<span class="sim-p100-sep" aria-hidden="true">·</span>';
    inner += '<span class="sim-p100-i" data-simp100="na"><b>' + num(v.na) + '</b>mg' + dp100Delta(v.na, PER100_AVG.na) + '</span>';
  }
  return '<span class="sim-p100" data-simp100="1">' + inner + '</span>';
}
function simHTML(item) {'''

SIM_OLD = '''function simHTML(item) {'''
SIM_SPAN_OLD = '''          '<span class="sim-brand">' + esc(nm(r.brand)) + ' · ' + esc(t(CAT[r.cat])) + ' · ' + esc(t("spice")) + ' ' + r.taste.heat + '/5</span>' +
        '</span></button>'
'''
SIM_SPAN_NEW = '''          '<span class="sim-brand">' + esc(nm(r.brand)) + ' · ' + esc(t(CAT[r.cat])) + ' · ' + esc(t("spice")) + ' ' + r.taste.heat + '/5</span>' +
          simP100HTML(r) +
        '</span></button>'
'''

CSS_ANCHOR = '''.sim-delta{display:flex;flex-wrap:wrap;gap:4px;margin-top:3px}'''
CSS_NEW = CSS_ANCHOR + '''
/* v57: 상세 시트 추천 카드 100g당 지표 칩 */
.sim-p100{display:flex;flex-wrap:wrap;align-items:center;gap:2px 5px;margin-top:3px;padding:3px 6px;border-radius:8px;background:#F3F7FC;border:1px solid #D9E4F2;font-size:9.5px;font-weight:800;color:var(--ink2);line-height:1.25;min-width:0;max-width:100%}
.sim-p100-t{font-size:8.5px;font-weight:900;color:#1D4E89;white-space:nowrap}
.sim-p100-i{display:inline-flex;align-items:center;gap:1px;white-space:nowrap;font-variant-numeric:tabular-nums}
.sim-p100-i b{font-size:11px;font-weight:900;color:var(--ink,#1B1B1F);letter-spacing:-.02em}
.sim-p100-i .dp100-d{margin-left:2px;font-size:7.5px}
.sim-p100-sep{color:#B7C6D9}
@media (max-width:360px){.sim-p100{gap:2px 4px;padding:2px 5px;font-size:9px}.sim-p100-i b{font-size:10.5px}}'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 15종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v57 기능 — 750종 돌파 배지 + 추천 카드 100g당 지표 칩
    app = rep(app, BADGE_OLD, BADGE_NEW)
    app = rep(app, SIM_OLD, SIM_FN)
    app = rep(app, SIM_SPAN_OLD, SIM_SPAN_NEW)

    # 4) 버전
    app = rep(app, '  foot:["Ramen Dex · v56","Ramen Dex · v56"],', '  foot:["Ramen Dex · v57","Ramen Dex · v57"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".sim-p100{" not in css:
        css = rep(css, CSS_ANCHOR, CSS_NEW)
        io.open(css_path, "w", encoding="utf-8").write(css)
    print("styles.css updated")

    # 6) i18n.js — 이름·브랜드·UI·배지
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
    if uadd:
        anchor3 = "    // __MORE_UI__\n"
        at3 = i18n.index(anchor3)
        i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    i18n = rep(i18n, BADGE_I18N_OLD, BADGE_I18N_NEW)

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=56")
    if n_v < 4:
        raise SystemExit("index.html ?v=56 count %d" % n_v)
    html = html.replace("?v=56", "?v=57")
    html = rep(html, '<span id="footNote">Ramen Dex · v56</span>', '<span id="footNote">Ramen Dex · v57</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=57 count", html.count("?v=57"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 741 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 740종 시드 (v56: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 755종 시드 (v57: 신규 15종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
