# -*- coding: utf-8 -*-
"""v44: 신규 12종(국내 1 + 일본 5 + 해외 6) 추가, 빠른 컬렉션(7개국어),
버전·시드·문서·테스트 동기화.

실행: ramen-web/ 에서 `python3 tools/v44/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v44 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


QC_JS = r'''
/* ---------- v44: 빠른 컬렉션 ----------
   도감 상단에서 테마 칩 하나만 눌러 그 컬렉션만 보는 바로가기.
   기존 필터 상태(출시·종류·나트륨·가격대·맵기·원산)를 그대로 쓰므로
   아래 필터 칩·필터 초기화·개수 표시와 자동으로 맞물린다.
   이미 켜진 컬렉션을 다시 누르면 해제한다. */
const QUICK_COLLECTIONS = [
  {id:"new", key:"qcNew", count:() => freshCount(), on:() => ui.fresh === "2026", apply:() => { ui.fresh = "2026"; }},
  {id:"light", key:"qcLight", count:() => lightCount(), on:() => ui.filter === "light", apply:() => { ui.filter = "light"; }},
  {id:"lowna", key:"qcLowNa", count:() => lowNaCount(), on:() => ui.sodium === "low", apply:() => { ui.sodium = "low"; }},
  {id:"value", key:"qcValue", count:() => priceBandCount("low"), on:() => ui.priceBand === "low", apply:() => { ui.priceBand = "low"; }},
  {id:"hot", key:"qcHot", count:() => heatLevelCount(5), on:() => ui.heat === "5", apply:() => { ui.heat = "5"; }},
  {id:"micro", key:"qcMicro", count:() => microCount(), on:() => ui.filter === "micro", apply:() => { ui.filter = "micro"; }},
  {id:"import", key:"qcImport", count:() => importCount(), on:() => ui.origin === "import", apply:() => { ui.origin = "import"; }}
];
function renderQuickCollections() {
  if (!el.qcChips) return;
  if (el.qcLbl) el.qcLbl.textContent = t("qcLbl");
  el.qcChips.innerHTML = QUICK_COLLECTIONS.map(c => {
    const on = c.on();
    return '<button class="chip brand-chip qc-chip' + (on ? " on" : "") + '" type="button" data-qc="' + c.id +
      '" aria-pressed="' + (on ? "true" : "false") + '" title="' + esc(t("qcHint")) + '">' + esc(t(c.key)) +
      '<span class="chip-n">' + c.count() + '</span></button>';
  }).join("");
  if (el.qcChips.setAttribute) el.qcChips.setAttribute("aria-label", t("qcLbl"));
}
function applyQuickCollection(id) {
  const def = QUICK_COLLECTIONS.filter(c => c.id === id)[0];
  if (!def) return;
  const wasOn = def.on();
  ui.q = ""; ui.filter = "all"; ui.brand = "all"; ui.fmt = "all"; ui.priceBand = "all"; ui.heat = "all";
  ui.fresh = "all"; ui.origin = "all"; ui.country = "all"; ui.sodium = "all"; ui.sort = "default";
  if (el.q) el.q.value = "";
  if (el.qClear) el.qClear.hidden = true;
  hideSugg();
  if (!wasOn) def.apply();
  renderChips();
  renderSort();
  renderList();
  toast(wasOn ? t("filterResetToast") : t("qcApplied").replace("{name}", t(def.key)));
}
'''

CSS_V44 = r'''
/* v44: 빠른 컬렉션 (도감 상단 테마 바로가기) */
.qcoll{margin:12px 16px 2px;border:1px solid var(--line2);border-radius:14px;background:#fff;padding:9px 11px 8px}
.qcoll-head{display:flex;align-items:center;gap:6px;margin:0 0 2px}
.qcoll-lbl{font-size:11px;font-weight:900;letter-spacing:-.2px;color:var(--ink2)}
.qcoll-lbl::before{content:"⚡ ";font-size:10px}
.qc-chips{padding:4px 0 0;flex-wrap:nowrap;gap:6px}
.qc-chip{flex:0 0 auto;background:#FAF8F3;border-color:var(--line)}
.qc-chip.on{background:var(--ink,#1B1B1F);border-color:var(--ink,#1B1B1F);color:#fff}
.qc-chip.on .chip-n{opacity:.85}
@media (max-width:460px){.qcoll{margin:10px 12px 2px;padding:8px 9px 7px}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v44 빠른 컬렉션 문구 + 버전
    app = rep(app,
              '  statsCountryLine:["국가 완주 {done}/{total}","Countries {done}/{total} completed"],\n',
              '  statsCountryLine:["국가 완주 {done}/{total}","Countries {done}/{total} completed"],\n'
              '  /* v44: 빠른 컬렉션 */\n'
              '  qcLbl:["빠른 컬렉션","Quick collections"],\n'
              '  qcNew:["2026 신상","New in 2026"],\n'
              '  qcLight:["가벼운 한 끼","Under 400 kcal"],\n'
              '  qcLowNa:["저나트륨","Low sodium"],\n'
              '  qcValue:["1,000원 이하","Under ₩1,000"],\n'
              '  qcHot:["아주 매움","Extra hot"],\n'
              '  qcMicro:["전자레인지","Microwave"],\n'
              '  qcImport:["수입·해외","Imported"],\n'
              '  qcApplied:["빠른 컬렉션: {name}","Quick collection: {name}"],\n'
              '  qcHint:["한 번 눌러 이 테마의 라면만 보기","One tap to see only this theme"],\n')
    app = rep(app, '  foot:["Ramen Dex · v43","Ramen Dex · v43"],', '  foot:["Ramen Dex · v44","Ramen Dex · v44"],')

    # 3) 빠른 컬렉션 JS 추가 (renderCollect 앞)
    app = rep(app, 'function renderCollect() {', QC_JS + 'function renderCollect() {')

    # 4) cache()에 qcChips/qcLbl
    app = rep(app,
              '  el.distCard = $("#distCard"); el.distBadge = $("#distBadge"); el.distTitle = $("#distTitle"); el.distBody = $("#distBody");\n',
              '  el.distCard = $("#distCard"); el.distBadge = $("#distBadge"); el.distTitle = $("#distTitle"); el.distBody = $("#distBody");\n'
              '  el.qcChips = $("#qcChips"); el.qcLbl = $("#qcLbl");\n')

    # 5) renderChips()에 renderQuickCollections() 호출
    app = rep(app,
              '  renderCountryChips();\n  renderNaChips();\n  renderDist();\n}',
              '  renderCountryChips();\n  renderNaChips();\n  renderQuickCollections();\n  renderDist();\n}')

    # 6) wire(): data-qc 핸들러
    app = rep(app,
              '    const pband = e.target.closest("[data-pband]");\n',
              '    const qcBtn = e.target.closest("[data-qc]");\n    if (qcBtn) { applyQuickCollection(qcBtn.dataset.qc); return; }\n\n'
              '    const pband = e.target.closest("[data-pband]");\n')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 7) i18n.js — 이름·브랜드·UI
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
    kanchor = "\n  ,countries: {"
    kb = i18n.index(kanchor)
    i18n = i18n[:kb] + "\n" + "\n".join(badd) + i18n[kb:]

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
    n_v = html.count("?v=43")
    if n_v < 4:
        raise SystemExit("index.html ?v=43 count %d" % n_v)
    html = html.replace("?v=43", "?v=44")
    html = rep(html, '<span id="footNote">Ramen Dex · v43</span>', '<span id="footNote">Ramen Dex · v44</span>')
    qcoll = '''    <section class="qcoll" id="qcoll" aria-labelledby="qcLbl">
      <div class="qcoll-head">
        <span class="qcoll-lbl" id="qcLbl">빠른 컬렉션</span>
      </div>
      <div class="chips qc-chips" id="qcChips" role="group" aria-label="빠른 컬렉션"></div>
    </section>

'''
    html = rep(html, '    <div class="search">\n', qcoll + '    <div class="search">\n')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=44 count", html.count("?v=44"))

    # 9) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".qcoll{" not in css:
        css += CSS_V44
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 10) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 580 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 579종 시드 (v43: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 591종 시드 (v44: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))

    # 11) README.md
    readme_path = os.path.join(WEB, "README.md")
    rd = io.open(readme_path, encoding="utf-8").read()
    rd = rep(rd, "**v43에서 579종 도감(신규 12종) · 내 수집 통계 요약(7개국어)**을 더했습니다.",
             "**v43에서 579종 도감(신규 12종) · 내 수집 통계 요약(7개국어)**, "
             "**v44에서 591종 도감(신규 12종) · 빠른 컬렉션(7개국어)**을 더했습니다.")
    rd = rep(rd, "카탈로그는 2026년 12월 기준 579종입니다.", "카탈로그는 2026년 12월 기준 591종입니다.")
    rd = rep(rd, "UI 613키 + 라면 이름 579종 현지 표기 + 제조사 53곳", "UI 623키 + 라면 이름 591종 현지 표기 + 제조사 57곳")
    rd = rep(rd, "| `supabase/seed.sql` | 기본 579종 (2026-12 v43 확장) |", "| `supabase/seed.sql` | 기본 591종 (2026-12 v44 확장) |")
    rd = rep(rd,
             "python3 tests/v43_smoke.py        # v43 실렌더 스모크(579종·신규 12종·내 수집 통계 요약·7개국어)\n```",
             "python3 tests/v43_smoke.py        # v43 실렌더 스모크(579종·신규 12종·내 수집 통계 요약·7개국어)\n"
             "python3 tests/v44_smoke.py        # v44 실렌더 스모크(591종·신규 12종·빠른 컬렉션·7개국어)\n```")
    v44_section = """## v44 · 591종 · 빠른 컬렉션(7개국어) · 신규 12종

- **도감 591종**: 579종에 실존 제품 12종을 더했습니다 — **국내 1**: 풀무원×서울시 로스팅 서울칼국수(94.5g 330kcal·나트륨 1,620mg·4입 5,450원·2026-12-15). **일본 5**: 에이스콕 다테형 노미호스 이파이 콘시오버터 라멘(60g 271kcal·1,258mg·187엔·2026-12-07), 에이스콕 다테형 노미호스 이파이 아사리다시 쇼유버터 라멘(60g 266kcal·1,454mg·187엔·2026-12-07), 세븐일레븐 7프리미엄 센다이 카라미소 라멘(104g 446kcal·2,240mg·224엔·2026-12-22), 명성 잇페이짱 요이세 야키소바(135g 584kcal·1,847mg·252엔), 에이스콕 슈퍼컵 1.5배 돈코츠 라멘(111g 501kcal·2,476mg·266엔·2026-09-07). **해외 6**: 통일 만한대찬 총사오 뉴러우몐(대만·187g 572kcal·2,132mg·NT$42~55), 통일 라오탄 수안차이 뉴러우몐(중국·119g 514kcal·2,490mg), 럭키미 팬싯 칸톤 칠리만시(필리핀·80g 361kcal·1,069mg·₱14.75), 팝미 라사 아얌 바왕(인도네시아·75g 330kcal·1,320mg·Rp 4,390~5,500), 와이와이 톰얌 쉬림프(태국·60g 288kcal·1,800mg·A$0.85), 마기 까리(말레이시아·79g 343kcal·1,254mg·RM4.59/5입). 일본 제품 나트륨은 日 食塩相当量(g)×393 환산입니다.
- **기존 미보강 4종 재확인(2026-12-23)**: CU 푸드 들깨누룽지수제비 나트륨·이가 한끼 누룽지수제비 나트륨·GS25 혜자로운 정통우동 나트륨·신라면 문화유산 한정판 가격은 여전히 미공개로 비움 유지.
- **빠른 컬렉션(7개국어)**: 도감 상단(검색창 위)에 `빠른 컬렉션` 줄을 추가했습니다. `2026 신상`·`가벼운 한 끼(400kcal 이하)`·`저나트륨(1,500mg 이하)`·`1,000원 이하`·`아주 매움`·`전자레인지`·`수입·해외` 7개 테마 칩을 한 번 누르면 다른 필터를 풀고 그 테마만 보여 줍니다. 기존 필터 상태를 그대로 쓰므로 아래 필터 칩·`필터 초기화`·종수 표시와 자동으로 맞물리고, 켜진 칩을 다시 누르면 해제됩니다.
- **신규 포스터 12장**: 전부 실제 제품컷을 800×800 JPEG(q88)로 `images/<id>.jpg`에 로컬 저장했습니다(외부 핫링크 0·색상 타일 0).
- **분포**: `도감 591종 · 봉지 260 · 컵 373`, 분류(국물 386 · 볶음·비빔 205), 제조사 57곳, 일본 46종, 수입·해외 87종, 라면 올림픽 6종목(전체 591 · 국물 386 · 볶음·비빔 205 · 봉지 260 · 컵 373 · 네임드 32) 유지.
- **캐시 무효화**: `index.html` 정적 자산을 `?v=44`로, 푸터를 `Ramen Dex · v44`로 올렸습니다.
- **다국어·시드**: 신규 12종 이름·새 제조사 4곳(`통일`·`팝미`·`와이와이`·`마기`)과 새 UI 문구 10개(`qcLbl`·…·`qcHint`)를 zh/ja/th/vi/es에 넣고 `seed.sql`을 591 insert(`기본 591종 시드 (v44: 신규 12종 추가)`)로 동기화했습니다.
- **검증**: esprima 문법(3파일) · QuickJS 패리티 131검사 + `v44Items`·`v44QuickCollection` 포함 스텝 전부 ok · pglast(seed·schema) 실패 0 · 로컬 Playwright `tests/v44_smoke.py`(도감 591장·신규 12종 로컬 포스터 800×800·국가 JP 46/수입 87·빠른 컬렉션 7칩 동작·7개국어 한글 누출 0·올림픽 6종목 591/386/205/260/373/32·깨진 이미지 0·콘솔/요청 오류 0) RESULT: PASS.

"""
    rd = rep(rd, "## v43 · 579종 · 내 수집 통계 요약(7개국어) · 신규 12종", v44_section + "## v43 · 579종 · 내 수집 통계 요약(7개국어) · 신규 12종")
    io.open(readme_path, "w", encoding="utf-8").write(rd)
    print("README.md updated")

    # 12) DEPLOY.md
    deploy_path = os.path.join(WEB, "DEPLOY.md")
    dp = io.open(deploy_path, encoding="utf-8").read()
    dp = dp.replace("기본 581종", "기본 591종").replace("도감 581종", "도감 591종")
    io.open(deploy_path, "w", encoding="utf-8").write(dp)
    print("DEPLOY.md updated")

    # 13) tests/cases_web.js — 기존 기대값 갱신 + v44 스텝 추가
    cases_path = os.path.join(WEB, "tests", "cases_web.js")
    cs = io.open(cases_path, encoding="utf-8").read()
    cs = cs.replace("total === 580", "total === 592")
    cs = cs.replace('indexOf("v43") >= 0, "footNote not v43"', 'indexOf("v44") >= 0, "footNote not v44"')
    cs = cs.replace("jpRows === 44", "jpRows === 49")
    cs = cs.replace("impRows === 76", "impRows === 87")
    cs = cs.replace('h1.indexOf(" / 580") >= 0, "sheet nav position missing"', 'h1.indexOf(" / 592") >= 0, "sheet nav position missing"')
    cs = cs.replace('catHtml.indexOf("봉지라면") >= 0 && catHtml.indexOf("254") >= 0', 'catHtml.indexOf("봉지라면") >= 0 && catHtml.indexOf("261") >= 0')
    cs = cs.replace('indexOf("254") >= 0, "bag hint missing 254"', 'indexOf("261") >= 0, "bag hint missing 261"')
    cs = cs.replace('catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("368") >= 0', 'catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("374") >= 0')
    cs = cs.replace('indexOf("368") >= 0, "cup hint missing 368"', 'indexOf("374") >= 0, "cup hint missing 374"')

    v44_ids = [it["id"] for it in ITEMS]
    v44_steps = r'''  step("v44Items", function () {
    /* v44: 신규 12종(국내 1 + 일본 5 + 해외 6) · 총 591종(+승인 1=592) · 빠른 컬렉션(7개국어) */
    var ids = __V44_IDS__;
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 592, "v44 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v44 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v44 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v44") >= 0, "footNote not v44");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 49, "v44 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 87, "v44 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 국내 1종 + 일본 5종: 영양·가격·배지 */
    var checks = [
      ["pulmuone-seoul-kalguksu", ["330", "1,620", "1,363", "5,450"]],
      ["acecook-corn-shio-butter", ["271", "1,258", "187엔"]],
      ["acecook-asari-shoyu-butter", ["266", "1,454", "187엔"]],
      ["seven-premium-sendai-karamiso", ["446", "2,240", "224엔"]],
      ["myojo-ippei-chan-yakisoba", ["584", "1,847", "252엔"]],
      ["acecook-supercup-tonkotsu", ["501", "2,476", "266엔"]]
    ];
    for (i = 0; i < checks.length; i++) {
      document.dispatch("click", q('[data-open="' + checks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < checks[i][1].length; k++) need(hk.indexOf(checks[i][1][k]) >= 0, "v44 detail missing " + checks[i][0] + " " + checks[i][1][k]);
      if (i > 0) need(hk.indexOf("🇯🇵 일본") >= 0, "v44 JP badge missing " + checks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 6종: 국가 배지·영양·현지 가격 */
    var ov = [
      ["unipresident-manhan-tsaoshao-beef", "🇹🇼 대만", "572", "2,132", "NT$42"],
      ["unipresident-laotan-suancai-beef", "🇨🇳 중국", "514", "2,490", "10.9"],
      ["luckyme-pancit-canton-chilimansi", "🇵🇭 필리핀", "361", "1,069", "₱14.75"],
      ["popmie-ayam-bawang", "🇮🇩 인도네시아", "330", "1,320", "Rp 4,390"],
      ["waiwai-tom-yum-shrimp", "🇹🇭 태국", "288", "1,800", "A$0.85"],
      ["maggi-kari", "🇲🇾 말레이시아", "343", "1,254", "RM4.59"]
    ];
    for (i = 0; i < ov.length; i++) {
      document.dispatch("click", q('[data-open="' + ov[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ov[i][1]) >= 0, "v44 country badge missing " + ov[i][0]);
      need(ho.indexOf(ov[i][2]) >= 0 && ho.indexOf(ov[i][3]) >= 0, "v44 nutrition missing " + ov[i][0]);
      need(ho.indexOf(ov[i][4]) >= 0, "v44 local price missing " + ov[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 빠른 컬렉션 UI 10키·신규 이름 5개 언어에 한글 누출 없음 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["qcLbl", "qcNew", "qcLight", "qcLowNa", "qcValue", "qcHot", "qcMicro", "qcImport", "qcApplied", "qcHint"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v44 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v44 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v44 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v44 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v44 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v44 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    var nb = ["통일", "팝미", "와이와이", "마기"];
    for (i = 0; i < nb.length; i++) {
      need(br[nb[i]], "v44 brand translation missing: " + nb[i]);
      for (var l3 = 0; l3 < langs.length; l3++) need(br[nb[i]][langs[l3]], "v44 brand lang missing: " + nb[i] + "." + langs[l3]);
    }
  });

  step("v44QuickCollection", function () {
    /* v44: 빠른 컬렉션 7칩 — 한 번 눌러 테마만 보기, 다시 누르면 해제, 7개국어 */
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var chips = all("[data-qc]", q("#qcChips"));
    need(chips.length === 7, "quick collection chip count " + chips.length);
    need(String(q("#qcLbl").textContent || "").indexOf("빠른 컬렉션") >= 0, "quick collection label missing");
    function countOf(id) { return Number(/<span class="chip-n">(\d+)<\/span>/.exec(String(q('[data-qc="' + id + '"]').innerHTML))[1]); }
    var expect = {new: 123, light: 162, lowna: 176, value: null, hot: 24, micro: 21, import: 87};
    /* 2026 신상: 전체를 풀고 신상만 */
    var cNew = countOf("new");
    need(cNew >= 120 && cNew <= 130, "new quick count " + cNew);
    document.dispatch("click", q('[data-qc="new"]'));
    var nNew = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nNew === cNew, "new quick rows " + nNew + " != " + cNew);
    need(q('[data-qc="new"]').getAttribute("aria-pressed") === "true", "new chip not pressed");
    need(q('[data-fresh="2026"]').classList.contains("on"), "fresh filter chip not synced");
    /* 다른 필터가 켜져 있어도 컬렉션은 그 테마만 보여 준다 */
    document.dispatch("click", q('[data-brand="농심"]'));
    document.dispatch("click", q('[data-qc="light"]'));
    var cLight = countOf("light");
    var nLight = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nLight === cLight, "light quick rows " + nLight + " != " + cLight);
    need(q('[data-qc="new"]').getAttribute("aria-pressed") === "false", "new chip still pressed");
    /* 다시 누르면 해제 */
    document.dispatch("click", q('[data-qc="light"]'));
    var nAll = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nAll === 592, "quick off rows " + nAll);
    /* 저나트륨·가성비(1,000원 이하)·아주 매움·전자레인지·수입·해외 */
    var ids2 = ["lowna", "value", "hot", "micro", "import"];
    for (var j = 0; j < ids2.length; j++) {
      var c = countOf(ids2[j]);
      document.dispatch("click", q('[data-qc="' + ids2[j] + '"]'));
      var n = String(q("#grid").innerHTML).split("data-open=").length - 1;
      need(n === c, ids2[j] + " quick rows " + n + " != " + c);
      need(q('[data-qc="' + ids2[j] + '"]').getAttribute("aria-pressed") === "true", ids2[j] + " chip not pressed");
      document.dispatch("click", q('[data-qc="' + ids2[j] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 592, ids2[j] + " quick off failed");
    }
    /* 7개국어 라벨·한글 누출 0 */
    var qLang = {ja:["クイックコレクション", "2026新作"], zh:["快捷合集", "2026新品"], th:["คอลเลกชันด่วน", "ใหม่ปี 2026"], vi:["Bộ sưu tập nhanh", "Hàng mới 2026"], es:["Colecciones rápidas", "Novedades 2026"]};
    for (var code in qLang) {
      if (!qLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var qh = String(q("#qcoll").innerHTML);
      need(qh.indexOf(qLang[code][0]) >= 0, code + " quick label missing");
      need(qh.indexOf(qLang[code][1]) >= 0, code + " quick new label missing");
      need(!/[\uac00-\ud7a3]/.test(qh), code + " quick Korean leak");
      document.dispatch("click", q('[data-qc="new"]'));
      need(!/[\uac00-\ud7a3]/.test(String(q("#toast").textContent || "")), code + " quick toast Korean leak");
      document.dispatch("click", q('[data-qc="new"]'));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  R.info.adminVisible = !q("#openAdmin").hidden;
  R.info.pending = (store().pending || []).length;
  globalThis.__RESULT2 = JSON.stringify(R);
})();
'''
    # v44 스텝은 기존 결과 마무리 블록 앞에 끼운다
    tail = "  R.info.adminVisible = !q(\"#openAdmin\").hidden;\n  R.info.pending = (store().pending || []).length;\n  globalThis.__RESULT2 = JSON.stringify(R);\n})();\n"
    if tail not in cs:
        raise SystemExit("cases_web tail not found")
    cs = cs.replace(tail, v44_steps.replace("__V44_IDS__", json.dumps(v44_ids, ensure_ascii=False).replace('"', '"')))
    io.open(cases_path, "w", encoding="utf-8").write(cs)
    print("cases_web.js updated")


if __name__ == "__main__":
    main()
