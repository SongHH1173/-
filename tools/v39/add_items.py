# -*- coding: utf-8 -*-
"""v39: 신규 16종(국내 6 + 해외 10) 추가, 판매처 배지·근처 판매처 지도 버튼(7개국어),
기존 항목 보강(장인라면 소컵·삼계탕라면 재확인·순라면 CU 가격), 버전/시드.

실행: ramen-web/ 에서 `python3 tools/v39/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v39 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


SELLER_FUNCS = (
    '/* ---------- v39: 주요 판매처 배지 · 근처 판매처 지도 연결 ----------\n'
    '   설명·포인트·제조사·포스터 출처에서 확인되는 판매처를 배지로 보여 주고,\n'
    '   대표 판매처 기준으로 근처 매장 지도를 연다(한국어 = 네이버지도, 그 외 = Google Maps).\n'
    '   실시간 재고 API가 아니라 주요 판매처 기준 검색임을 안내 문구로 밝힌다. */\n'
    'const SELLER_DEFS = [\n'
    '  {id:"cu", key:"sellerCu", re:/(^|[^A-Za-z])CU([^A-Za-z]|$)|씨유|HEYROO|헤이루/},\n'
    '  {id:"gs25", key:"sellerGs25", re:/GS25|유어스|오모리|공간춘|공화춘/},\n'
    '  {id:"seven", key:"sellerSeven", re:/세븐일레븐|세븐셀렉트|시경\\s*픽|시경픽|7-Select|7-Eleven/i},\n'
    '  {id:"emart24", key:"sellerEmart24", re:/이마트24|아임e|Emart24/i},\n'
    '  {id:"emart", key:"sellerEmart", re:/이마트(?!24)|노브랜드|에브리데이/},\n'
    '  {id:"lotte", key:"sellerLotte", re:/롯데마트|요리하다/},\n'
    '  {id:"homeplus", key:"sellerHomeplus", re:/홈플러스|심플러스/}\n'
    '];\n'
    'const SELLER_MAP = {\n'
    '  cu:{ko:"CU 편의점", en:"CU convenience store"},\n'
    '  gs25:{ko:"GS25 편의점", en:"GS25 convenience store"},\n'
    '  seven:{ko:"세븐일레븐 편의점", en:"7-Eleven convenience store"},\n'
    '  emart24:{ko:"이마트24", en:"Emart24 convenience store"},\n'
    '  emart:{ko:"이마트", en:"E-Mart supermarket"},\n'
    '  lotte:{ko:"롯데마트", en:"Lotte Mart supermarket"},\n'
    '  homeplus:{ko:"홈플러스", en:"Homeplus supermarket"},\n'
    '  mart:{ko:"대형마트", en:"supermarket"}\n'
    '};\n'
    'function sellerList(item) {\n'
    '  if (!item) return [];\n'
    '  const hay = [item.brand && item.brand.ko, item.brand && item.brand.en, item.name && item.name.ko,\n'
    '    item.desc && item.desc.ko, (item.points && item.points.ko || []).join(" "), item.posterFrom || ""].join(" ");\n'
    '  const out = [];\n'
    '  SELLER_DEFS.forEach(s => { if (s.re.test(hay)) out.push(s); });\n'
    '  if (!out.length) out.push({id:"mart", key:"sellerMart"});\n'
    '  return out;\n'
    '}\n'
    'function sellerMapURL(id) {\n'
    '  const m = SELLER_MAP[id] || SELLER_MAP.mart;\n'
    '  const qs = isKO() ? m.ko : (m.en + " near me");\n'
    '  return isKO() ? ("https://map.naver.com/p/search/" + encodeURIComponent(qs))\n'
    '    : ("https://www.google.com/maps/search/" + encodeURIComponent(qs));\n'
    '}\n'
    'function sellerHTML(item) {\n'
    '  const list = sellerList(item);\n'
    '  if (!list.length) return "";\n'
    '  const primary = list.slice().sort((a, b) => (a.id === "mart" ? 1 : 0) - (b.id === "mart" ? 1 : 0))[0];\n'
    '  const MAPICON = \'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.1 7-11.2A7 7 0 0 0 5 9.8C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.8" r="2.5"/></svg>\';\n'
    '  return \'<div class="seller-wrap" data-seller-box data-seller-primary="\' + esc(primary.id) + \'">\' +\n'
    '    \'<div class="seller-badges">\' + list.map(s => \'<span class="seller-badge" data-seller="\' + esc(s.id) + \'">\' + esc(t(s.key)) + \'</span>\').join("") + \'</div>\' +\n'
    '    \'<a class="seller-map" href="\' + esc(sellerMapURL(primary.id)) + \'" target="_blank" rel="noopener noreferrer" data-seller-map="\' + esc(primary.id) + \'">\' + MAPICON + \'<span>\' + esc(t("sellerMap")) + \'</span><span class="seller-arrow" aria-hidden="true">↗</span></a>\' +\n'
    '    \'<p class="seller-note">\' + esc(t("sellerNote")) + \'</p></div>\';\n'
    '}\n'
    'function renderSheet(keepDraft) {\n'
)


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 16종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 수입 분류: country/nationOf 기준으로 (v37 해외 7종 누락 보정 + v39 해외 10종 포함)
    app = rep(app,
              'function isImport(item) {\n  return !!(item && IMPORT_IDS.has(item.id));\n}',
              'function isImport(item) {\n  return !!(item && nationOf(item) !== "KR");\n}')

    # 3) S 사전: 판매처 UI 문구 + 버전
    app = rep(app,
              '  suggHead:["추천 검색어","Suggestions"]\n});',
              '  suggHead:["추천 검색어","Suggestions"],\n'
              '  /* v39: 주요 판매처 배지 · 근처 판매처 지도 */\n'
              '  sellerTitle:["주요 판매처","Where to buy"],\n'
              '  sellerNote:["주요 판매처 기준 지도 검색이에요. 실시간 재고와 다를 수 있어요.","Map search based on main retailers — live stock may differ."],\n'
              '  sellerMap:["근처 판매처 지도 보기","Open nearby stores map"],\n'
              '  sellerCu:["CU","CU"],\n'
              '  sellerGs25:["GS25","GS25"],\n'
              '  sellerSeven:["세븐일레븐","7-Eleven"],\n'
              '  sellerEmart24:["이마트24","Emart24"],\n'
              '  sellerEmart:["이마트","E-Mart"],\n'
              '  sellerLotte:["롯데마트","Lotte Mart"],\n'
              '  sellerHomeplus:["홈플러스","Homeplus"],\n'
              '  sellerMart:["대형마트·온라인","Hypermarkets & online"]\n});')
    app = rep(app, '  foot:["Ramen Dex · v38","Ramen Dex · v38"],', '  foot:["Ramen Dex · v39","Ramen Dex · v39"],')

    # 4) 판매처 함수 (renderSheet 앞)
    app = rep(app, 'function renderSheet(keepDraft) {\n', SELLER_FUNCS)

    # 5) 상세 시트: 가격·1일 기준치 아래에 판매처 배지 + 지도 버튼
    app = rep(app,
              "      dailyRefHTML(item) +\n",
              "      dailyRefHTML(item) +\n"
              "      '<h3 class=\"sec-t\">' + t(\"sellerTitle\") + '</h3>' +\n"
              "      sellerHTML(item) +\n")

    # 6) 기존 항목 보강: 더미식 장인라면 소컵 2종(CU 2,400원·71g·235/240kcal·2026-11)
    app = rep(app,
              '    price:{cup:1700},\n'
              '    desc:{ko:"장인라면 담백한맛의 소컵. 고추를 빼고 맑은 닭 육수만 남긴 구성이라, 매운맛 없이 프리미엄 라면을 먹고 싶을 때 쓴다.",\n'
              '          en:"The light Jangin Ramyun in a small cup: no chili, just clear chicken broth — a premium bowl with zero heat."},\n'
              '    points:{\n'
              '      ko:["매운맛이 전혀 없다","닭 육수라 국물이 맑고 깔끔하다","심심하다고 느낄 수 있다"],\n'
              '      en:["No heat whatsoever","Clear, clean chicken broth","May read as plain"]},\n',
              '    price:{cup:2400},\n'
              '    releasedAt:"2026-11",\n'
              '    desc:{ko:"장인라면 담백한맛을 71g 소컵으로 줄인 제품. 고추를 빼고 20시간 우려낸 맑은 닭 육수와 바람에 말린 면발을 그대로 담았다. 2026년 11월 초 출시, 71g 235kcal. CU 2,400원(2+1 행사 시 개당 약 1,600원). 나트륨은 확인되지 않았다.",\n'
              '          en:"The light Jangin Ramyun cut down to a 71 g small cup: no chili, the same clear 20-hour chicken broth and air-dried noodles. Launched in early November 2026. 71 g, 235 kcal; sodium not confirmed. ₩2,400 at CU (about ₩1,600 each on a 2+1 deal)."},\n'
              '    points:{\n'
              '      ko:["기존 106g보다 33% 줄인 71g 소컵","20시간 우린 맑은 닭 육수, 71g 235kcal","CU 2,400원, 2026년 11월 초 출시"],\n'
              '      en:["71 g small cup — 33% lighter than the 106 g cup","Clear 20-hour chicken broth; 71 g, 235 kcal","₩2,400 at CU; out early November 2026"]},\n')
    app = rep(app,
              '    price:{cup:1700},\n'
              '    desc:{ko:"더미식 장인라면 얼큰한맛을 소컵으로 옮긴 제품. 봉지의 닭 육수와 고추 국물을 그대로 담고 양만 줄여, 프리미엄 라면을 한 끼 가볍게 먹을 수 있게 했다.",\n'
              '          en:"The spicy Jangin Ramyun in a small cup: same chicken-and-chili broth as the bag, just a smaller portion."},\n'
              '    points:{\n'
              '      ko:["닭 육수 국물이 소컵에서도 진하다","양이 적어 가볍게 먹기 좋다","값은 일반 컵라면보다 높다"],\n'
              '      en:["The chicken broth stays deep in the small cup","A light portion","Pricier than a standard cup"]},\n',
              '    price:{cup:2400},\n'
              '    releasedAt:"2026-11",\n'
              '    desc:{ko:"더미식 장인라면 얼큰한맛을 71g 소컵으로 옮긴 제품. 기존 106g 큰컵의 20시간 닭 육수와 고추 국물을 그대로 담고 양만 줄였다. 2026년 11월 초 출시, 71g 240kcal. CU 2,400원(2+1 행사 시 개당 약 1,600원). 나트륨은 확인되지 않았다.",\n'
              '          en:"The spicy Jangin Ramyun in a 71 g small cup: the same 20-hour chicken broth and chili heat as the 106 g cup, in a smaller portion. Launched in early November 2026. 71 g, 240 kcal; sodium not confirmed. ₩2,400 at CU (about ₩1,600 each on a 2+1 deal)."},\n'
              '    points:{\n'
              '      ko:["기존 106g보다 33% 줄인 71g 소컵","진한 닭 육수와 고추 국물, 71g 240kcal","CU 2,400원, 2026년 11월 초 출시"],\n'
              '      en:["71 g small cup — 33% lighter than the 106 g cup","Deep chicken-and-chili broth; 71 g, 240 kcal","₩2,400 at CU; out early November 2026"]},\n')

    # 7) 농심 삼계탕라면: 2026-12-21 재확인까지 영양정보 미공개
    app = rep(app, '2026년 12월 20일까지 열량·나트륨은 공개되지 않았다', '2026년 12월 21일까지 열량·나트륨은 공개되지 않았다')
    app = rep(app, 'calories and sodium were still unpublished as of 20 December 2026', 'calories and sodium were still unpublished as of 21 December 2026')

    # 8) 순라면: CU 판매가 1,600원 확인(2026-12-19)
    app = rep(app,
              '4입 5,300원(봉당 1,325원).",\n          en:"A vegan ramyun with no meat, seafood or dairy: a vegetable broth at the centre, known first through vegan shelves in the US and Europe before reaching Korea. Hot-air-dried noodle, 100 g, 370 kcal, 1,790 mg sodium. ₩5,300 for four packs (₩1,325 each)."},\n    points:{\n      ko:["동물성 원료 없이 만든 비건 라면","야채 육수라 국물이 담백하고 맵기가 낮다","고기 국물을 기대하면 심심하게 느껴진다"],',
              '4입 5,300원(봉당 1,325원). 2026년 12월 19일 기준 CU 매장 판매가 1,600원.",\n          en:"A vegan ramyun with no meat, seafood or dairy: a vegetable broth at the centre, known first through vegan shelves in the US and Europe before reaching Korea. Hot-air-dried noodle, 100 g, 370 kcal, 1,790 mg sodium. ₩5,300 for four packs (₩1,325 each); ₩1,600 at CU as of 19 December 2026."},\n    points:{\n      ko:["동물성 원료 없이 만든 비건 라면","야채 육수라 국물이 담백하고 맵기가 낮다","고기 국물을 기대하면 심심하게 느껴진다","CU 1,600원(2026-12-19 기준)"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 9) i18n.js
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

    # 10) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    for a, b in [("styles.css?v=38", "styles.css?v=39"), ("config.js?v=38", "config.js?v=39"),
                 ("i18n.js?v=38", "i18n.js?v=39"), ("app.js?v=38", "app.js?v=39"),
                 ('<span id="footNote">Ramen Dex · v38</span>', '<span id="footNote">Ramen Dex · v39</span>')]:
        html = rep(html, a, b)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated")

    # 11) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".seller-wrap{" not in css:
        css += ("\n/* v39: 주요 판매처 배지 · 근처 판매처 지도 연결 */\n"
                ".seller-wrap{background:#F7FAFF;border:1px solid #DCE7F8;border-radius:13px;padding:10px 11px 9px;margin:0 0 4px}\n"
                ".seller-badges{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 8px}\n"
                ".seller-badge{display:inline-flex;align-items:center;font-size:10.5px;font-weight:900;letter-spacing:-.1px;"
                "color:#1D3F8F;background:#fff;border:1px solid #C9DAF4;border-radius:999px;padding:3.5px 9px;line-height:1.3}\n"
                ".seller-map{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;box-sizing:border-box;"
                "text-decoration:none;background:#2563C9;color:#fff;font-size:12px;font-weight:900;border-radius:10px;"
                "padding:9px 11px;line-height:1.3}\n"
                ".seller-map:hover,.seller-map:focus-visible{background:#1C4FA8;outline:none}\n"
                ".seller-map svg{width:14px;height:14px;flex:none}\n"
                ".seller-arrow{font-size:12px;font-weight:900;opacity:.9}\n"
                ".seller-note{margin:6px 2px 0;font-size:9.5px;font-weight:700;line-height:1.45;color:#6B7B95;word-break:keep-all}\n")
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 12) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 518 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]

    # 기존 항목 update
    upd = []
    for it in ITEMS:
        pass
    dambak_desc_ko = "장인라면 담백한맛을 71g 소컵으로 줄인 제품. 고추를 빼고 20시간 우려낸 맑은 닭 육수와 바람에 말린 면발을 그대로 담았다. 2026년 11월 초 출시, 71g 235kcal. CU 2,400원(2+1 행사 시 개당 약 1,600원). 나트륨은 확인되지 않았다."
    dambak_desc_en = "The light Jangin Ramyun cut down to a 71 g small cup: no chili, the same clear 20-hour chicken broth and air-dried noodles. Launched in early November 2026. 71 g, 235 kcal; sodium not confirmed. ₩2,400 at CU (about ₩1,600 each on a 2+1 deal)."
    dambak_pts = {"ko": ["기존 106g보다 33% 줄인 71g 소컵", "20시간 우린 맑은 닭 육수, 71g 235kcal", "CU 2,400원, 2026년 11월 초 출시"],
                  "en": ["71 g small cup — 33% lighter than the 106 g cup", "Clear 20-hour chicken broth; 71 g, 235 kcal", "₩2,400 at CU; out early November 2026"]}
    upd.append("update public.ramen_items set price = '%s'::jsonb, released_at = %s, desc_ko = %s, desc_en = %s, points = %s::jsonb where id = %s;" % (
        json.dumps({"cup": 2400}), q("2026-11"), q(dambak_desc_ko), q(dambak_desc_en), q(json.dumps(dambak_pts, ensure_ascii=False)), q("mishi-dambak-cup")))
    eolkeun_desc_ko = "더미식 장인라면 얼큰한맛을 71g 소컵으로 옮긴 제품. 기존 106g 큰컵의 20시간 닭 육수와 고추 국물을 그대로 담고 양만 줄였다. 2026년 11월 초 출시, 71g 240kcal. CU 2,400원(2+1 행사 시 개당 약 1,600원). 나트륨은 확인되지 않았다."
    eolkeun_desc_en = "The spicy Jangin Ramyun in a 71 g small cup: the same 20-hour chicken broth and chili heat as the 106 g cup, in a smaller portion. Launched in early November 2026. 71 g, 240 kcal; sodium not confirmed. ₩2,400 at CU (about ₩1,600 each on a 2+1 deal)."
    eolkeun_pts = {"ko": ["기존 106g보다 33% 줄인 71g 소컵", "진한 닭 육수와 고추 국물, 71g 240kcal", "CU 2,400원, 2026년 11월 초 출시"],
                   "en": ["71 g small cup — 33% lighter than the 106 g cup", "Deep chicken-and-chili broth; 71 g, 240 kcal", "₩2,400 at CU; out early November 2026"]}
    upd.append("update public.ramen_items set price = '%s'::jsonb, released_at = %s, desc_ko = %s, desc_en = %s, points = %s::jsonb where id = %s;" % (
        json.dumps({"cup": 2400}), q("2026-11"), q(eolkeun_desc_ko), q(eolkeun_desc_en), q(json.dumps(eolkeun_pts, ensure_ascii=False)), q("mishi-eolkeun-cup")))
    upd.append("update public.ramen_items set desc_ko = replace(desc_ko, '2026년 12월 20일까지', '2026년 12월 21일까지'), desc_en = replace(desc_en, 'as of 20 December 2026', 'as of 21 December 2026') where id = %s;" % q("nongshim-samgyetang"))
    soon_ko = "고기·해물·유제품을 넣지 않고 만든 비건 라면. 야채 육수의 담백한 국물이 중심이고, 미국·유럽 비건 채널에서 먼저 알려진 뒤 국내에도 들어왔다. 열풍건조 건면으로 100g 370kcal·나트륨 1,790mg. 4입 5,300원(봉당 1,325원). 2026년 12월 19일 기준 CU 매장 판매가 1,600원."
    soon_en = "A vegan ramyun with no meat, seafood or dairy: a vegetable broth at the centre, known first through vegan shelves in the US and Europe before reaching Korea. Hot-air-dried noodle, 100 g, 370 kcal, 1,790 mg sodium. ₩5,300 for four packs (₩1,325 each); ₩1,600 at CU as of 19 December 2026."
    soon_pts = {"ko": ["동물성 원료 없이 만든 비건 라면", "야채 육수라 국물이 담백하고 맵기가 낮다", "고기 국물을 기대하면 심심하게 느껴진다", "CU 1,600원(2026-12-19 기준)"],
                "en": ["Vegan, with no animal ingredients", "Light vegetable broth and low heat", "Expect beef broth and it will feel thin"]}
    upd.append("update public.ramen_items set desc_ko = %s, desc_en = %s, points = %s::jsonb where id = %s;" % (
        q(soon_ko), q(soon_en), q(json.dumps(soon_pts, ensure_ascii=False)), q("soon-veggie")))
    at2 = seed.rindex("\ncommit;")
    seed = seed[:at2] + "\n" + "\n".join(upd) + seed[at2:]
    old_h = "기본 517종 시드 (v37: 신규 13종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 533종 시드 (v39: 신규 16종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d updates=%d" % (len(ITEMS), len(upd)))


if __name__ == "__main__":
    main()
