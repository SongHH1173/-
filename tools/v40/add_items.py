# -*- coding: utf-8 -*-
"""v40: 신규 10종(국내 5 + 해외/수출 5) 추가, 2종 비교 강화(원산지·주요 판매처·조리 방식 행 + 비교 결과 복사),
기존 항목 재확인 날짜 갱신(들깨누룽지수제비·신라면 문화유산 한정판), 버전/시드 동기화.

실행: ramen-web/ 에서 `python3 tools/v40/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v40 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


COOK_FUNCS = (
    'function cupCookText(item) {\n'
    '  if (!item || (item.formats || []).indexOf("cup") < 0) return "";\n'
    '  const dry = item.cat === "stir" || item.cat === "mix" || item.cat === "jjajang";\n'
    '  if (isMicro(item)) {\n'
    '    const v = MICRO[item.id];\n'
    '    return v === true ? t("cookCupMicroOk") : t("cookCupMicro").replace("{min}", v);\n'
    '  }\n'
    '  return t(dry ? "cookCupDry" : "cookCupSoup");\n'
    '}\n'
    'function cookTipHTML(item) {\n'
    '  const txt = cupCookText(item);\n'
    '  if (!txt) return "";\n'
    '  return \'<span class="tag tag-cook\' + (isMicro(item) ? \' tag-micro\' : \'\') + \'">\' + esc(txt) + \'</span>\';\n'
    '}\n'
    '/* v40: 비교 표에 보여 줄 조리 방식 — 봉지·컵 형태별로 확인된 방식만 적는다. */\n'
    'function cookHow(item) {\n'
    '  if (!item) return "";\n'
    '  const out = [];\n'
    '  if ((item.formats || []).indexOf("bag") >= 0) out.push(t("cookBag"));\n'
    '  const cup = cupCookText(item);\n'
    '  if (cup) out.push(cup);\n'
    '  return out.join(" · ");\n'
    '}\n'
)

CMP_FUNCS = (
    'function cmpPriceText(it) {\n'
    '  const p = it.price || {};\n'
    '  const out = [];\n'
    '  if (p.bag) out.push(money(p.bag) + "/" + unitShort("bag"));\n'
    '  if (p.cup) out.push(money(p.cup) + "/" + unitShort("cup"));\n'
    '  return out.length ? out.join(" · ") : "";\n'
    '}\n'
    'function cmpPrice(it) { return esc(cmpPriceText(it)); }\n'
    'function sellerNames(item) { return sellerList(item).map(s => t(s.key)).join(" · "); }\n'
    '/* ---------- 비교 우세 표시 (v28) · v40 확장 ----------\n'
    '   두 라면을 나란히 놓으면 항목마다 어느 쪽이 나은지 표를 칠해 준다.\n'
    '   칼로리·나트륨은 포장에 적힌 제품 1개 기준 값이라 두 제품 모두 값이 있을 때만\n'
    '   같은 기준끼리 견준다. 가격은 두 제품에 공통으로 있는 형태(봉지/컵)의\n'
    '   최저가끼리만 비교해, 형태가 다른 값을 섞어 싸다고 말하지 않는다.\n'
    '   v40에서 원산지·주요 판매처·조리 방식 행과 비교 결과 텍스트 복사를 더했다. */\n'
    'function cmpPairWin(va, vb, lower) {\n'
    '  if (va === null || vb === null || va === undefined || vb === undefined) return null;\n'
    '  if (va === vb) return null;\n'
    '  return (lower ? va < vb : va > vb) ? "a" : "b";\n'
    '}\n'
    'function cmpCommonPrice(a, b) {\n'
    '  const common = (a.formats || []).filter(f => (b.formats || []).indexOf(f) >= 0);\n'
    '  let best = null;\n'
    '  common.forEach(f => {\n'
    '    const oa = bestOffer(a, f), ob = bestOffer(b, f);\n'
    '    if (!oa || !ob) return;\n'
    '    if (!best || (oa.unit + ob.unit) < (best[1] + best[2])) best = [f, oa.unit, ob.unit];\n'
    '  });\n'
    '  return best;\n'
    '}\n'
    'function cmpData(a, b) {\n'
    '  const na = t("cmpNone");\n'
    '  const naHTML = \'<span class="cmp-na">\' + esc(na) + \'</span>\';\n'
    '  const pr = cmpCommonPrice(a, b);\n'
    '  const nutA = nutriOf(a) || {}, nutB = nutriOf(b) || {};\n'
    '  const kcalA = nutA.kcal === undefined ? null : nutA.kcal;\n'
    '  const kcalB = nutB.kcal === undefined ? null : nutB.kcal;\n'
    '  const naA = nutA.na === undefined ? null : nutA.na;\n'
    '  const naB = nutB.na === undefined ? null : nutB.na;\n'
    '  const formTxt = it => (it.formats || []).map(f => unitShort(f)).join(" · ");\n'
    '  const scoreTxt = it => "★" + fm(avgOf(it));\n'
    '  const defs = [\n'
    '    {key:"cmpRowBrand", txt:it => nm(it.brand), html:it => esc(nm(it.brand))},\n'
    '    {key:"cmpRowCat", txt:it => t(CAT[it.cat]), html:it => esc(t(CAT[it.cat]))},\n'
    '    {key:"cmpRowForm", txt:it => formTxt(it), html:it => esc(formTxt(it))},\n'
    '    {key:"cmpRowOrigin", txt:it => nationLabel(nationOf(it)), html:it => esc(nationLabel(nationOf(it)))},\n'
    '    {key:"cmpRowSeller", txt:it => sellerNames(it), html:it => esc(sellerNames(it))},\n'
    '    {key:"cmpRowCook", txt:it => cookHow(it), html:it => esc(cookHow(it))},\n'
    '    {key:"cmpRowPrice", txt:it => cmpPriceText(it) || na, html:it => { const v = cmpPriceText(it); return v ? esc(v) : naHTML; },\n'
    '     side: pr ? cmpPairWin(pr[1], pr[2], true) : null},\n'
    '    {key:"cmpRowKcal", txt:it => { const n = nutriOf(it); return n && n.kcal ? n.kcal + " kcal" : na; },\n'
    '     html:it => { const n = nutriOf(it); return n && n.kcal ? n.kcal + " kcal" : naHTML; }, side: cmpPairWin(kcalA, kcalB, true)},\n'
    '    {key:"cmpRowNa", txt:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : na; },\n'
    '     html:it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : naHTML; }, side: cmpPairWin(naA, naB, true)},\n'
    '    {key:"cmpRowHeat", txt:it => it.taste.heat + "/5",\n'
    '     html:it => \'<span class="heats">\' + flames(it.taste.heat) + \'</span> <small>\' + it.taste.heat + \'/5</small>\',\n'
    '     side: cmpPairWin(a.taste.heat, b.taste.heat, false)},\n'
    '    {key:"cmpRowScore", txt:scoreTxt, html:it => esc(scoreTxt(it)), side: cmpPairWin(avgOf(a), avgOf(b), false)},\n'
    '    {key:"cmpRowReview", txt:it => String(allReviews(it).length), html:it => String(allReviews(it).length)}\n'
    '  ];\n'
    '  const wins = {a:0, b:0};\n'
    '  const rows = defs.map(d => {\n'
    '    if (d.side === "a") wins.a++; else if (d.side === "b") wins.b++;\n'
    '    return {key:d.key, side:d.side || null, txt:[d.txt(a), d.txt(b)], html:[d.html(a), d.html(b)]};\n'
    '  });\n'
    '  return {rows:rows, wins:wins};\n'
    '}\n'
    'function cmpText(a, b) {\n'
    '  if (!a || !b) return "";\n'
    '  const data = cmpData(a, b);\n'
    '  const lines = ["⇄ " + t("cmpTitle") + " — " + nm(a.name) + " vs " + nm(b.name)];\n'
    '  data.rows.forEach(r => { lines.push("• " + t(r.key) + ": " + r.txt[0] + " | " + r.txt[1]); });\n'
    '  lines.push("• " + t("cmpWinTally").replace("{a}", data.wins.a).replace("{b}", data.wins.b));\n'
    '  return lines.join("\\n");\n'
    '}\n'
    'function copyCmp() {\n'
    '  const a = find(cmpState.ids[0]), b = find(cmpState.ids[1]);\n'
    '  if (!a || !b) return;\n'
    '  const ok = copyText(cmpText(a, b));\n'
    '  toast(ok ? t("cmpCopied") : t("cmpCopyFail"));\n'
    '}\n'
    'function openCmpModal() {\n'
    '  const a = find(cmpState.ids[0]), b = find(cmpState.ids[1]);\n'
    '  if (!a || !b) { toast(t("cmpPick")); return; }\n'
    '  const data = cmpData(a, b);\n'
    '  const head = [a, b].map(it =>\n'
    '    \'<th><span class="cmp-shot">\' + posterHTML(it, {cls:"cmp-poster"}) + \'</span>\' +\n'
    '    \'<span class="cmp-name">\' + esc(nm(it.name)) + \'</span>\' +\n'
    '    \'<span class="cmp-brand">\' + esc(nm(it.brand)) + \'</span></th>\').join("");\n'
    '  const rows = data.rows.map(r =>\n'
    '    \'<tr><th scope="row">\' + esc(t(r.key)) + \'</th>\' +\n'
    '    r.html.map((h, i) => \'<td\' + (r.side && r.side === (i ? "b" : "a") ? \' class="cmp-better"\' : \'\') + \'>\' + h + \'</td>\').join("") + \'</tr>\').join("");\n'
    '  const tally = \'<p class="cmp-sum">\' + esc(t("cmpWinTally").replace("{a}", data.wins.a).replace("{b}", data.wins.b)) +\n'
    '    \'<span class="cmp-hint">\' + esc(t("cmpWinHint")) + \'</span></p>\';\n'
    '  cmpModalEl().querySelector(".cmp-card").innerHTML =\n'
    '    \'<div class="cmp-head"><h3>\' + esc(t("cmpTitle")) + \'</h3>\' +\n'
    '    \'<button class="cmp-close" type="button" data-cmpclose="1" aria-label="\' + esc(t("cmpClose")) + \'">✕</button></div>\' +\n'
    '    \'<table class="cmp-table"><thead><tr><th></th>\' + head + \'</tr></thead><tbody>\' + rows + \'</tbody></table>\' +\n'
    '    tally + \'<button class="cmp-copy" type="button" data-cmpcopy="1">\' + esc(t("cmpCopy")) + \'</button>\';\n'
    '  cmpModalEl().classList.add("open");\n'
    '}\n'
)


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 10종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v40 비교 UI 문구 + 버전
    app = rep(app,
              '  sellerMart:["대형마트·온라인","Hypermarkets & online"]\n});',
              '  sellerMart:["대형마트·온라인","Hypermarkets & online"],\n'
              '  /* v40: 2종 비교 확장 — 원산지·주요 판매처·조리 방식, 비교 결과 복사 */\n'
              '  cmpRowOrigin:["원산지","Origin"],\n'
              '  cmpRowSeller:["주요 판매처","Retailers"],\n'
              '  cmpRowCook:["조리 방식","How to cook"],\n'
              '  cookBag:["봉지 · 끓는 물에 조리","Bag · boil in water"],\n'
              '  cmpCopy:["비교 결과 복사","Copy comparison"],\n'
              '  cmpCopied:["비교 결과를 복사했어요","Comparison copied"],\n'
              '  cmpCopyFail:["복사에 실패했어요. 화면의 내용을 직접 복사해 주세요.","Couldn\'t copy — please copy the text from the screen."]\n});')
    app = rep(app, '  foot:["Ramen Dex · v39","Ramen Dex · v39"],', '  foot:["Ramen Dex · v40","Ramen Dex · v40"],')

    # 3) 조리 방식 헬퍼로 cookTipHTML 정리 + cookHow 추가
    old_cook = (
        'function cookTipHTML(item) {\n'
        '  if (!item || item.formats.indexOf("cup") < 0) return "";\n'
        '  const dry = item.cat === "stir" || item.cat === "mix" || item.cat === "jjajang";\n'
        '  if (isMicro(item)) {\n'
        '    const v = MICRO[item.id];\n'
        '    const txt = v === true ? t("cookCupMicroOk") : t("cookCupMicro").replace("{min}", v);\n'
        '    return \'<span class="tag tag-cook tag-micro">\' + esc(txt) + \'</span>\';\n'
        '  }\n'
        '  const key = dry ? "cookCupDry" : "cookCupSoup";\n'
        '  return \'<span class="tag tag-cook">\' + esc(t(key)) + \'</span>\';\n'
        '}\n'
    )
    app = rep(app, old_cook, COOK_FUNCS)

    # 4) 비교 모달 확장 (cmpPrice·openCmpModal 블록 교체)
    start = app.index('function cmpPrice(it) {')
    end = app.index('/* ---------- 내 라면 취향 요약 (v23)', start)
    app = app[:start] + CMP_FUNCS + '\n' + app[end:]

    # 5) 모달 클릭 리스너에 복사 버튼 처리
    app = rep(app,
              '    d.addEventListener("click", e => {\n'
              '      if (e.target === d || e.target.closest("[data-cmpclose]")) closeCmpModal();\n'
              '    });',
              '    d.addEventListener("click", e => {\n'
              '      if (e.target.closest("[data-cmpcopy]")) { copyCmp(); return; }\n'
              '      if (e.target === d || e.target.closest("[data-cmpclose]")) closeCmpModal();\n'
              '    });')

    # 6) 기존 항목 재확인 날짜 갱신 (들깨누룽지수제비 나트륨·신라면 문화유산 한정판 가격 여전히 미공개)
    app = rep(app,
              '177.7g 523kcal, 나트륨은 확인되지 않았다. CU 5,900원.',
              '177.7g 523kcal, 나트륨은 2026년 12월 21일까지 확인되지 않았다. CU 5,900원.')
    app = rep(app,
              '177.7 g, 523 kcal; sodium not confirmed. ₩5,900 at CU.',
              '177.7 g, 523 kcal; sodium still not confirmed as of 21 December 2026. ₩5,900 at CU.')
    app = rep(app,
              '맛은 기존 신라면과 같고 가격은 따로 공개되지 않았다.',
              '맛은 기존 신라면과 같고 가격은 2026년 12월 21일까지 따로 공개되지 않았다.')
    app = rep(app,
              'Same taste as regular Shin; no separate price was announced.',
              'Same taste as regular Shin; no separate price had been announced as of 21 December 2026.')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 7) i18n.js
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    for bk, bv in BRANDS.items():
        brand_anchor = '    "홈플러스": {zh:"Homeplus", ja:"ホームプラス", th:"โฮมพลัส", vi:"Homeplus", es:"Homeplus"}\n'
        if brand_anchor not in i18n:
            raise SystemExit("brand anchor not found")
        i18n = i18n.replace(brand_anchor,
                            brand_anchor.rstrip("\n") + ',\n    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}\n' % (
                                bk, bv["zh"], bv["ja"], bv["th"], bv["vi"], bv["es"]), 1)

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 8) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    for a, b in [("styles.css?v=39", "styles.css?v=40"), ("config.js?v=39", "config.js?v=40"),
                 ("i18n.js?v=39", "i18n.js?v=40"), ("app.js?v=39", "app.js?v=40"),
                 ('<span id="footNote">Ramen Dex · v39</span>', '<span id="footNote">Ramen Dex · v40</span>')]:
        html = rep(html, a, b)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated")

    # 9) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".cmp-copy{" not in css:
        css += ("\n/* v40: 2종 비교 결과 복사 버튼 */\n"
                ".cmp-copy{display:inline-flex;align-items:center;justify-content:center;gap:6px;width:100%;box-sizing:border-box;"
                "margin:10px 0 2px;padding:10px 12px;border:1px solid #C9DAF4;border-radius:10px;background:#F7FAFF;"
                "color:#1D3F8F;font-size:12px;font-weight:900;cursor:pointer;line-height:1.3}\n"
                ".cmp-copy:hover,.cmp-copy:focus-visible{background:#EAF1FF;outline:none}\n")
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 10) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 534 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]

    upd = []
    upd.append("update public.ramen_items set desc_ko = %s, desc_en = %s where id = %s;" % (
        q("CU가 2026년 10월 말 내놓은 겨울 국물면. 담백하고 진한 들깨 국물에 고소한 누룽지와 쫄깃한 수제비를 넣었고, 전자레인지·가스레인지·인덕션 모두 쓸 수 있는 I2R 용기에 담았다. 177.7g 523kcal, 나트륨은 2026년 12월 21일까지 확인되지 않았다. CU 5,900원."),
        q("A winter soup noodle from CU, launched in late October 2026. Savoury perilla-seed broth with crispy nurungji and chewy sujebi dumplings, in an I2R bowl usable on microwave, gas or induction. 177.7 g, 523 kcal; sodium still not confirmed as of 21 December 2026. ₩5,900 at CU."),
        q("cu-deulkkae-nurungji-sujebi")))
    upd.append("update public.ramen_items set desc_ko = %s, desc_en = %s where id = %s;" % (
        q("신라면 출시 40주년 기념 한정판. 포장 오른쪽 위 '매울 신(辛)' 자리에 경복궁·숭례문·수원화성, 금동미륵보살반가사유상·백제금동대향로, 하회탈·나전칠기 등 한국 문화유산 40개의 이미지를 각각 넣었다. 봉지 11종·큰사발 13종·컵 16종 총 40종으로, 2026년 11월 10일부터 12월까지 약 두 달간 한정 판매한다. 맛은 기존 신라면과 같고 가격은 2026년 12월 21일까지 따로 공개되지 않았다."),
        q("A limited Shin Ramyun 40th-anniversary edition. The 辛 character at the top right is replaced by one of 40 Korean heritage images — Gyeongbokgung, Sungnyemun, Suwon Hwaseong, the Gilt-bronze Pensive Bodhisattva, the Baekje Incense Burner, Hahoe masks and more. There are 11 bag, 13 big-bowl and 16 cup designs — 40 in all — sold from 10 November through December 2026. Same taste as regular Shin; no separate price had been announced as of 21 December 2026."),
        q("shin-heritage")))
    at2 = seed.rindex("\ncommit;")
    seed = seed[:at2] + "\n" + "\n".join(upd) + seed[at2:]
    old_h = "기본 533종 시드 (v39: 신규 16종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 543종 시드 (v40: 신규 10종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d updates=%d" % (len(ITEMS), len(upd)))


if __name__ == "__main__":
    main()
