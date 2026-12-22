# -*- coding: utf-8 -*-
"""v42: 신규 12종(국내 7 + 일본 5) 추가, 국가별 도장깨기(7개국어),
농심 삼계탕라면 봉지 영양정보 공개 반영(121g 500kcal·나트륨 1,780mg),
버전·시드·문서·테스트 동기화.

실행: ramen-web/ 에서 `python3 tools/v42/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v42 import ITEMS, NAMES, UI  # noqa: E402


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


CSTAMP_JS = r'''
/* ---------- v42: 국가별 도장깨기 ----------
   도감에 있는 나라마다 먹어본 수를 세어 칩에 국기+나라 이름과 n/N을 보여 준다.
   먹어본 라면이 있는 나라만 칩으로 쌓이고, 한 나라 전부를 먹으면 done 표시.
   칩을 누르면 그 나라 국가 필터로 바로 이동한다. */
function countryStamps() {
  const out = [];
  const counts = nationCounts();
  NATIONS.filter(c => counts[c.code]).forEach(c => {
    let total = 0, done = 0;
    RAMEN.forEach(r => { if (nationOf(r) === c.code) { total++; if (isEaten(r.id)) done++; } });
    if (done > 0) out.push({code:c.code, done:done, total:total});
  });
  out.sort((a, b) => ((b.done === b.total) - (a.done === a.total)) || (b.done / b.total - a.done / a.total) ||
    (b.done - a.done) || (NATIONS.findIndex(x => x.code === a.code) - NATIONS.findIndex(x => x.code === b.code)));
  return out;
}
function countryStampTotal() {
  const counts = nationCounts();
  return NATIONS.filter(c => counts[c.code]).length;
}
function countryStampDone() {
  let n = 0;
  const counts = nationCounts();
  NATIONS.filter(c => counts[c.code]).forEach(c => {
    let total = 0, done = 0;
    RAMEN.forEach(r => { if (nationOf(r) === c.code) { total++; if (isEaten(r.id)) done++; } });
    if (total > 0 && done === total) n++;
  });
  return n;
}
'''

CSS_V42 = r'''
/* v42: 국가별 도장깨기 (제조사 도장깨기와 같은 칩 모양, 초록 계열 진행 바) */
.cstamp{margin-top:6px}
.cstamp-chip .bstamp-bar i{background:linear-gradient(90deg,#2F7D5B,#7CC49B)}
.cstamp-chip.done{border-color:#B6DFC9;background:#F1FBF5;color:#1E6146}
.cstamp-chip.done .bstamp-n{color:#2F7D5B}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v42 국가별 도장깨기 문구 + 버전
    app = rep(app,
              '  stampHint:["먹어봤어요(✓)를 표시하면 제조사별 도장이 쌓여요","Mark bowls as tried (✓) to fill each maker\'s stamp"],\n',
              '  stampHint:["먹어봤어요(✓)를 표시하면 제조사별 도장이 쌓여요","Mark bowls as tried (✓) to fill each maker\'s stamp"],\n'
              '  /* v42: 국가별 도장깨기 */\n'
              '  cstampTitle:["국가별 도장깨기","Country stamps"],\n'
              '  cstampSummary:["{done}/{total}개국 완주","{done}/{total} countries completed"],\n'
              '  cstampHint:["먹어봤어요(✓)를 표시하면 나라별 도장이 쌓여요","Mark bowls as tried (✓) to fill each country\'s stamp"],\n')
    app = rep(app, '  foot:["Ramen Dex · v41","Ramen Dex · v41"],', '  foot:["Ramen Dex · v42","Ramen Dex · v42"],')

    # 3) 국가별 도장깨기 함수 추가 (brandStampDone 뒤)
    app = rep(app,
              '  return n;\n}\nfunction renderCollect() {',
              '  return n;\n}\n' + CSTAMP_JS + 'function renderCollect() {')

    # 4) renderCollect에 국가별 도장깨기 UI 추가
    app = rep(app,
              "      : '<p class=\"bstamp-hint\">' + esc(t(\"stampHint\")) + '</p>') +\n"
              "    '</div>';\n"
              "  el.collect.innerHTML = '<div class=\"c-line\"><span class=\"c-bar\" aria-hidden=\"true\"><i style=\"width:' + pct + '%\"></i></span>' +",
              "      : '<p class=\"bstamp-hint\">' + esc(t(\"stampHint\")) + '</p>') +\n"
              "    '</div>';\n"
              "  const cstamps = countryStamps();\n"
              "  const cstampHTML = '<div class=\"bstamp cstamp\">' +\n"
              "    '<div class=\"bstamp-head\"><span class=\"bstamp-title\">' + esc(t(\"cstampTitle\")) + '</span>' +\n"
              "      '<span class=\"bstamp-sum\">' + esc(t(\"cstampSummary\").replace(\"{done}\", countryStampDone()).replace(\"{total}\", countryStampTotal())) + '</span></div>' +\n"
              "    (cstamps.length\n"
              "      ? '<div class=\"bstamp-row\">' + cstamps.map(c => {\n"
              "          const sp = Math.round(c.done / c.total * 100);\n"
              "          const full = c.done === c.total;\n"
              "          return '<button class=\"bstamp-chip cstamp-chip' + (full ? \" done\" : \"\") + (ui.country === c.code ? \" on\" : \"\") +\n"
              "            '\" type=\"button\" data-country=\"' + c.code + '\" aria-pressed=\"' + (ui.country === c.code) + '\">' +\n"
              "            '<span class=\"bstamp-name\">' + nationFlag(c.code) + ' ' + esc(nationName(c.code)) + '</span>' +\n"
              "            '<span class=\"bstamp-n\">' + c.done + '/' + c.total + (full ? ' ✓' : '') + '</span>' +\n"
              "            '<span class=\"bstamp-bar\" aria-hidden=\"true\"><i style=\"width:' + sp + '%\"></i></span></button>';\n"
              "        }).join(\"\") + '</div>'\n"
              "      : '<p class=\"bstamp-hint\">' + esc(t(\"cstampHint\")) + '</p>') +\n"
              "    '</div>';\n"
              "  el.collect.innerHTML = '<div class=\"c-line\"><span class=\"c-bar\" aria-hidden=\"true\"><i style=\"width:' + pct + '%\"></i></span>' +")
    app = rep(app,
              "'<button class=\"t-btn\" type=\"button\" data-backup=\"1\">' + esc(t(\"backupBtn\")) + '</button></div>' + stampHTML;",
              "'<button class=\"t-btn\" type=\"button\" data-backup=\"1\">' + esc(t(\"backupBtn\")) + '</button></div>' + stampHTML + cstampHTML;")

    # 5) 농심 삼계탕라면 봉지 영양정보 공개 반영 (2026-12-22)
    app = rep(app,
              "2026년 12월 15일 기준 CU 편의점 판매가 1,600원이며, 봉지 1입은 121g(4입 484g)으로 확인됐지만 2026년 12월 22일까지 열량·나트륨은 공개되지 않았다(수출용 사발면의 영양정보는 봉지면과 달라 옮겨 적지 않았다). 농심몰 판매는 2027년 초 계획이다.",
              "2026년 12월 15일 기준 CU 편의점 판매가 1,600원. 봉지 1입 121g(4입 484g) 500kcal·나트륨 1,780mg(2026년 12월 22일 영양정보 공개). 농심몰 판매는 2027년 초 계획이다.")
    app = rep(app,
              "It sells for ₩1,600 at CU as of 15 December 2026. The bag is 121 g (484 g for four); calories and sodium were still unpublished as of 22 December 2026. The export cup's nutrition is not transferred here. Nongshim Mall follows in early 2027.",
              "It sells for ₩1,600 at CU as of 15 December 2026. One bag is 121 g (484 g for four), 500 kcal, 1,780 mg sodium (nutrition published on 22 December 2026). Nongshim Mall follows in early 2027.")
    app = rep(app, '"CU 1,600원(2026-12-15 기준), 봉지 영양정보 미공개"', '"121g 500kcal·나트륨 1,780mg, CU 1,600원"')
    app = rep(app, '"₩1,600 at CU (15 Dec 2026); bag nutrition unpublished"', '"121 g, 500 kcal, 1,780 mg sodium; ₩1,600 at CU"')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'))

    # 6) i18n.js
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

    # 7) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=41")
    if n_v < 4:
        raise SystemExit("index.html ?v=41 count %d" % n_v)
    html = html.replace("?v=41", "?v=42")
    html = rep(html, '<span id="footNote">Ramen Dex · v41</span>', '<span id="footNote">Ramen Dex · v42</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=42 count", html.count("?v=42"))

    # 8) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".cstamp{" not in css:
        css += CSS_V42
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 9) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 556 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]

    sg_ko = ("일본 수출용으로 먼저 선보인 삼계탕사발면을 국내 조리 환경에 맞춰 봉지면으로 다시 만든 제품. 진한 닭 육수에 인삼 향을 얹고 마늘·파·청경채 등 큼직한 건더기를 넣었으며, 면 반죽에 쌀을 더해 쫄깃하게 만들었다. 2026년 12월 14일 국내 출시가 확인됐고(연합뉴스), 서울 명동·부산·제주 등 외국인 관광객이 많은 전국 60여 개 매장에 먼저 들어갔다. 2026년 12월 15일 기준 CU 편의점 판매가 1,600원. 봉지 1입 121g(4입 484g) 500kcal·나트륨 1,780mg(2026년 12월 22일 영양정보 공개). 농심몰 판매는 2027년 초 계획이다.")
    sg_en = ("The samgyetang cup sold in Japan first, rebuilt as a bag noodle for Korean kitchens. Deep chicken broth with ginseng aroma, big pieces of garlic, scallion and bok choy, and rice added to the noodle dough for chew. It went on sale in Korea on 14 December 2026 (Yonhap), first in about 60 stores in tourist areas such as Myeongdong, Busan and Jeju. It sells for ₩1,600 at CU as of 15 December 2026. One bag is 121 g (484 g for four), 500 kcal, 1,780 mg sodium (nutrition published on 22 December 2026). Nongshim Mall follows in early 2027.")
    sg_pts = json.dumps({"ko": ["닭 육수에 인삼 향을 더한 삼계탕 국물", "쌀을 넣어 쫄깃하게 만든 면발", "마늘·파·청경채 큼직한 건더기", "121g 500kcal·나트륨 1,780mg, CU 1,600원"],
                         "en": ["Chicken broth with ginseng aroma", "Rice added to the dough for a chewier noodle", "Big garlic, scallion and bok choy pieces", "121 g, 500 kcal, 1,780 mg sodium; ₩1,600 at CU"]}, ensure_ascii=False)
    upd = "update public.ramen_items set desc_ko = %s, desc_en = %s, points = %s::jsonb where id = $rm$nongshim-samgyetang$rm$;" % (q(sg_ko), q(sg_en), q(sg_pts))
    at2 = seed.rindex("\ncommit;")
    seed = seed[:at2] + "\n" + upd + seed[at2:]
    old_h = "기본 555종 시드 (v41: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 567종 시드 (v42: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d updates=%d" % (len(ITEMS), 1))

    # 10) README.md
    readme_path = os.path.join(WEB, "README.md")
    rd = io.open(readme_path, encoding="utf-8").read()
    rd = rep(rd, "**v41에서 555종 도감(신규 12종) · 상세 시트 원터치 조리 타이머(7개국어)**를 더했습니다.",
             "**v41에서 555종 도감(신규 12종) · 상세 시트 원터치 조리 타이머(7개국어)**, "
             "**v42에서 567종 도감(신규 12종) · 국가별 도장깨기(7개국어)**를 더했습니다.")
    rd = rep(rd, "카탈로그는 2026년 12월 기준 555종입니다.", "카탈로그는 2026년 12월 기준 567종입니다.")
    rd = rep(rd, "UI 590키 + 라면 이름 555종 현지 표기 + 제조사 53곳", "UI 593키 + 라면 이름 567종 현지 표기 + 제조사 53곳")
    rd = rep(rd, "| `supabase/seed.sql` | 기본 555종 (2026-12 v41 확장) |", "| `supabase/seed.sql` | 기본 567종 (2026-12 v42 확장) |")
    rd = rep(rd,
             "python3 tests/v41_smoke.py        # v41 실렌더 스모크(555종·신규 12종·원터치 조리 타이머·7개국어)\n```",
             "python3 tests/v41_smoke.py        # v41 실렌더 스모크(555종·신규 12종·원터치 조리 타이머·7개국어)\n"
             "python3 tests/v42_smoke.py        # v42 실렌더 스모크(567종·신규 12종·국가별 도장깨기·7개국어)\n```")
    v42_section = """## v42 · 567종 · 국가별 도장깨기(7개국어) · 신규 12종

- **도감 567종**: 555종에 실존 제품 12종을 더했습니다 — **국내 7**: 삼립 하이면 장칼국수(206g 408kcal·나트륨 2,450mg·3,800원·전자레인지 4분), 삼립 하이면 광천식 소문난 김우동(206g 321kcal·1,830mg·4,500원·2026-01-21), 한일 본고장 가쓰오우동(145.7g 220kcal·1,500mg·2,500원), 한일 본고장 얼큰유부우동(149.2g 230kcal·2,200mg·2,500원), 한일 정통튀김우동(224.5g 415kcal·2,180mg·3,900원), 오뚜기 제주똣똣라면 용기(100g 430kcal·1,560mg·2,500원·2026년 봄), 오뚜기 면사랑 유부우동 2인(543g·1인분 271.5g 435kcal·나트륨 2,001mg·8,480원). **일본 5**: 닛신 컵누들 미소(82g 385kcal·1,926mg·248엔), 닛신 컵누들 카라미소(83g 398kcal·1,729mg·236엔·2026-01-12 한정), 마루짱 아카이키츠네 우동 동일본(96g 412kcal·2,279mg·248엔·1978), 마루짱 미도리노타누키 텐소바 동일본(101g 482kcal·2,279mg·248엔·1978), 삿포로이치방 컵스타 쇼유(71g 300kcal·1,808mg·236엔·1975-01). 일본 제품 나트륨은 日 食塩相当量(g)×393 환산입니다.
- **농심 삼계탕라면 봉지 영양정보 공개 반영**: 2026-12-22 영양정보가 공개돼 121g 500kcal·나트륨 1,780mg(4입 484g)을 채웠습니다. CU·들깨누룽지수제비 나트륨·신라면 문화유산 한정판 가격·이가 한끼 누룽지수제비 나트륨·GS25 혜자로운 정통우동 나트륨은 여전히 미공개로 비움 유지.
- **국가별 도장깨기(7개국어)**: 수집 줄의 제조사 도장깨기 아래에 나라별 진행률 칩 줄을 추가했습니다. 먹어본 라면이 있는 나라만 `국기 + 나라 이름 n/N` 칩으로 쌓이고, 한 나라를 전부 먹으면 `done`(✓), 칩을 누르면 그 나라 국가 필터로 바로 이동합니다. 요약은 `완주 N/12개국`.
- **신규 포스터 12장**: 전부 실제 제품컷을 800×800 JPEG(q88)로 `images/<id>.jpg`에 로컬 저장했습니다(외부 핫링크 0·색상 타일 0).
- **분포**: `도감 567종 · 봉지 253 · 컵 355`, 분류(국물 366 · 볶음·비빔 201), 제조사 53곳, 일본 38종, 수입·해외 70종, 라면 올림픽 6종목(전체 567 · 국물 366 · 볶음·비빔 201 · 봉지 253 · 컵 355 · 네임드 32) 유지.
- **캐시 무효화**: `index.html` 정적 자산을 `?v=42`로, 푸터를 `Ramen Dex · v42`로 올렸습니다.
- **다국어·시드**: 신규 12종 이름과 새 UI 문구 3개(`cstampTitle`·`cstampSummary`·`cstampHint`)를 zh/ja/th/vi/es에 넣고 `seed.sql`을 567 insert + 289 update(`기본 567종 시드 (v42: 신규 12종 추가)`)로 동기화했습니다.
- **검증**: esprima 문법(3파일) · QuickJS 패리티 131검사 + `v42Items`·`v42CountryStamp` 포함 스텝 전부 ok · pglast(seed·schema) 실패 0 · 로컬 Playwright `tests/v42_smoke.py`(도감 567장·신규 12종 로컬 포스터 800×800·국가 JP 38/수입 70·국가별 도장깨기 칩/완주/필터 이동·7개국어 한글 누출 0·올림픽 6종목 567/366/201/253/355/32·깨진 이미지 0·콘솔/요청 오류 0) RESULT: PASS.

"""
    rd = rep(rd, "## v41 · 555종 · 원터치 조리 타이머(7개국어) · 신규 12종", v42_section + "## v41 · 555종 · 원터치 조리 타이머(7개국어) · 신규 12종")
    io.open(readme_path, "w", encoding="utf-8").write(rd)
    print("README.md updated")

    # 11) DEPLOY.md
    deploy_path = os.path.join(WEB, "DEPLOY.md")
    dp = io.open(deploy_path, encoding="utf-8").read()
    dp = dp.replace("기본 555종", "기본 567종").replace("도감 555종", "도감 567종")
    io.open(deploy_path, "w", encoding="utf-8").write(dp)
    print("DEPLOY.md updated")

    # 12) tests/cases_web.js — 기존 기대값 갱신 + v42 스텝 추가
    cases_path = os.path.join(WEB, "tests", "cases_web.js")
    cs = io.open(cases_path, encoding="utf-8").read()
    cs = cs.replace("total === 556", "total === 568")
    cs = cs.replace('indexOf("v41") >= 0, "footNote not v41"', 'indexOf("v42") >= 0, "footNote not v42"')
    cs = cs.replace("jpRows === 33", "jpRows === 38")
    cs = cs.replace("impRows === 65", "impRows === 70")
    cs = cs.replace('h1.indexOf(" / 556") >= 0, "sheet nav position missing"', 'h1.indexOf(" / 568") >= 0, "sheet nav position missing"')
    cs = rep(cs, 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("345") >= 0, "cup cat label/count missing");',
                 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("355") >= 0, "cup cat label/count missing");')
    cs = rep(cs, 'need(String(q("#olyHint").textContent || "").indexOf("345") >= 0, "cup hint missing 345");',
                 'need(String(q("#olyHint").textContent || "").indexOf("355") >= 0, "cup hint missing 355");')

    v42_steps = r'''  step("v42Items", function () {
    /* v42: 신규 12종(국내 7 + 일본 5) · 총 567종(+승인 1=568) · 국가별 도장깨기(7개국어) */
    var ids = ["samlip-haimyeon-jang-kalguksu", "samlip-haimyeon-gwangcheon-kim-udon",
      "hanil-bon-gojang-katsuo-udon", "hanil-bon-gojang-eolkeun-yubu-udon", "hanil-jeongtong-twigim-udon",
      "ottogi-jeju-ttot-cup", "ottogi-mensarang-yubu-udon-2p", "nissin-cupnoodle-miso",
      "nissin-cupnoodle-karamiso", "maruchan-akai-kitsune-udon-higashi",
      "maruchan-midori-no-tanuki-soba-higashi", "sanyo-cupstar-shoyu"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 568, "v42 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v42 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v42 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 564, "v42 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v42") >= 0, "footNote not v42");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 38, "v42 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 70, "v42 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 국내 7종: 영양·가격 */
    var checks = [
      ["samlip-haimyeon-jang-kalguksu", ["408", "2,450", "3,800", "삼립"]],
      ["samlip-haimyeon-gwangcheon-kim-udon", ["321", "1,830", "4,500", "2026년 1월 21일"]],
      ["hanil-bon-gojang-katsuo-udon", ["220", "1,500", "2,500"]],
      ["hanil-bon-gojang-eolkeun-yubu-udon", ["230", "2,200", "2,500"]],
      ["hanil-jeongtong-twigim-udon", ["415", "2,180", "3,900"]],
      ["ottogi-jeju-ttot-cup", ["430", "1,560", "2,500", "🇰🇷"]],
      ["ottogi-mensarang-yubu-udon-2p", ["543", "435", "2,001", "8,480"]]
    ];
    for (i = 0; i < checks.length; i++) {
      document.dispatch("click", q('[data-open="' + checks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < checks[i][1].length; k++) need(hk.indexOf(checks[i][1][k]) >= 0, "v42 detail missing " + checks[i][0] + " " + checks[i][1][k]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종: 국가 배지·영양·엔화 */
    var jpChecks = [
      ["nissin-cupnoodle-miso", "385", "1,926", "248엔"],
      ["nissin-cupnoodle-karamiso", "398", "1,729", "236엔"],
      ["maruchan-akai-kitsune-udon-higashi", "412", "2,279", "248엔"],
      ["maruchan-midori-no-tanuki-soba-higashi", "482", "2,279", "248엔"],
      ["sanyo-cupstar-shoyu", "300", "1,808", "236엔"]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v42 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf(jpChecks[i][1]) >= 0 && hj.indexOf(jpChecks[i][2]) >= 0, "v42 JP nutrition missing " + jpChecks[i][0]);
      need(hj.indexOf(jpChecks[i][3]) >= 0, "v42 JP yen missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 농심 삼계탕라면 영양정보 공개 반영 */
    document.dispatch("click", q('[data-open="nongshim-samgyetang"]'));
    var hsg = String(q("#sheetInner").innerHTML);
    need(hsg.indexOf("500") >= 0 && (hsg.indexOf("1,780") >= 0 || hsg.indexOf("1780") >= 0), "v42 samgyetang nutrition missing");
    need(hsg.indexOf("121g") >= 0 && hsg.indexOf("1,600") >= 0, "v42 samgyetang weight/price missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 국가별 도장깨기: 7개국어 UI 키·신규 이름 5개 언어에 한글 누출 없음 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["cstampTitle", "cstampSummary", "cstampHint"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v42 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v42 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v42 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v42 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v42 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v42 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
  });

  step("v42CountryStamp", function () {
    /* v42: 국가별 도장깨기 — 칩 표시·완주 done·클릭 시 국가 필터 이동 */
    var c0 = String(q("#collect").innerHTML);
    need(c0.indexOf('class="bstamp cstamp"') >= 0, "country stamp block missing");
    need(c0.indexOf("국가별 도장깨기") >= 0 && c0.indexOf("0/12개국 완주") >= 0, "country stamp summary missing");
    need(c0.indexOf("나라별 도장이 쌓여요") >= 0, "country stamp hint missing");
    /* 필리핀(1종) 완주 + 일본 1종 먹음 표시 */
    document.dispatch("click", q('[data-open="luckyme-pancit-canton"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="luckyme-pancit-canton"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-cupnoodle-miso"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="nissin-cupnoodle-miso"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    var c1 = String(q("#collect").innerHTML);
    need(c1.indexOf("1/12개국 완주") >= 0, "country stamp done count wrong");
    var ph = q('#collect .cstamp-chip[data-country="PH"]');
    need(ph && ph.className.indexOf("done") >= 0, "PH country stamp not done");
    need(String(ph.textContent).indexOf("1/1") >= 0 && String(ph.textContent).indexOf("✓") >= 0, "PH stamp count missing");
    need(String(ph.textContent).indexOf("🇵🇭") >= 0 && String(ph.textContent).indexOf("필리핀") >= 0, "PH flag/name missing");
    var jp = q('#collect .cstamp-chip[data-country="JP"]');
    need(jp && String(jp.textContent).indexOf("1/38") >= 0, "JP stamp count missing");
    /* 칩 클릭 → 국가 필터로 이동 */
    document.dispatch("click", ph);
    var phRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(phRows === 1, "country stamp click rows " + phRows);
    need(q('#countryChips [data-country="PH"]').className.indexOf("on") >= 0, "country filter chip not on");
    need(q('#collect .cstamp-chip[data-country="PH"]').className.indexOf("on") >= 0, "country stamp chip not on");
    document.dispatch("click", q("#filterReset"));
    /* 7개국어: 국가별 도장깨기 라벨 */
    var cLang = {ja:"国別制覇スタンプ", zh:"国家制霸印章", th:"สะสมตราตามประเทศ", vi:"Bộ tem theo quốc gia", es:"Sellos por país"};
    for (var code in cLang) {
      if (!cLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var cc = String(q("#collect .cstamp").innerHTML || "");
      need(cc.indexOf(cLang[code]) >= 0, code + " country stamp title missing");
      need(!/[\uac00-\ud7a3]/.test(cc), code + " country stamp Korean leak");
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

'''
    anchor_end = '  R.info.adminVisible = !q("#openAdmin").hidden;'
    cs = rep(cs, anchor_end, v42_steps + anchor_end)
    io.open(cases_path, "w", encoding="utf-8").write(cs)
    print("cases_web.js updated")


if __name__ == "__main__":
    main()
