# -*- coding: utf-8 -*-
"""v37: 신규 13종(국내 6 + 해외 7) 추가, 필리핀 국가 추가, 7개국어 동기화,
상세 시트 이전/다음 라면 이동 + 최근 본 맛 기반 맞춤 추천, 버전/시드.

실행: ramen-web/ 에서 `python3 tools/v37/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v37 import ITEMS, NAMES, BRANDS, COUNTRIES, COUNTRY_ORDER, COUNTRY_IDS, UI  # noqa: E402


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

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 국가 코드·국기·국가 이름: 새 해외 7종 + 필리핀(PH)
    ids_js = ",\n".join('  %s: %s' % (json.dumps(k), json.dumps(v)) for k, v in COUNTRY_IDS.items())
    app = rep(app,
              '  "masterkong-hongshao-beef": "CN"\n};',
              '  "masterkong-hongshao-beef": "CN",\n' + ids_js + '\n};')
    app = rep(app,
              '{code:"IN", flag:"\\ud83c\\uddee\\ud83c\\uddf3"}\n];',
              '{code:"IN", flag:"\\ud83c\\uddee\\ud83c\\uddf3"}, {code:"PH", flag:"\\ud83c\\uddf5\\ud83c\\uddf7"}\n];')
    app = rep(app,
              'SG:{ko:"싱가포르",en:"Singapore"}, IN:{ko:"인도",en:"India"}\n};',
              'SG:{ko:"싱가포르",en:"Singapore"}, IN:{ko:"인도",en:"India"}, PH:{ko:"필리핀",en:"Philippines"}\n};')

    # 3) S 사전: 새 UI 문구 + 버전
    app = rep(app,
              '  countryAllNote:["국가별로 라면 보기","See ramen by country"],\n',
              '  countryAllNote:["국가별로 라면 보기","See ramen by country"],\n'
              '  navPrev:["이전 라면","Previous ramen"],\n'
              '  navNext:["다음 라면","Next ramen"],\n'
              '  recLbl:["최근 본 맛과 비슷한 라면","More like what you viewed"],\n')
    app = rep(app, '  foot:["Ramen Dex · v36","Ramen Dex · v36"],\n', '  foot:["Ramen Dex · v37","Ramen Dex · v37"],\n')

    # 4) 기존 항목 보강: 시경픽 육개장칼면 영양정보 공개, 삼계탕라면 재확인 날짜
    app = rep(app,
              '가격은 3,900원이고, 2026년 12월 19일까지 중량·열량·나트륨은 공개되지 않았다. 전자레인지 조리법도 함께 안내한다.',
              '가격은 3,900원이고, 123g 545kcal·나트륨 1,840mg으로 확인됐다. 전자레인지 2분 30초 조리법이 안내되어 있다.')
    app = rep(app,
              'It sells for ₩3,900. A microwave cooking method is also provided.',
              'It sells for ₩3,900. Confirmed at 123 g, 545 kcal and 1,840 mg sodium, with microwave instructions for 2 min 30 s.')
    app = rep(app,
              '      ko:["특대 동결건조 블록의 소고기·숙주·대파","두툼한 칼국수 면","채소 건더기 일반 라면의 2배"],\n'
              '      en:["Extra-large block of beef, sprouts and scallion","Thick kalguksu-style noodles","Twice the usual vegetable garnish"]},\n',
              '      ko:["특대 동결건조 블록의 소고기·숙주·대파","두툼한 칼국수 면","채소 건더기 일반 라면의 2배","123g 545kcal·나트륨 1,840mg"],\n'
              '      en:["Extra-large block of beef, sprouts and scallion","Thick kalguksu-style noodles","Twice the usual vegetable garnish","123 g, 545 kcal, 1,840 mg sodium"]},\n')
    app = rep(app,
              '{u:"가성비헌터", s:3, sp:3, t:{ko:"가격이 아직 안 나와서 별 반 개는 보류예요.",en:"Price is still unknown, so half a star on hold."}}]',
              '{u:"가성비헌터", s:4, sp:3, t:{ko:"양이 넉넉해요. 3,900원이면 납득해요.",en:"Big portion — ₩3,900 feels fair."}}]')
    app = rep(app, '2026년 12월 19일까지 열량·나트륨은 공개되지 않았다', '2026년 12월 20일까지 열량·나트륨은 공개되지 않았다')
    app = rep(app, 'calories and sodium were still unpublished as of 19 December 2026', 'calories and sodium were still unpublished as of 20 December 2026')

    # 5) el 캐시: 최근 본 맛 추천 줄
    app = rep(app,
              '  el.recent = $("#recent"); el.recentRow = $("#recentRow"); el.recentLbl = $("#recentLbl"); el.recentClear = $("#recentClear");\n',
              '  el.recent = $("#recent"); el.recentRow = $("#recentRow"); el.recentLbl = $("#recentLbl"); el.recentClear = $("#recentClear");\n'
              '  el.recWrap = $("#recWrap"); el.recRow = $("#recRow"); el.recLbl = $("#recLbl");\n')

    # 6) 최근 본 맛 기반 맞춤 추천 (v37)
    app = rep(app,
              '  el.recent.hidden = !list.length;\n}\nfunction renderBrandChips() {\n',
              '  el.recent.hidden = !list.length;\n'
              '  renderRecentRecs();\n'
              '}\n'
              '/* ---------- 최근 본 맛 기반 맞춤 추천 (v37) ----------\n'
              '   최근에 본 라면(최대 5종)과 8각 맛 지표가 가장 가까운 라면을\n'
              '   최대 4종 고른다. 이미 본 라면은 빼고, 안 먹어본 라면과\n'
              '   브랜드가 겹치지 않는 라면을 먼저 채운다. */\n'
              'function recentRecs(n) {\n'
              '  const base = RECENT.map(find).filter(Boolean).slice(0, 5);\n'
              '  if (!base.length) return [];\n'
              '  const skip = {};\n'
              '  RECENT.forEach(id => { skip[id] = 1; });\n'
              '  const keys = AXES.map(a => a.k);\n'
              '  const scored = RAMEN.filter(r => !skip[r.id]).map(r => {\n'
              '    let best = 999;\n'
              '    base.forEach(b => {\n'
              '      let d = 0;\n'
              '      for (let i = 0; i < keys.length; i++) d += Math.abs(r.taste[keys[i]] - b.taste[keys[i]]);\n'
              '      if (r.cat !== b.cat) d += 2;\n'
              '      if (d < best) best = d;\n'
              '    });\n'
              '    return { r: r, d: best };\n'
              '  });\n'
              '  scored.sort((a, b) => (a.d - b.d) || ((EAT[a.r.id] ? 1 : 0) - (EAT[b.r.id] ? 1 : 0)) || (avgOf(b.r) - avgOf(a.r)));\n'
              '  const out = [], brands = {};\n'
              '  for (let pass = 0; pass < 2 && out.length < n; pass++) {\n'
              '    scored.forEach(x => {\n'
              '      if (out.length >= n || out.some(y => y.id === x.r.id)) return;\n'
              '      if (pass === 0 && brands[x.r.brand.ko]) return;\n'
              '      out.push(x.r); brands[x.r.brand.ko] = 1;\n'
              '    });\n'
              '  }\n'
              '  return out.slice(0, n);\n'
              '}\n'
              'function renderRecentRecs() {\n'
              '  if (!el.recRow) return;\n'
              '  const list = recentRecs(4);\n'
              '  el.recRow.innerHTML = list.map(it =>\n'
              '    \'<button class="recent-item rec-item" type="button" data-recent="\' + esc(it.id) + \'" aria-label="\' + esc(nm(it.name)) + \'">\' +\n'
              '      posterHTML(it, {cls:"recent-poster", newTag:false}) +\n'
              '      \'<span class="recent-name">\' + esc(nm(it.name)) + \'</span></button>\'\n'
              '  ).join("");\n'
              '  if (el.recLbl) el.recLbl.textContent = t("recLbl");\n'
              '  if (el.recWrap) el.recWrap.hidden = !list.length;\n'
              '}\n'
              'function renderBrandChips() {\n')

    # 7) 상세 시트 이전/다음 라면 이동 (v37)
    app = rep(app,
              'function openDetail(id) {\n',
              '/* ---------- 상세 시트 이웃 이동 (v37) ----------\n'
              '   현재 필터·검색 결과(도감 목록) 순서대로 이전/다음 라면을 연다.\n'
              '   목록 밖에서 열었으면 전체 도감 순서를 쓴다. */\n'
              'function sheetNavList() {\n'
              '  const list = visibleList();\n'
              '  const idx = list.map(r => r.id).indexOf(openId);\n'
              '  if (idx >= 0) return { list: list, idx: idx };\n'
              '  const all = RAMEN, j = all.map(r => r.id).indexOf(openId);\n'
              '  return { list: all, idx: j < 0 ? 0 : j };\n'
              '}\n'
              'function stepDetail(dir) {\n'
              '  if (!openId) return;\n'
              '  const ctx = sheetNavList();\n'
              '  const n = ctx.list.length;\n'
              '  if (!n) return;\n'
              '  const next = ctx.list[((ctx.idx + dir) % n + n) % n];\n'
              '  if (next && next.id !== openId) openDetail(next.id);\n'
              '}\n'
              'function openDetail(id) {\n')

    app = rep(app,
              '      \'<div class="d-head">\' +\n        \'<h2 id="dTitle">\'',
              '      \'<div class="d-head">\' +\n'
              '        \'<div class="d-nav">\' +\n'
              '          \'<button class="d-navbtn" type="button" data-nav="-1" aria-label="\' + esc(t("navPrev")) + \'">‹</button>\' +\n'
              '          \'<span class="d-navpos">\' + (nav.idx + 1) + \' / \' + nav.list.length + \'</span>\' +\n'
              '          \'<button class="d-navbtn" type="button" data-nav="1" aria-label="\' + esc(t("navNext")) + \'">›</button>\' +\n'
              '        \'</div>\' +\n'
              '        \'<h2 id="dTitle">\'')
    app = rep(app,
              '  const rs = allReviews(item), avg = avgOf(item), both = item.formats.length > 1;\n',
              '  const rs = allReviews(item), avg = avgOf(item), both = item.formats.length > 1;\n'
              '  const nav = sheetNavList();\n')

    # 8) 이벤트: 이전/다음 버튼 + 좌우 방향키
    app = rep(app,
              '    const recentBtn = e.target.closest("[data-recent]");\n',
              '    const navBtn = e.target.closest("[data-nav]");\n'
              '    if (navBtn) { stepDetail(Number(navBtn.dataset.nav)); return; }\n'
              '    const recentBtn = e.target.closest("[data-recent]");\n')
    app = rep(app,
              '    if (e.key === "Escape" && bkModalNode() && bkModalNode().classList.contains("open")) closeBackupModal();\n',
              '    if (e.key === "Escape" && bkModalNode() && bkModalNode().classList.contains("open")) closeBackupModal();\n'
              '    if (openId && (e.key === "ArrowLeft" || e.key === "ArrowRight")) {\n'
              '      const tg = e.target && e.target.tagName;\n'
              '      if (tg !== "INPUT" && tg !== "TEXTAREA" && tg !== "SELECT") {\n'
              '        e.preventDefault();\n'
              '        stepDetail(e.key === "ArrowLeft" ? -1 : 1);\n'
              '      }\n'
              '    }\n')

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

    old_in = 'IN: {ko:"인도", en:"India", zh:"印度", ja:"インド", th:"อินเดีย", vi:"Ấn Độ", es:"India"}'
    new_in = old_in + ',\n    PH: {ko:"필리핀", en:"Philippines", zh:"菲律宾", ja:"フィリピン", th:"ฟิลิปปินส์", vi:"Philippines", es:"Filipinas"}'
    i18n = rep(i18n, old_in, new_in)
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 10) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    rec_html = ('      <div class="rec-wrap" id="recWrap" hidden aria-labelledby="recLbl">\n'
                '        <div class="rec-head"><span class="rec-lbl" id="recLbl">최근 본 맛과 비슷한 라면</span></div>\n'
                '        <div class="recent-row" id="recRow"></div>\n'
                '      </div>\n')
    anchor_html = '      <div class="recent-row" id="recentRow"></div>\n    </section>'
    if 'id="recWrap"' not in html:
        html = rep(html, anchor_html, '      <div class="recent-row" id="recentRow"></div>\n' + rec_html + '    </section>')
    for a, b in [("styles.css?v=36", "styles.css?v=37"), ("config.js?v=36", "config.js?v=37"),
                 ("i18n.js?v=36", "i18n.js?v=37"), ("app.js?v=36", "app.js?v=37"),
                 ('<span id="footNote">Ramen Dex · v36</span>', '<span id="footNote">Ramen Dex · v37</span>')]:
        html = rep(html, a, b)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated")

    # 11) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".d-nav{" not in css:
        css += ("\n/* v37: 상세 시트 이웃 이동 · 최근 본 맛 맞춤 추천 */\n"
                ".d-nav{display:flex;align-items:center;justify-content:center;gap:10px;margin:0 0 8px}\n"
                ".d-navbtn{width:30px;height:30px;border-radius:50%;border:1px solid var(--line,#E6E8EC);background:#fff;color:var(--ink2,#4A4F57);"
                "font-size:18px;line-height:1;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;padding:0 0 2px}\n"
                ".d-navbtn:hover,.d-navbtn:focus-visible{border-color:var(--ink,#1F2328);color:var(--ink,#1F2328);outline:none}\n"
                ".d-navpos{font-size:11px;font-weight:700;color:var(--muted,#8A8F98);letter-spacing:-.2px;min-width:54px;text-align:center}\n"
                ".rec-wrap{margin-top:10px;padding-top:9px;border-top:1px dashed var(--line,#E6E8EC)}\n"
                ".rec-head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 6px}\n"
                ".rec-lbl{font-size:11.5px;font-weight:800;letter-spacing:-.2px;color:var(--ink2,#4A4F57)}\n")
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 12) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 505 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 504종 시드 (v36: 신규 50종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 517종 시드 (v37: 신규 13종 추가)", 1)
    seg_desc_ko = ("놀면 시리즈 2탄으로 2026년 12월 16일 출시하는 소고기 육개장 칼면. 큼직한 소고기와 숙주·대파를 넣은 특대 동결건조 블록에 "
                   "두툼하고 쫄깃한 칼국수 면을 썼고, 표고버섯·양배추·대파·청경채 등 채소 건더기를 일반 라면의 두 배로 넣었다. 성시경이 원재료 배합과 "
                   "10여 차례 블라인드 테스트에 참여했다. 가격은 3,900원이고, 123g 545kcal·나트륨 1,840mg으로 확인됐다. 전자레인지 2분 30초 조리법이 안내되어 있다.")
    seg_desc_en = ("The second Nolmyeon, out on 16 December 2026: a beef yukgaejang with kalguksu noodles. An extra-large freeze-dried block of beef, "
                   "bean sprouts and scallion comes with thick, chewy knife-cut noodles and twice the usual vegetable garnish (shiitake, cabbage, scallion, bok choy). "
                   "Sung Si-kyung took part in the ingredient blend and about ten blind tastings. It sells for ₩3,900. Confirmed at 123 g, 545 kcal and 1,840 mg sodium, "
                   "with microwave instructions for 2 min 30 s.")
    upd = ("update public.ramen_items set desc_ko = %s, desc_en = %s where id = %s;\n"
           "update public.ramen_items set desc_ko = replace(desc_ko, '2026년 12월 19일까지', '2026년 12월 20일까지'), "
           "desc_en = replace(desc_en, 'as of 19 December 2026', 'as of 20 December 2026') where id = %s;\n") % (
        q(seg_desc_ko), q(seg_desc_en), q("segyeong-beef"), q("nongshim-samgyetang"))
    at2 = seed.index("\ncommit;")
    seed = seed[:at2] + "\n" + upd + seed[at2:]
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))


if __name__ == "__main__":
    main()
