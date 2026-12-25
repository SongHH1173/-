# -*- coding: utf-8 -*-
"""v48: 신규 12종(국내 2 + 일본 5 + 해외 5) 추가, 100g당 지표 정렬(칼로리·나트륨 낮은 순) 7개국어,
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v48/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v48 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


P100_SORT_FN = r'''
/* ---------- v48: 100g당 지표 정렬 칩 ----------
   정렬을 '100g당 칼로리/나트륨 낮은 순'으로 고르면 카드에 100g당 수치를 칩으로 보여 준다. */
function p100SortFlag(item) {
  if (ui.sort !== "p100kcal" && ui.sort !== "p100na") return "";
  const v = per100Of(item);
  if (!v) return "";
  if (ui.sort === "p100kcal") return '<span class="p100-flag">' + num(v.kcal) + ' kcal / 100 g</span>';
  if (v.na === null) return "";
  return '<span class="p100-flag">' + num(v.na) + ' mg / 100 g</span>';
}
'''

SORTS_OLD = '''  {id:"sodium", key:"sortSodium"},
  {id:"newest", key:"sortNewest"},'''
SORTS_NEW = '''  {id:"sodium", key:"sortSodium"},
  {id:"p100kcal", key:"sortP100Kcal"},
  {id:"p100na", key:"sortP100Na"},
  {id:"newest", key:"sortNewest"},'''

SORTLIST_OLD = '''      if (va === null && vb === null) return avgOf(b) - avgOf(a);
      if (va === null) return 1;
      if (vb === null) return -1;
      return (va - vb) || (avgOf(b) - avgOf(a));
    });
  }
  return list;
}'''
SORTLIST_NEW = '''      if (va === null && vb === null) return avgOf(b) - avgOf(a);
      if (va === null) return 1;
      if (vb === null) return -1;
      return (va - vb) || (avgOf(b) - avgOf(a));
    });
  }
  /* v48: 100g당 칼로리·나트륨 낮은 순 (중량·열량 확인 항목만, 미확인은 뒤로) */
  if (ui.sort === "p100kcal" || ui.sort === "p100na") {
    const key = ui.sort === "p100kcal" ? "kcal" : "na";
    return list.slice().sort((a, b) => {
      const pa = per100Of(a), pb = per100Of(b);
      const va = pa ? pa[key] : null, vb = pb ? pb[key] : null;
      if (va === null && vb === null) return avgOf(b) - avgOf(a);
      if (va === null) return 1;
      if (vb === null) return -1;
      return (va - vb) || (avgOf(b) - avgOf(a));
    });
  }
  return list;
}'''

CARD_OLD = '''            (r5 ? '<span class="t5-flag">' + esc(t("t5RankFlag").replace("{n}", r5).replace("{p}", "+" + T5W[r5 - 1])) + '</span>' : '') +
            (isEaten(item.id) ? '<span class="eat-flag">✓ ' + esc(t("eatenBadge")) + '</span>' : '') +'''
CARD_NEW = '''            (r5 ? '<span class="t5-flag">' + esc(t("t5RankFlag").replace("{n}", r5).replace("{p}", "+" + T5W[r5 - 1])) + '</span>' : '') +
            p100SortFlag(item) +
            (isEaten(item.id) ? '<span class="eat-flag">✓ ' + esc(t("eatenBadge")) + '</span>' : '') +'''

S_OLD = '''  sortSodium:["나트륨 낮은 순","Least sodium"],
  sortNewest:["출시 최신순","Newest first"],'''
S_NEW = '''  sortSodium:["나트륨 낮은 순","Least sodium"],
  /* v48: 100g당 지표 정렬 */
  sortP100Kcal:["100g당 칼로리 낮은 순","Fewest kcal per 100 g"],
  sortP100Na:["100g당 나트륨 낮은 순","Least sodium per 100 g"],
  sortNewest:["출시 최신순","Newest first"],'''

CUR_OLD = '''  "mama-cup-creamy-tom-yum-kung":"THB", "unipresident-laiyike-shrimp-fishcake":"TWD"
};'''
CUR_NEW = '''  "mama-cup-creamy-tom-yum-kung":"THB", "unipresident-laiyike-shrimp-fishcake":"TWD",
  /* v48 신규 12종 중 해외·일본 항목의 현지 통화 가격 */
  "myojo-charumera-shotens-taidashi-shoyu":"JPY", "nissin-donbei-kitsune-soba":"JPY",
  "acecook-hachiya-asahikawa-shoyu-oomori":"JPY", "nissin-u-f-o-black-garimayo-ikasu":"JPY",
  "nissin-black-donbei-seabura-shoyu-udon":"JPY",
  "maruchan-instant-lunch-flamin-hot-chicken-us":"USD", "nissin-cupnoodles-kansas-city-bbq-us":"USD",
  "maruchan-saucy-noods-spicy-creamy-chicken-us":"USD",
  "mama-ok-rose-high-protein-th":"THB", "mama-dried-squid-soup-th":"THB"
};'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 맵에 신규 해외·일본 항목 추가
    app = rep(app, CUR_OLD, CUR_NEW)

    # 3) v48: 100g당 지표 정렬
    app = rep(app, SORTS_OLD, SORTS_NEW)
    app = rep(app, SORTLIST_OLD, SORTLIST_NEW)
    app = rep(app, "function cupCookText(item) {", P100_SORT_FN + "function cupCookText(item) {")
    app = rep(app, CARD_OLD, CARD_NEW)

    # 4) S 사전 + 버전
    app = rep(app, S_OLD, S_NEW)
    app = rep(app, '  foot:["Ramen Dex · v47","Ramen Dex · v47"],', '  foot:["Ramen Dex · v48","Ramen Dex · v48"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 5) i18n.js — 이름·UI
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

    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 6) styles.css — 100g당 정렬 칩
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    css += ("\n/* v48: 100g당 지표 정렬 시 카드 수치 칩 */\n"
            ".p100-flag{display:inline-flex;align-items:center;font-size:9.5px;font-weight:800;color:#1D4E89;"
            "background:#E8F0FA;border-radius:5px;padding:1.5px 5px;letter-spacing:.1px;white-space:nowrap}\n")
    io.open(css_path, "w", encoding="utf-8").write(css)

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=47")
    if n_v < 4:
        raise SystemExit("index.html ?v=47 count %d" % n_v)
    html = html.replace("?v=47", "?v=48")
    html = rep(html, '<span id="footNote">Ramen Dex · v47</span>', '<span id="footNote">Ramen Dex · v48</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=48 count", html.count("?v=48"))

    # 8) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 628 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 627종 시드 (v47: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 639종 시드 (v48: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
