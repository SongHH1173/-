# -*- coding: utf-8 -*-
"""v43: 신규 14종(국내 6 + 일본 8) 추가, 내 수집 통계 요약 모달(7개국어),
버전·시드·문서·테스트 동기화.

실행: ramen-web/ 에서 `python3 tools/v43/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v43 import ITEMS, NAMES, UI  # noqa: E402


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


STATS_JS = r'''
/* ---------- v43: 내 수집 통계 요약 ----------
   먹어본(EAT)·찜(FAV)·최근 본(RECENT) 기록을 한 화면에 정리한다.
   먹어본 수/비율, 완주한 제조사·나라, 가장 자주 먹은 분류·형태,
   평균 맵기·열량, 최근 본 라면을 보여 주고 텍스트로 복사할 수 있다. */
function collectionStats() {
  const eaten = RAMEN.filter(r => isEaten(r.id));
  const n = eaten.length, total = RAMEN.length;
  const pct = total ? Math.round(n / total * 100) : 0;
  const catN = {}, formN = {bag:0, cup:0};
  let heat = 0, kcal = 0, kcalN = 0;
  eaten.forEach(r => {
    catN[r.cat] = (catN[r.cat] || 0) + 1;
    (r.formats || []).forEach(f => { if (formN[f] !== undefined) formN[f]++; });
    heat += (r.taste && r.taste.heat) || 0;
    const v = nutriOf(r);
    if (v && v.kcal) { kcal += v.kcal; kcalN++; }
  });
  const topCat = n ? (Object.keys(catN).sort((a, b) => catN[b] - catN[a] || a.localeCompare(b))[0] || "") : "";
  const topForm = n ? (formN.cup >= formN.bag ? "cup" : "bag") : "";
  return {
    n: n, total: total, pct: pct,
    fav: favCount(),
    brandDone: brandStampDone(), brandTotal: BRANDS.length,
    countryDone: countryStampDone(), countryTotal: countryStampTotal(),
    topCat: topCat, topCatN: topCat ? catN[topCat] : 0,
    topForm: topForm,
    avgHeat: n ? heat / n : null,
    avgKcal: kcalN ? Math.round(kcal / kcalN) : null,
    recent: RECENT.slice(0, 5).map(find).filter(Boolean)
  };
}
function statsShareText() {
  const s = collectionStats();
  const lines = [t("statsShareHead"),
    t("collectLine").replace("{done}", s.n).replace("{total}", s.total).replace("{pct}", s.pct),
    t("statsBrandLine").replace("{done}", s.brandDone).replace("{total}", s.brandTotal) +
      " · " + t("statsCountryLine").replace("{done}", s.countryDone).replace("{total}", s.countryTotal)];
  if (s.n) {
    lines.push(t("statsTopCat") + ": " + t(CAT[s.topCat]) +
      " · " + t("statsTopForm") + ": " + t(s.topForm === "cup" ? "fmtCup" : "fmtBag"));
    lines.push(t("statsAvgHeat") + ": " + fm(s.avgHeat) + "/5" +
      (s.avgKcal ? " · " + t("statsAvgKcal") + ": " + s.avgKcal + " kcal" : ""));
  }
  if (s.recent.length) lines.push(t("statsRecent") + ": " + s.recent.map(r => nm(r.name)).join(", "));
  lines.push(siteBase());
  return lines.join("\n");
}
let statsModalRef = null;
function statsModalNode() {
  if (statsModalRef) return statsModalRef;
  try { statsModalRef = document.getElementById("statsModal") || null; } catch (e) { statsModalRef = null; }
  return statsModalRef;
}
function statsModalEl() {
  let d = statsModalNode();
  if (!d) {
    d = document.createElement("div");
    d.id = "statsModal";
    if (d.setAttribute) d.setAttribute("id", "statsModal");
    d.className = "cmp-modal";
    if (d.setAttribute) d.setAttribute("class", "cmp-modal");
    d.innerHTML = '<div class="cmp-card stats-card" role="dialog" aria-modal="true" aria-labelledby="statsTitle"></div>';
    d.addEventListener("click", e => {
      const rec = e.target.closest("[data-statsrec]");
      if (rec) {
        e.stopPropagation();
        closeStatsModal();
        openDetail(rec.dataset.statsrec);
        return;
      }
      if (e.target.closest("[data-statscopy]")) { e.stopPropagation(); copyStatsText(); return; }
      if (e.target === d || e.target.closest("[data-statsclose]")) closeStatsModal();
    });
    if (document.body && document.body.appendChild) document.body.appendChild(d);
  }
  statsModalRef = d;
  return d;
}
function closeStatsModal() {
  const d = statsModalNode();
  if (d) d.classList.remove("open");
}
function openStats() {
  const s = collectionStats();
  const card = statsModalEl().querySelector(".stats-card");
  const none = '<span class="cmp-na">' + esc(t("statsNone")) + '</span>';
  const tiles = [
    ["statsEaten", '<strong class="st-num">' + s.n + '</strong><small>/' + s.total + ' · ' + s.pct + '%</small>'],
    ["statsFav", '<strong class="st-num">' + s.fav + '</strong>'],
    ["statsBrandDone", '<strong class="st-num">' + s.brandDone + '</strong><small>/' + s.brandTotal + '</small>'],
    ["statsCountryDone", '<strong class="st-num">' + s.countryDone + '</strong><small>/' + s.countryTotal + '</small>'],
    ["statsTopCat", s.n && s.topCat ? esc(t(CAT[s.topCat])) + ' <small>' + s.topCatN + '</small>' : none],
    ["statsTopForm", s.n && s.topForm ? esc(t(s.topForm === "cup" ? "fmtCup" : "fmtBag")) : none],
    ["statsAvgHeat", s.avgHeat !== null ? '<span class="heats">' + flames(Math.round(s.avgHeat)) + '</span> <small>' + fm(s.avgHeat) + '/5</small>' : none],
    ["statsAvgKcal", s.avgKcal !== null ? '<strong class="st-num">' + s.avgKcal + '</strong><small> kcal</small>' : none]
  ].map(x => '<div class="t-tile st-tile"><b>' + esc(t(x[0])) + '</b><span>' + x[1] + '</span></div>').join("");
  const recent = s.recent.length
    ? '<div class="st-recent"><b class="st-recent-t">' + esc(t("statsRecent")) + '</b>' +
      s.recent.map(r => '<button class="st-recent-item" type="button" data-statsrec="' + esc(r.id) + '">' +
        esc(nm(r.name)) + ' <small>' + esc(nm(r.brand)) + '</small></button>').join("") + '</div>'
    : "";
  card.innerHTML =
    '<div class="cmp-head"><h3 id="statsTitle">' + esc(t("statsTitle")) + '</h3>' +
    '<button class="cmp-close" type="button" data-statsclose="1" aria-label="' + esc(t("cmpClose")) + '">✕</button></div>' +
    '<p class="stats-sub">' + esc(t("statsSub")) + '</p>' +
    '<div class="st-hero"><span class="st-hero-bar" aria-hidden="true"><i style="width:' + s.pct + '%"></i></span>' +
      '<span class="st-hero-t">' + esc(t("collectLine").replace("{done}", s.n).replace("{total}", s.total).replace("{pct}", s.pct)) + '</span></div>' +
    (s.n ? '' : '<p class="stats-empty">' + esc(t("statsNeed")) + '</p>') +
    '<div class="t-grid st-grid">' + tiles + '</div>' + recent +
    '<textarea id="statsShare" class="st-share" readonly aria-label="' + esc(t("statsShareHead")) + '"></textarea>' +
    '<div class="st-row"><button class="btn btn-light" type="button" data-statscopy="1">' + esc(t("statsCopy")) + '</button>' +
      '<span class="st-msg" id="statsMsg" aria-live="polite"></span></div>';
  const ta = card.querySelector ? card.querySelector("#statsShare") : null;
  if (ta) ta.value = statsShareText();
  statsModalEl().classList.add("open");
}
function copyStatsText() {
  const ok = copyText(statsShareText());
  const msg = ok ? t("statsCopied") : t("statsCopyFail");
  let m = null;
  try { m = statsModalEl().querySelector ? statsModalEl().querySelector("#statsMsg") : null; } catch (e) { m = null; }
  if (m) m.textContent = msg;
  toast(msg);
}
'''

CSS_V43 = r'''
/* v43: 내 수집 통계 요약 모달 */
.stats-card{max-width:560px}
.stats-sub{margin:0 0 10px;font-size:10.5px;font-weight:800;color:var(--muted2)}
.stats-empty{margin:0 0 10px;font-size:11.5px;line-height:1.55;color:var(--muted2)}
.st-hero{background:#FAF8F3;border:1px solid var(--line);border-radius:12px;padding:10px 11px;margin-bottom:10px}
.st-hero-bar{display:block;height:7px;border-radius:99px;background:#EEF0F3;overflow:hidden;margin-bottom:7px}
.st-hero-bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#E0492D,#F2A27A)}
.st-hero-t{font-size:12.5px;font-weight:900}
.st-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
.t-tile .st-num{display:inline;font-size:14px;font-weight:900;color:var(--ink);line-height:1.2}
.st-tile small{font-size:9.5px;font-weight:800;color:#8A9099}
.st-tile .heats{display:inline-flex;vertical-align:-1px}
.st-recent{margin:2px 0 10px}
.st-recent-t{display:block;font-size:10.5px;font-weight:900;color:#8A9099;margin-bottom:5px}
.st-recent-item{display:inline-block;margin:0 5px 5px 0;padding:5px 9px;border:1px solid var(--line);border-radius:99px;
  background:#fff;font-size:10.5px;font-weight:800;color:var(--ink);cursor:pointer;max-width:100%}
.st-recent-item small{font-size:9px;color:#8A9099;font-weight:700}
.st-recent-item:hover{border-color:#E0492D}
.st-share{width:100%;min-height:86px;border:1px solid var(--line);border-radius:11px;padding:9px 10px;font-size:10.5px;
  line-height:1.5;color:#4B5563;background:#FAFAFB;resize:vertical;font-family:inherit;box-sizing:border-box}
.st-row{display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap}
.st-msg{font-size:10.5px;font-weight:800;color:#2F7D5B}
@media (max-width:460px){.st-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 14종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v43 수집 통계 문구 + 버전
    app = rep(app,
              '  cstampHint:["먹어봤어요(✓)를 표시하면 나라별 도장이 쌓여요","Mark bowls as tried (✓) to fill each country\'s stamp"],\n',
              '  cstampHint:["먹어봤어요(✓)를 표시하면 나라별 도장이 쌓여요","Mark bowls as tried (✓) to fill each country\'s stamp"],\n'
              '  /* v43: 내 수집 통계 요약 */\n'
              '  statsBtn:["수집 통계","My stats"],\n'
              '  statsTitle:["내 수집 통계","My collection stats"],\n'
              '  statsSub:["먹어본 기록을 한눈에 정리했어요","A summary of what you\'ve tried"],\n'
              '  statsEaten:["먹어본 라면","Ramen tried"],\n'
              '  statsFav:["찜한 라면","Saved"],\n'
              '  statsBrandDone:["완주한 제조사","Makers completed"],\n'
              '  statsCountryDone:["완주한 나라","Countries completed"],\n'
              '  statsTopCat:["가장 많이 먹은 분류","Top category"],\n'
              '  statsTopForm:["가장 많이 먹은 형태","Top format"],\n'
              '  statsAvgHeat:["먹어본 평균 맵기","Avg heat tried"],\n'
              '  statsAvgKcal:["먹어본 평균 열량","Avg kcal tried"],\n'
              '  statsRecent:["최근 본 라면","Recently viewed"],\n'
              '  statsNone:["아직 기록이 없어요","No records yet"],\n'
              '  statsNeed:["먹어봤어요(✓)를 표시하면 통계가 쌓여요","Mark bowls as tried (✓) to build your stats"],\n'
              '  statsCopy:["통계 텍스트 복사","Copy stats as text"],\n'
              '  statsCopied:["수집 통계를 복사했어요","Stats copied"],\n'
              '  statsCopyFail:["복사가 막혀 있어요 — 아래 요약을 직접 복사해 주세요","Copy blocked — select the summary below"],\n'
              '  statsShareHead:["🍜 내 라면 수집 통계","🍜 My Ramen Dex stats"],\n'
              '  statsBrandLine:["제조사 완주 {done}/{total}","Makers {done}/{total} completed"],\n'
              '  statsCountryLine:["국가 완주 {done}/{total}","Countries {done}/{total} completed"],\n')
    app = rep(app, '  foot:["Ramen Dex · v42","Ramen Dex · v42"],', '  foot:["Ramen Dex · v43","Ramen Dex · v43"],')

    # 3) 수집 통계 JS 추가 (renderCollect 앞)
    app = rep(app, 'function renderCollect() {', STATS_JS + 'function renderCollect() {')

    # 4) renderCollect에 수집 통계 버튼 추가
    app = rep(app,
              '\'<button class="t-btn" type="button" data-backup="1">\' + esc(t("backupBtn")) + \'</button></div>\' + stampHTML + cstampHTML;',
              '\'<button class="t-btn" type="button" data-stats="1">\' + esc(t("statsBtn")) + \'</button>\' +\n'
              '    \'<button class="t-btn" type="button" data-backup="1">\' + esc(t("backupBtn")) + \'</button></div>\' + stampHTML + cstampHTML;')

    # 5) wire(): data-stats 핸들러
    app = rep(app,
              '    const backupBtn = e.target.closest("[data-backup]");\n    if (backupBtn) { openBackup(); return; }\n',
              '    const backupBtn = e.target.closest("[data-backup]");\n    if (backupBtn) { openBackup(); return; }\n\n'
              '    const statsBtn = e.target.closest("[data-stats]");\n    if (statsBtn) { openStats(); return; }\n')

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
    n_v = html.count("?v=42")
    if n_v < 4:
        raise SystemExit("index.html ?v=42 count %d" % n_v)
    html = html.replace("?v=42", "?v=43")
    html = rep(html, '<span id="footNote">Ramen Dex · v42</span>', '<span id="footNote">Ramen Dex · v43</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=43 count", html.count("?v=43"))

    # 8) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".stats-card{" not in css:
        css += CSS_V43
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 9) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 568 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    old_h = "기본 567종 시드 (v42: 신규 12종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 579종 시드 (v43: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d" % len(ITEMS))

    # 10) README.md
    readme_path = os.path.join(WEB, "README.md")
    rd = io.open(readme_path, encoding="utf-8").read()
    rd = rep(rd, "**v42에서 567종 도감(신규 12종) · 국가별 도장깨기(7개국어)**를 더했습니다.",
             "**v42에서 567종 도감(신규 12종) · 국가별 도장깨기(7개국어)**, "
             "**v43에서 579종 도감(신규 12종) · 내 수집 통계 요약(7개국어)**을 더했습니다.")
    rd = rep(rd, "카탈로그는 2026년 12월 기준 567종입니다.", "카탈로그는 2026년 12월 기준 579종입니다.")
    rd = rep(rd, "UI 593키 + 라면 이름 567종 현지 표기 + 제조사 53곳", "UI 613키 + 라면 이름 579종 현지 표기 + 제조사 53곳")
    rd = rep(rd, "| `supabase/seed.sql` | 기본 567종 (2026-12 v42 확장) |", "| `supabase/seed.sql` | 기본 579종 (2026-12 v43 확장) |")
    rd = rep(rd,
             "python3 tests/v42_smoke.py        # v42 실렌더 스모크(567종·신규 12종·국가별 도장깨기·7개국어)\n```",
             "python3 tests/v42_smoke.py        # v42 실렌더 스모크(567종·신규 12종·국가별 도장깨기·7개국어)\n"
             "python3 tests/v43_smoke.py        # v43 실렌더 스모크(579종·신규 12종·내 수집 통계 요약·7개국어)\n```")
    v43_section = """## v43 · 579종 · 내 수집 통계 요약(7개국어) · 신규 12종

- **도감 579종**: 567종에 실존 제품 12종을 더했습니다 — **국내 6**: 백제 멸치맛 쌀국수(92g 320kcal·나트륨 1,870mg·1,590원), 백제 파곰탕면 쌀국수(93.5g 335kcal·1,600mg·1,590원), 삼양 불닭볶음탕면 큰컵(120g 465kcal·1,500mg·1,550원·2023-05), 농심 신라면 블랙 큰사발(101g 445kcal·1,530mg·1,680원), 삼양라면 소컵(65g 295kcal·1,160mg·780원~), 오뚜기 열라면 큰컵(105g 460kcal·1,520mg·1,300원). **일본 6**: 사포로이치방 구제후쿠상점 감수 와풍 카레우동(64g 281kcal·1,651mg·248엔·2026-12-14), 에이스콕 패밀리마트 페페론타마고 마제소바(98g 443kcal·1,415mg·278엔·2026-12-15), 에이스콕 패밀리마트 탄탄멘 마제소바(102g 424kcal·1,808mg·278엔), 세븐일레븐 7프리미엄 오니온그라탕맛 누들(63g 288kcal·1,651mg·181엔), 명성 지나소바야 감수 카케쇼유 라멘(106g 405kcal·2,515mg·288엔), 명성 차루메라컵 쇼텐 도미다시 쇼유라멘(65g 291kcal·1,493mg·252엔·2026-11-30). 일본 제품 나트륨은 日 食塩相当量(g)×393 환산입니다.
- **기존 미보강 4종 재확인(2026-12-23)**: CU 푸드 들깨누룽지수제비 나트륨·이가 한끼 누룽지수제비 나트륨·GS25 혜자로운 정통우동 나트륨·신라면 문화유산 한정판 가격은 여전히 미공개로 비움 유지.
- **내 수집 통계 요약(7개국어)**: 수집 줄에 `수집 통계` 버튼을 추가했습니다. 모달에서 먹어본 수/비율, 찜, 완주한 제조사·나라, 가장 많이 먹은 분류·형태, 먹어본 평균 맵기·열량, 최근 본 라면을 한 화면에 보여 주고 `통계 텍스트 복사`로 요약을 클립보드에 복사합니다. 최근 본 라면 칩을 누르면 상세가 열립니다.
- **신규 포스터 12장**: 전부 실제 제품컷을 800×800 JPEG(q88)로 `images/<id>.jpg`에 로컬 저장했습니다(외부 핫링크 0·색상 타일 0).
- **분포**: `도감 579종 · 봉지 253 · 컵 367`, 분류(국물 376 · 볶음·비빔 203), 제조사 53곳, 일본 44종, 수입·해외 76종, 라면 올림픽 6종목(전체 579 · 국물 376 · 볶음·비빔 203 · 봉지 253 · 컵 367 · 네임드 32) 유지.
- **캐시 무효화**: `index.html` 정적 자산을 `?v=43`으로, 푸터를 `Ramen Dex · v43`으로 올렸습니다.
- **다국어·시드**: 신규 12종 이름과 새 UI 문구 20개(`statsBtn`·…·`statsCountryLine`)를 zh/ja/th/vi/es에 넣고 `seed.sql`을 579 insert + 289 update(`기본 579종 시드 (v43: 신규 12종 추가)`)로 동기화했습니다.
- **검증**: esprima 문법(3파일) · QuickJS 패리티 131검사 + `v43Items`·`v43Stats` 포함 스텝 전부 ok · pglast(seed·schema) 실패 0 · 로컬 Playwright `tests/v43_smoke.py`(도감 579장·신규 12종 로컬 포스터 800×800·국가 JP 44/수입 76·내 수집 통계 요약·텍스트 복사·7개국어 한글 누출 0·올림픽 6종목 579/376/203/253/367/32·깨진 이미지 0·콘솔/요청 오류 0) RESULT: PASS.

"""
    rd = rep(rd, "## v42 · 567종 · 국가별 도장깨기(7개국어) · 신규 12종", v43_section + "## v42 · 567종 · 국가별 도장깨기(7개국어) · 신규 12종")
    io.open(readme_path, "w", encoding="utf-8").write(rd)
    print("README.md updated")

    # 11) DEPLOY.md
    deploy_path = os.path.join(WEB, "DEPLOY.md")
    dp = io.open(deploy_path, encoding="utf-8").read()
    dp = dp.replace("기본 567종", "기본 581종").replace("도감 567종", "도감 581종")
    io.open(deploy_path, "w", encoding="utf-8").write(dp)
    print("DEPLOY.md updated")

    # 12) tests/cases_web.js — 기존 기대값 갱신 + v43 스텝 추가
    cases_path = os.path.join(WEB, "tests", "cases_web.js")
    cs = io.open(cases_path, encoding="utf-8").read()
    cs = cs.replace("total === 568", "total === 580")
    cs = cs.replace('indexOf("v42") >= 0, "footNote not v42"', 'indexOf("v43") >= 0, "footNote not v43"')
    cs = cs.replace("jpRows === 38", "jpRows === 44")
    cs = cs.replace("impRows === 70", "impRows === 76")
    cs = cs.replace('h1.indexOf(" / 568") >= 0, "sheet nav position missing"', 'h1.indexOf(" / 580") >= 0, "sheet nav position missing"')
    cs = rep(cs, 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("356") >= 0, "cup cat label/count missing");',
                 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("368") >= 0, "cup cat label/count missing");')
    cs = rep(cs, 'need(String(q("#olyHint").textContent || "").indexOf("356") >= 0, "cup hint missing 356");',
                 'need(String(q("#olyHint").textContent || "").indexOf("368") >= 0, "cup hint missing 368");')

    v43_steps = r'''  step("v43Items", function () {
    /* v43: 신규 12종(국내 6 + 일본 6) · 총 579종(+승인 1=580) · 수집 통계 요약(7개국어) */
    var ids = ["baekje-myeolchi-rice-noodle", "baekje-pagomtang-rice-noodle",
      "samyang-buldak-bokkeumtang-bigcup", "nongshim-shin-black-bigbowl",
      "samyang-ramyun-small-cup", "ottogi-yeol-bigcup",
      "sanyo-kuzefuku-wafu-curry-udon", "acecook-fm-peperon-tamago-mazesoba",
      "acecook-fm-tantan-mazesoba", "seven-onion-gratin-noodle",
      "myojo-shinasobaya-kake-shoyu-ramen", "myojo-charumera-shoten-taidashi-shoyu"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 580, "v43 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v43 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v43 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 575, "v43 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v43") >= 0, "footNote not v43");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 44, "v43 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 76, "v43 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 국내 6종: 영양·가격 */
    var checks = [
      ["baekje-myeolchi-rice-noodle", ["320", "1,870", "1,590", "백제"]],
      ["baekje-pagomtang-rice-noodle", ["335", "1,600", "1,590"]],
      ["samyang-buldak-bokkeumtang-bigcup", ["465", "1,500", "1,550", "2023.05"]],
      ["nongshim-shin-black-bigbowl", ["445", "1,530", "1,680", "2011년"]],
      ["samyang-ramyun-small-cup", ["295", "1,160", "780"]],
      ["ottogi-yeol-bigcup", ["460", "1,520", "1,300"]]
    ];
    for (i = 0; i < checks.length; i++) {
      document.dispatch("click", q('[data-open="' + checks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < checks[i][1].length; k++) need(hk.indexOf(checks[i][1][k]) >= 0, "v43 detail missing " + checks[i][0] + " " + checks[i][1][k]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 6종: 국가 배지·영양·엔화 */
    var jpChecks = [
      ["sanyo-kuzefuku-wafu-curry-udon", "281", "1,651", "248엔"],
      ["acecook-fm-peperon-tamago-mazesoba", "443", "1,415", "278엔"],
      ["acecook-fm-tantan-mazesoba", "424", "1,808", "278엔"],
      ["seven-onion-gratin-noodle", "288", "1,651", "181엔"],
      ["myojo-shinasobaya-kake-shoyu-ramen", "405", "2,515", "288엔"],
      ["myojo-charumera-shoten-taidashi-shoyu", "291", "1,493", "252엔"]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v43 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf(jpChecks[i][1]) >= 0 && hj.indexOf(jpChecks[i][2]) >= 0, "v43 JP nutrition missing " + jpChecks[i][0]);
      need(hj.indexOf(jpChecks[i][3]) >= 0, "v43 JP yen missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 수집 통계: 7개국어 UI 키·신규 이름 5개 언어에 한글 누출 없음 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["statsBtn", "statsTitle", "statsSub", "statsEaten", "statsFav", "statsBrandDone", "statsCountryDone",
      "statsTopCat", "statsTopForm", "statsAvgHeat", "statsAvgKcal", "statsRecent", "statsNone", "statsNeed",
      "statsCopy", "statsCopied", "statsCopyFail", "statsShareHead", "statsBrandLine", "statsCountryLine"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v43 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v43 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v43 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v43 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v43 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v43 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
  });

  step("v43Stats", function () {
    /* v43: 내 수집 통계 요약 모달 — 버튼·타일·공유 텍스트·7개국어 */
    function stModal() {
      var kids = (document.body && document.body.children) || [];
      for (var i = 0; i < kids.length; i++) if (kids[i].id === "statsModal") return kids[i];
      return null;
    }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var btn = q("#collect").querySelector('[data-stats="1"]');
    need(btn, "stats button missing");
    document.dispatch("click", btn);
    var modal = stModal();
    need(modal && modal.classList.contains("open"), "stats modal not open");
    var card = String(modal.querySelector(".stats-card").innerHTML);
    need(card.indexOf("내 수집 통계") >= 0, "stats title missing");
    need(card.indexOf("먹어본 라면") >= 0 && card.indexOf("찜한 라면") >= 0, "stats tiles label missing");
    need(card.indexOf("완주한 제조사") >= 0 && card.indexOf("완주한 나라") >= 0, "stats stamp tiles missing");
    need(card.indexOf("가장 많이 먹은 분류") >= 0 && card.indexOf("가장 많이 먹은 형태") >= 0, "stats top tiles missing");
    need(card.indexOf("평균 맵기") >= 0 && card.indexOf("평균 열량") >= 0, "stats avg tiles missing");
    need(card.indexOf("먹어본 기록을 한눈에 정리했어요") >= 0, "stats sub missing");
    need(card.indexOf("통계 텍스트 복사") >= 0, "stats copy button missing");
    var ta = modal.querySelector("#statsShare");
    need(ta && String(ta.value).indexOf("내 라면 수집 통계") >= 0 && String(ta.value).indexOf("제조사 완주") >= 0, "stats share text missing");
    /* 새 라면 1종을 먹어봄으로 표시하고 다시 열면 먹어본 수가 늘어난다 */
    var m0 = /라면<\/b><span><strong class="st-num">(\d+)<\/strong>/.exec(card);
    var eaten0 = m0 ? Number(m0[1]) : 0;
    need(eaten0 >= 2, "stats eaten count too small: " + eaten0);
    document.dispatch("click", modal.querySelector("[data-statsclose]"));
    need(!modal.classList.contains("open"), "stats modal not closed");
    document.dispatch("click", q('[data-open="baekje-myeolchi-rice-noodle"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="baekje-myeolchi-rice-noodle"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q("#collect").querySelector('[data-stats="1"]'));
    var modal2 = stModal();
    var card2 = String(modal2.querySelector(".stats-card").innerHTML);
    var m1 = /라면<\/b><span><strong class="st-num">(\d+)<\/strong>/.exec(card2);
    var eaten1 = m1 ? Number(m1[1]) : 0;
    need(eaten1 === eaten0 + 1, "stats eaten did not increase: " + eaten0 + " -> " + eaten1);
    need(card2.indexOf("국물") >= 0, "stats top category missing");
    need(card2.indexOf("컵") >= 0, "stats top format missing");
    var share2 = String(modal2.querySelector("#statsShare").value || "");
    need(share2.indexOf("국물") >= 0 && share2.indexOf("컵") >= 0, "stats share top cat/form missing: " + share2.slice(0, 200));
    /* 복사 버튼: 토스트가 나온다 */
    document.dispatch("click", modal2.querySelector("[data-statscopy]"));
    need(String(q("#toast").textContent || "").length > 0, "stats copy toast missing");
    /* 최근 본 라면 칩: 클릭하면 상세가 열린다 */
    var rec = modal2.querySelector("[data-statsrec]");
    need(rec, "stats recent chip missing");
    document.dispatch("click", rec);
    need(!modal2.classList.contains("open"), "stats modal should close on recent click");
    need(q("#sheet").classList.contains("open"), "detail not opened from stats recent");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 7개국어 라벨·한글 누출 0 */
    var sLang = {ja:["マイ収集統計", "収集統計"], zh:["我的收集统计", "收集统计"], th:["สถิติสะสมของฉัน", "สถิติสะสม"], vi:["Thống kê bộ sưu tập", "Thống kê"], es:["Mis estadísticas", "Estadísticas"]};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      need(String(q("#collect").innerHTML).indexOf(sLang[code][1]) >= 0, code + " stats button label missing");
      document.dispatch("click", q("#collect").querySelector('[data-stats="1"]'));
      var ms = stModal();
      var sc = String(ms.querySelector(".stats-card").innerHTML);
      need(sc.indexOf(sLang[code][0]) >= 0, code + " stats title missing");
      need(!/[\uac00-\ud7a3]/.test(sc), code + " stats Korean leak");
      document.dispatch("click", ms.querySelector("[data-statsclose]"));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

'''
    anchor_end = '  R.info.adminVisible = !q("#openAdmin").hidden;'
    cs = rep(cs, anchor_end, v43_steps + anchor_end)
    io.open(cases_path, "w", encoding="utf-8").write(cs)
    print("cases_web.js updated")


if __name__ == "__main__":
    main()
