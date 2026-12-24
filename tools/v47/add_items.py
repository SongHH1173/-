# -*- coding: utf-8 -*-
"""v47: 신규 12종(국내 2 + 일본 4 + 해외 6) 추가, 해외 통화별 가격 표시 개선(7개국어),
버전·시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v47/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v47 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


CURRENCY_JS = r'''
/* ---------- v47: 해외 통화별 가격 표시 ----------
   가격 숫자 필드는 원칙적으로 한국 원화만 담지만, 기존에 숫자로 들어 있던
   일본 엔화 등 해외 현지 가격이 '248원'처럼 원화로 보이던 문제를 고친다.
   국가별 통화(엔·달러·루피·페소·바트·위안 등)를 읽어 현지 통화로 표기하고,
   원화 가격대 필터·최저가 정렬·가격 비교·복사 텍스트는 KRW 가격에만 적용한다. */
const CURRENCY_BY_CODE = {
  KRW:{code:"KRW", ko:"원", sym:"\u20A9"},
  JPY:{code:"JPY", ko:"엔", sym:"\u00A5"},
  USD:{code:"USD", ko:"달러", sym:"$"},
  INR:{code:"INR", ko:"루피", sym:"\u20B9"},
  PHP:{code:"PHP", ko:"페소", sym:"\u20B1"},
  SGD:{code:"SGD", ko:"싱가포르 달러", sym:"S$"},
  TWD:{code:"TWD", ko:"타이완 달러", sym:"NT$"},
  MYR:{code:"MYR", ko:"링깃", sym:"RM"},
  IDR:{code:"IDR", ko:"루피아", sym:"Rp "},
  THB:{code:"THB", ko:"바트", sym:"\u0E3F"},
  HKD:{code:"HKD", ko:"홍콩 달러", sym:"HK$"},
  CNY:{code:"CNY", ko:"위안", sym:"CN\u00A5"},
  VND:{code:"VND", ko:"동", sym:"\u20AB"}
};
/* 가격 숫자 필드는 원칙적으로 원화(KRW). v43~v45 일본 항목 17종은 현지 엔화 숫자가
   그대로 들어 있어(설명에 248엔 등으로 표기) 이 맵으로 JPY 를 지정해 준다.
   한국에서 원화로 파는 수입 라면(인도미·마마 등)은 그대로 KRW 로 둔다. */
const PRICE_CUR_BY_ID = {
  "sanyo-kuzefuku-wafu-curry-udon":"JPY", "acecook-fm-peperon-tamago-mazesoba":"JPY",
  "acecook-fm-tantan-mazesoba":"JPY", "seven-onion-gratin-noodle":"JPY",
  "myojo-shinasobaya-kake-shoyu-ramen":"JPY", "myojo-charumera-shoten-taidashi-shoyu":"JPY",
  "acecook-corn-shio-butter":"JPY", "acecook-asari-shoyu-butter":"JPY",
  "seven-premium-sendai-karamiso":"JPY", "myojo-ippei-chan-yakisoba":"JPY",
  "acecook-supercup-tonkotsu":"JPY", "sapporo-misogin-miso-butter-corn":"JPY",
  "myojo-charumera-fugu-shio":"JPY", "acecook-sakebishio-miso":"JPY",
  "maruchan-kogane-tanuki-soba":"JPY", "myojo-bakuabura-haitoku-aburasoba":"JPY",
  "yamadai-sugomen-sugoi-shoyu":"JPY",
  /* v47 신규 해외·일본 10종의 현지 통화 가격 */
  "acecook-wakame-ramen-goma-shoyu":"JPY", "sanyo-cupstar-miso":"JPY",
  "nissin-donbei-tempura-soba-east":"JPY", "sanyo-cupstar-curry-udon":"JPY",
  "nissin-cupnoodles-protein-hot-spicy-chicken-us":"USD", "nissin-cupnoodles-vampire-noodles-us":"USD",
  "indomie-goreng-cabe-ijo":"IDR", "maggi-korean-bbq-chicken-in":"INR",
  "mama-cup-creamy-tom-yum-kung":"THB", "unipresident-laiyike-shrimp-fishcake":"TWD"
};
function currencyOf(item) {
  const code = (item && (item.priceCur || PRICE_CUR_BY_ID[item.id])) || "KRW";
  return CURRENCY_BY_CODE[code] || CURRENCY_BY_CODE.KRW;
}
const isWonItem = item => currencyOf(item).code === "KRW";
/* item 의 국가 통화로 가격 숫자를 적는다. 원화는 기존 money() 그대로. */
function priceText(item, n) {
  if (n === null || n === undefined || n === "" || !isFinite(Number(n))) return "";
  const v = Number(n), c = currencyOf(item);
  if (c.code === "KRW") return money(v);
  const whole = Math.abs(v - Math.round(v)) < 0.005;
  const txt = whole ? num(v) : String(Math.round(v * 100) / 100).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  if (c.code === "JPY" && isKO()) return txt + "엔";
  if (c.code === "VND") return txt + "\u20AB";
  return c.sym + txt;
}
'''

# price helper functions: 원화만 가격대 필터·샘플 최저가에 반영
OLD_PRICE_UNIT = '''function priceUnit(item) {
  /* 카드에 보이는 '최저가'와 같은 값을 쓴다. 그래야 필터 결과가 화면 가격과 어긋나지 않는다. */
  try {'''
NEW_PRICE_UNIT = '''function priceUnit(item) {
  /* 카드에 보이는 '최저가'와 같은 값을 쓴다. 그래야 필터 결과가 화면 가격과 어긋나지 않는다.
     v47: 해외 현지 통화(엔 등) 가격은 원화 가격대 필터에 넣지 않는다. */
  if (!isWonItem(item)) return null;
  try {'''

OLD_OFFERS = '''function offersFor(item, fmt) {
  const base = item.price[fmt];
  if (!base) return [];'''
NEW_OFFERS = '''function offersFor(item, fmt) {
  /* v47: 샘플 최저가·판매처 환산가는 한국 원화 가격이 있는 제품에만 만든다. */
  if (!isWonItem(item)) return [];
  const base = item.price[fmt];
  if (!base) return [];'''

OLD_PRICE_ROWS = '''function priceRows(fmt) {
  return RAMEN.filter(it => !!it.price[fmt])'''
NEW_PRICE_ROWS = '''function priceRows(fmt) {
  return RAMEN.filter(it => isWonItem(it) && !!it.price[fmt])'''

OLD_PRICE_BLOCK = '''function priceBlockHTML(item) {
  const anyPrice = item.formats.some(f => !!item.price[f]);
  const fmtVals = item.formats.map(f => '<span class="cv">' + esc(t(f === "cup" ? "fmtCup" : "fmtBag")) +
    ' <b>' + (item.price[f] ? money(item.price[f]) : esc(t("priceUnknown"))) + '</b></span>').join("");
  let s = '<div class="price-card">';
  s += '<div class="conv"><div><div class="conv-k">' + esc(t("priceConv")) + '</div>' +
    '<div class="conv-fmt">' + fmtVals + '</div></div></div>';
  s += '<div class="rrp">' + INFO + '<p>' + esc(t(anyPrice ? "rrpNote" : "priceUnknownNote")) + '</p></div>';'''
NEW_PRICE_BLOCK = '''function priceBlockHTML(item) {
  const anyPrice = item.formats.some(f => !!item.price[f]);
  const wonPrice = isWonItem(item);
  const fmtVals = item.formats.map(f => '<span class="cv">' + esc(t(f === "cup" ? "fmtCup" : "fmtBag")) +
    ' <b>' + (item.price[f] ? priceText(item, item.price[f]) : esc(t("priceUnknown"))) + '</b></span>').join("");
  let s = '<div class="price-card">';
  s += '<div class="conv"><div><div class="conv-k">' + esc(t(anyPrice && !wonPrice ? "priceLocal" : "priceConv")) + '</div>' +
    '<div class="conv-fmt">' + fmtVals + '</div></div></div>';
  s += '<div class="rrp">' + INFO + '<p>' + esc(t(anyPrice ? (wonPrice ? "rrpNote" : "priceLocalNote") : "priceUnknownNote")) + '</p></div>';'''

OLD_PRICE_BLOCK_TAIL = '''  s += '<p class="price-note">' + esc(t(isKO() ? "priceNote" : "priceNoteGl")) + '</p></div>';
  return s;
}'''
NEW_PRICE_BLOCK_TAIL = '''  if (wonPrice) s += '<p class="price-note">' + esc(t(isKO() ? "priceNote" : "priceNoteGl")) + '</p>';
  s += '</div>';
  return s;
}'''

OLD_CMP = '''function cmpPriceText(it) {
  const p = it.price || {};
  const out = [];
  if (p.bag) out.push(money(p.bag) + "/" + unitShort("bag"));
  if (p.cup) out.push(money(p.cup) + "/" + unitShort("cup"));
  return out.length ? out.join(" · ") : "";
}'''
NEW_CMP = '''function cmpPriceText(it) {
  const p = it.price || {};
  const out = [];
  if (p.bag) out.push(priceText(it, p.bag) + "/" + unitShort("bag"));
  if (p.cup) out.push(priceText(it, p.cup) + "/" + unitShort("cup"));
  return out.length ? out.join(" · ") : "";
}'''

OLD_CMP_COMMON = '''function cmpCommonPrice(a, b) {
  const common = (a.formats || []).filter(f => (b.formats || []).indexOf(f) >= 0);'''
NEW_CMP_COMMON = '''function cmpCommonPrice(a, b) {
  /* v47: 통화가 다른 두 제품의 가격 우열은 매기지 않는다(원화 최저가끼리만 비교). */
  if (!isWonItem(a) || !isWonItem(b)) return null;
  const common = (a.formats || []).filter(f => (b.formats || []).indexOf(f) >= 0);'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 통화 헬퍼 + 가격 함수 보정
    money_line = 'const money = n => (isKO() ? num(n) + "원" : "\\u20A9" + num(n));\n'
    app = rep(app, money_line, money_line + CURRENCY_JS)
    app = rep(app, OLD_PRICE_UNIT, NEW_PRICE_UNIT)
    app = rep(app, OLD_OFFERS, NEW_OFFERS)
    app = rep(app, OLD_PRICE_ROWS, NEW_PRICE_ROWS)
    app = rep(app, OLD_PRICE_BLOCK, NEW_PRICE_BLOCK)
    app = rep(app, OLD_PRICE_BLOCK_TAIL, NEW_PRICE_BLOCK_TAIL)
    app = rep(app, OLD_CMP, NEW_CMP)
    app = rep(app, OLD_CMP_COMMON, NEW_CMP_COMMON)

    # 상세 판매처(샘플) 가격도 통화 인식 함수로
    app = rep(app,
              "'<span class=\"off-price\"><b>' + money(o.unit) + '</b><span>' + esc(perUnit(f)) + ' · ' + money(o.price) + '</span></span>' +",
              "'<span class=\"off-price\"><b>' + priceText(item, o.unit) + '</b><span>' + esc(perUnit(f)) + ' · ' + priceText(item, o.price) + '</span></span>' +")
    # 가격 탭
    app = rep(app,
              "esc(o.site) + ' ' + esc(packLabel(o.count)) + ' · ' + esc(t(\"priceConv\")) + ' ' + money(it.price[ui.priceFmt]) + '</span></span>' +\n      '<span class=\"pr-price\"><b>' + money(o.unit) + '</b><span>' + esc(perUnit(ui.priceFmt)) + ' · ' + money(o.price) + '</span></span>' +",
              "esc(o.site) + ' ' + esc(packLabel(o.count)) + ' · ' + esc(t(\"priceConv\")) + ' ' + priceText(it, it.price[ui.priceFmt]) + '</span></span>' +\n      '<span class=\"pr-price\"><b>' + priceText(it, o.unit) + '</b><span>' + esc(perUnit(ui.priceFmt)) + ' · ' + priceText(it, o.price) + '</span></span>' +")
    # 카드 최저가·뽑기 카드·공유 텍스트
    app = rep(app,
              "'<span class=\"card-price\">' + esc(t(\"lowest\")) + ' <b>' + money(best.unit) + '</b>/' + esc(unitShort(best.fmt)) + '</span>'",
              "'<span class=\"card-price\">' + esc(t(\"lowest\")) + ' <b>' + priceText(item, best.unit) + '</b>/' + esc(unitShort(best.fmt)) + '</span>'")
    app = rep(app,
              "(best ? ' · ' + esc(money(best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + '</span>' +",
              "(best ? ' · ' + esc(priceText(picked, best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + '</span>' +")
    app = rep(app,
              "(best ? \" · \" + money(best.unit) + \"/\" + unitShort(best.fmt) : \"\"),",
              "(best ? \" · \" + priceText(it, best.unit) + \"/\" + unitShort(best.fmt) : \"\"),")

    # 3) S 사전: v47 통화 표시 문구 + 버전
    app = rep(app,
              '  p100Note:["설명에 적힌 1회분 중량과 영양 표기를 100g으로 환산했어요. 도감 {n}종에서 계산한 평균과 비교합니다.","Converted to 100 g from the serving weight and nutrition in the description; compared with the dex average across {n} items."],\n',
              '  p100Note:["설명에 적힌 1회분 중량과 영양 표기를 100g으로 환산했어요. 도감 {n}종에서 계산한 평균과 비교합니다.","Converted to 100 g from the serving weight and nutrition in the description; compared with the dex average across {n} items."],\n'
              '  /* v47: 해외 통화별 가격 표시 */\n'
              '  priceLocal:["현지 통화 기준","In local currency"],\n'
              '  priceLocalNote:["해외 제품 가격은 현지 통화로 표시했어요. 환율과 판매처에 따라 달라질 수 있어요.","Overseas prices are shown in the local currency and may differ by store and exchange rate."],\n')
    app = rep(app, '  foot:["Ramen Dex · v46","Ramen Dex · v46"],', '  foot:["Ramen Dex · v47","Ramen Dex · v47"],')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 4) i18n.js — 이름·UI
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

    # 5) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=46")
    if n_v < 4:
        raise SystemExit("index.html ?v=46 count %d" % n_v)
    html = html.replace("?v=46", "?v=47")
    html = rep(html, '<span id="footNote">Ramen Dex · v46</span>', '<span id="footNote">Ramen Dex · v47</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=47 count", html.count("?v=47"))

    # 6) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 616 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 615종 시드 (v46: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 627종 시드 (v47: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
