# -*- coding: utf-8 -*-
"""v36: 신규 50종(국내 30 + 해외 20) 추가, 국가 코드·국기·국가 필터, 7개국어 동기화, 버전/시드.

실행: ramen-web/ 에서 `python3 tools/v36/add_items.py`
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v36 import ITEMS, NAMES, BRANDS, COUNTRIES, COUNTRY_ORDER, COUNTRY_IDS, UI  # noqa: E402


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
        raise SystemExit("REPLACE NOT FOUND:\n" + old[:240])
    return text.replace(old, new, count)


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 50종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 국가 코드 지도 + 헬퍼 (IMPORT_IDS 블록 대체)
    ids_js = ",\n".join('  %s: %s' % (json.dumps(k), json.dumps(v)) for k, v in COUNTRY_IDS.items())
    nations_js = ", ".join('{code:%s, flag:%s}' % (json.dumps(c), json.dumps({
        "KR": "🇰🇷", "JP": "🇯🇵", "CN": "🇨🇳", "HK": "🇭🇰", "TW": "🇹🇼", "TH": "🇹🇭",
        "ID": "🇮🇩", "VN": "🇻🇳", "MY": "🇲🇾", "SG": "🇸🇬", "IN": "🇮🇳"}[c])) for c in COUNTRY_ORDER)
    old_import = '''/* ---------- 원산 필터 (v32) ----------
   국내 제조와 수입·해외 제품을 갈라 본다. 수입 목록은 제조사를 확인해
   고정한 id 묶음만 쓰고, 나머지는 모두 국내 제조로 본다. */
const IMPORT_IDS = new Set([
  "yaeju-omachi-beef-cup", "yaeju-omachi-pork-cup",
  "tanghwakungfu-mala-ramen", "tanghwakungfu-mala-bokkeum",
  "isdg-junghwabang-malat",
  "indomie-migoreng", "nissin-cupnoodle-seafood", "mama-cup-shrimp-tomyum",
  "maruchan-mochi-udon", "doll-chomyeonwang-chili", "doll-chomyeonwang-oyster",
  "nissin-cupnoodle-seafood-curry", "nissin-donbei-tempura-udon",
  "haidilao-majiangfen", "mama-shrimp-creamy-tomyum"
]);
function isImport(item) {
  return !!(item && IMPORT_IDS.has(item.id));
}'''
    new_import = '''/* ---------- 원산 필터 (v32) · 국가 코드 (v36) ----------
   국내 제조와 수입·해외 제품을 갈라 본다. 수입 목록은 제조사를 확인해
   고정한 id 묶음만 쓰고, 나머지는 모두 국내 제조로 본다.
   v36부터는 각 수입 항목에 국가 코드(NATION_IDS)를 붙여 국기·국가 이름·
   국가별 필터를 보여 준다. 새 항목은 데이터의 country 필드를 우선한다. */
const NATION_IDS = {
%s
};
const IMPORT_IDS = new Set(Object.keys(NATION_IDS));
const NATIONS = [
  %s
];
const NATION_NAME_KO = {KR:"한국", JP:"일본", CN:"중국", HK:"홍콩", TW:"대만", TH:"태국", ID:"인도네시아", VN:"베트남", MY:"말레이시아", SG:"싱가포르", IN:"인도"};
function nationOf(item) {
  if (!item) return "KR";
  if (item.country) return item.country;
  return NATION_IDS[item.id] || "KR";
}
function nationFlag(code) {
  const c = NATIONS.filter(x => x.code === code)[0];
  return c ? c.flag : "🏳️";
}
function nationName(code) {
  const c = (I18N && I18N.countries) ? I18N.countries[code] : null;
  if (c) {
    const v = c[store.lang];
    if (typeof v === "string" && v) return v;
    if (typeof c.en === "string" && c.en) return c.en;
  }
  return NATION_NAME_KO[code] || code;
}
function nationLabel(code) {
  return nationFlag(code) + " " + nationName(code);
}
function isImport(item) {
  return !!(item && IMPORT_IDS.has(item.id));
}''' % (ids_js, nations_js)
    app = rep(app, old_import, new_import)

    # 3) el 캐시
    app = rep(app,
              '  el.originChips = $("#originChips"); el.originLbl = $("#originLbl");\n',
              '  el.originChips = $("#originChips"); el.originLbl = $("#originLbl");\n'
              '  el.countryChips = $("#countryChips"); el.countryLbl = $("#countryLbl");\n')

    # 4) 국가 필터 칩 렌더 + 호출
    app = rep(app,
              '  if (el.originLbl) el.originLbl.textContent = t("originLbl");\n'
              '  if (el.originChips.setAttribute) el.originChips.setAttribute("aria-label", t("originLbl"));\n'
              '}\n',
              '  if (el.originLbl) el.originLbl.textContent = t("originLbl");\n'
              '  if (el.originChips.setAttribute) el.originChips.setAttribute("aria-label", t("originLbl"));\n'
              '}\n'
              '/* ---------- 국가 필터 (v36) ----------\n'
              '   라면이 속한 나라(브랜드·제조국)로 묶어 본다. 칩에는 국기와\n'
              '   그 나라 이름(7개국어)을 붙이고, 도감에 있는 나라만 보여 준다. */\n'
              'function nationCounts() {\n'
              '  const m = {};\n'
              '  RAMEN.forEach(r => { const c = nationOf(r); m[c] = (m[c] || 0) + 1; });\n'
              '  return m;\n'
              '}\n'
              'function renderCountryChips() {\n'
              '  if (!el.countryChips) return;\n'
              '  const counts = nationCounts();\n'
              '  const items = [{code:"all", key:"all", n:RAMEN.length}].concat(\n'
              '    NATIONS.filter(c => counts[c.code]).map(c => ({code:c.code, n:counts[c.code]})));\n'
              '  el.countryChips.innerHTML = items.map(f =>\n'
              '    \'<button class="chip brand-chip country-chip\' + (ui.country === f.code ? " on" : "") + \'" type="button" data-country="\' + f.code +\n'
              '    \'" aria-pressed="\' + (ui.country === f.code) + \'">\' + esc(f.code === "all" ? t("all") : nationLabel(f.code)) +\n'
              '    \'<span class="chip-n">\' + f.n + \'</span></button>\'\n'
              '  ).join("");\n'
              '  if (el.countryLbl) el.countryLbl.textContent = t("countryLbl");\n'
              '  if (el.countryChips.setAttribute) el.countryChips.setAttribute("aria-label", t("countryLbl"));\n'
              '}\n')
    app = rep(app,
              '  renderFreshChips();\n  renderOriginChips();\n  renderNaChips();\n',
              '  renderFreshChips();\n  renderOriginChips();\n  renderCountryChips();\n  renderNaChips();\n')

    # 5) ui 상태·필터 초기화·개수·목록 조건
    app = rep(app,
              'fresh:"all", origin:"all", sodium:"all", sort:"default"',
              'fresh:"all", origin:"all", country:"all", sodium:"all", sort:"default"')
    app = rep(app,
              '  if (ui.origin !== "all") n++;\n  if (ui.sodium !== "all") n++;\n',
              '  if (ui.origin !== "all") n++;\n  if (ui.country !== "all") n++;\n  if (ui.sodium !== "all") n++;\n')
    app = rep(app,
              'ui.fresh = "all"; ui.origin = "all"; ui.sodium = "all"; ui.sort = "default";',
              'ui.fresh = "all"; ui.origin = "all"; ui.country = "all"; ui.sodium = "all"; ui.sort = "default";')
    app = rep(app,
              '    && (ui.origin === "all" || (ui.origin === "import" ? isImport(r) : !isImport(r)))\n',
              '    && (ui.origin === "all" || (ui.origin === "import" ? isImport(r) : !isImport(r)))\n'
              '    && (ui.country === "all" || nationOf(r) === ui.country)\n')
    app = rep(app,
              '        r.desc.ko, r.desc.en, r.desc[store.lang] || ""]\n',
              '        r.desc.ko, r.desc.en, r.desc[store.lang] || "", nationName(nationOf(r)), nationFlag(nationOf(r))]\n')

    # 6) 카드·상세 시트 국가 배지
    app = rep(app,
              '        \'<span class="card-art">\' + posterHTML(item, {cls:"card-poster"}) +\n',
              '        \'<span class="card-art">\' + posterHTML(item, {cls:"card-poster"}) +\n'
              '          \'<span class="card-country">\' + esc(nationLabel(nationOf(item))) + \'</span>\' +\n')
    app = rep(app,
              '          (item.releasedAt ? \'<span class="tag tag-date">\' + esc(t("releasedOn").replace("{d}", fmtReleased(item.releasedAt))) + \'</span>\' : \'\') +\n',
              '          (item.releasedAt ? \'<span class="tag tag-date">\' + esc(t("releasedOn").replace("{d}", fmtReleased(item.releasedAt))) + \'</span>\' : \'\') +\n'
              '          \'<span class="tag tag-country">\' + esc(nationLabel(nationOf(item))) + \'</span>\' +\n')

    # 7) 이벤트: 국가 칩
    app = rep(app,
              '    const originChip = e.target.closest("[data-origin]");\n',
              '    const countryChip = e.target.closest("[data-country]");\n'
              '    if (countryChip) {\n'
              '      ui.country = countryChip.dataset.country;\n'
              '      renderCountryChips();\n'
              '      renderList();\n'
              '      return;\n'
              '    }\n\n'
              '    const originChip = e.target.closest("[data-origin]");\n')

    # 8) S 사전: 국가 라벨 + 버전·배지
    app = rep(app,
              '  originImport:["수입·해외","Imported"],\n',
              '  originImport:["수입·해외","Imported"],\n'
              '  countryLbl:["국가","Country"],\n'
              '  countryAllNote:["국가별로 라면 보기","See ramen by country"],\n')
    app = rep(app, '  foot:["Ramen Dex · v35","Ramen Dex · v35"],\n', '  foot:["Ramen Dex · v36","Ramen Dex · v36"],\n')
    app = rep(app, '  distBadge:["450종 돌파","Past 450"],\n', '  distBadge:["500종 돌파","Past 500"],\n')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count("    id:\""))

    # 9) i18n.js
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
    anchor2 = '\n    "홈플러스": {zh:"Homeplus"'
    at2 = i18n.index(anchor2)
    i18n = i18n[:at2] + "\n" + ",\n".join(badd) + "," + i18n[at2:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    old_badge = '    distBadge:  {zh:"突破450种", ja:"450種突破", th:"เกิน 450 ชนิด", vi:"Vượt 450 loại", es:"Más de 450"},'
    new_badge = '    distBadge:  {zh:"突破500种", ja:"500種突破", th:"เกิน 500 ชนิด", vi:"Vượt 500 loại", es:"Más de 500"},'
    if old_badge not in i18n:
        raise SystemExit("distBadge not found")
    i18n = i18n.replace(old_badge, new_badge, 1)

    crows = []
    for code in COUNTRY_ORDER:
        c = COUNTRIES[code]
        crows.append('    %s: {ko:"%s", en:"%s", zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (
            code, c["ko"], c["en"], c["zh"], c["ja"], c["th"], c["vi"], c["es"]))
    end = i18n.rstrip().rfind("};")
    i18n = i18n[:end] + "  ,countries: {\n" + ",\n".join(crows) + "\n  }\n" + i18n[end:]
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 10) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    origin_row = ('    <div class="brandrow">\n'
                  '      <span class="brandrow-lbl" id="originLbl">원산</span>\n'
                  '      <div class="chips brand-chips" id="originChips" role="group" aria-label="Origin filter"></div>\n'
                  '    </div>\n')
    country_row = ('\n    <div class="brandrow">\n'
                   '      <span class="brandrow-lbl" id="countryLbl">국가</span>\n'
                   '      <div class="chips brand-chips" id="countryChips" role="group" aria-label="Country filter"></div>\n'
                   '    </div>\n')
    if 'id="countryChips"' not in html:
        html = rep(html, origin_row, origin_row + country_row)
    for a, b in [("styles.css?v=35", "styles.css?v=36"), ("config.js?v=35", "config.js?v=36"),
                 ("i18n.js?v=35", "i18n.js?v=36"), ("app.js?v=35", "app.js?v=36"),
                 ('<span id="footNote">Ramen Dex · v35</span>', '<span id="footNote">Ramen Dex · v36</span>'),
                 ('<span class="dist-badge" id="distBadge">450종 돌파</span>', '<span class="dist-badge" id="distBadge">500종 돌파</span>')]:
        html = rep(html, a, b)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated")

    # 11) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".card-country" not in css:
        css += ("\n/* v36: 국가 배지·국가 필터 */\n"
                ".card-art{position:relative}\n"
                ".card-country{position:absolute;left:8px;top:8px;z-index:2;padding:3px 8px;border-radius:999px;background:rgba(255,255,255,.92);"
                "box-shadow:0 1px 4px rgba(0,0,0,.12);font-size:11px;font-weight:700;line-height:1.3;color:#1f2328;pointer-events:none}\n"
                ".tag-country{background:#eef3ff;color:#1d3f8f;font-weight:700}\n"
                ".country-chip .chip-n{opacity:.7}\n")
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 12) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 455 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 454종 시드 (v35: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 504종 시드 (v36: 신규 50종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
