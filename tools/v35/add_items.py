# -*- coding: utf-8 -*-
"""v35: 신규 13종 + 외부 핫링크 117종·색상 타일 13종 포스터 로컬화 +
기존 항목 보강(간짬뽕 볶음면 분류·맵탱 소컵 출시월) + 7개국어 정렬 2종·
기록 JSON 백업 기능 + 버전/시드/i18n 동기화.

실행: ramen-web/ 에서 `python3 tools/v35/add_items.py`
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v35 import ITEMS, NAMES, BRANDS, UI  # noqa: E402

LOCAL_IDS = json.load(io.open(os.path.join(HERE, "localize_ids.json"), encoding="utf-8"))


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
            '    cat:%s, formats:[%s],\n%s%s'
            '    tone:%s,\n    taste:%s,\n    price:%s,\n%s%s%s  },\n') % (
        json.dumps(it["id"]), json.dumps(it["ko"], ensure_ascii=False), json.dumps(it["en"], ensure_ascii=False),
        json.dumps(it["brand_ko"], ensure_ascii=False), json.dumps(it["brand_en"], ensure_ascii=False),
        json.dumps(it["cat"]), ", ".join(json.dumps(f) for f in it["formats"]), poster, rel,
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


def rep(app, old, new, count=1):
    if old not in app:
        raise SystemExit("REPLACE NOT FOUND:\n" + old[:200])
    return app.replace(old, new, count)


def item_block(app, id_):
    """RAMEN 배열 안 항목 블록(앞 '  {' ~ '  },' 꼬리)을 찾는다."""
    i = app.index("const RAMEN = [")
    j = app.index("\n];", i)
    body = app[i:j]
    m = re.search(r'\n  \{\n    id:"%s".*?\n  \}' % re.escape(id_), body, re.S)
    if not m:
        raise SystemExit("item block not found: " + id_)
    return i + m.start(), i + m.end(), m.group(0)


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 13종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) 포스터 로컬화 (외부 핫링크 117 + 색상 타일 13)
    done_ext, done_tile = 0, 0
    for lid in LOCAL_IDS:
        s, e, blk = item_block(app, lid)
        if re.search(r'posterUrl:"', blk):
            new = re.sub(r'posterUrl:"[^"]*"', 'posterUrl:"images/%s.jpg"' % lid, blk, count=1)
            done_ext += 1
        else:
            m = re.search(r'\n    tone:"', blk)
            if not m:
                raise SystemExit("no tone line for tile item: " + lid)
            new = blk[:m.start()] + '\n    posterUrl:"images/%s.jpg",\n    posterFrom:"온라인 판매처 제품컷",' % lid + blk[m.start():]
            done_tile += 1
        app = app[:s] + new + app[e:]
    print("posters localized: ext/hotlink-block=%d tile=%d" % (done_ext, done_tile))

    # 3) IMPORT_IDS 확장 (수입 4종)
    app = rep(app,
              '"maruchan-mochi-udon", "doll-chomyeonwang-chili", "doll-chomyeonwang-oyster"\n]);',
              '"maruchan-mochi-udon", "doll-chomyeonwang-chili", "doll-chomyeonwang-oyster",\n'
              '  "nissin-cupnoodle-seafood-curry", "nissin-donbei-tempura-udon",\n'
              '  "haidilao-majiangfen", "mama-shrimp-creamy-tomyum"\n]);')

    # 4) 기존 항목 보강
    # 4-1. 삼양 간짬뽕(봉지)·큰컵 간짬뽕 엑스: 볶음면 분류로 바로잡고 설명 보강
    s, e, blk = item_block(app, "kan-jjamppong")
    new = rep(blk, 'cat:"soup", formats:["bag","cup"],', 'cat:"stir", formats:["bag","cup"],')
    new = rep(new, '짬뽕 라면 중에서도 가장 공격적인 쪽이다.",', '짬뽕 라면 중에서도 가장 공격적인 쪽이다. 물을 버리고 액상스프에 비벼 먹는 볶음면이다.",')
    new = rep(new, 'and the hottest of the jjamppong line."', 'and the hottest of the jjamppong line. Drain the water and toss with the liquid sauce."')
    app = app[:s] + new + app[e:]

    s, e, blk = item_block(app, "kan-jjamppong-bigcup")
    new = rep(blk, 'cat:"soup", formats:["cup"],', 'cat:"stir", formats:["cup"],')
    new = rep(new, '115g 470kcal·나트륨 1,350mg.",', '115g 470kcal·나트륨 1,350mg. 물을 버리고 액상스프에 비벼 먹는다.",')
    new = rep(new, '115 g, 470 kcal, 1,350 mg sodium."', '115 g, 470 kcal, 1,350 mg sodium. Drain the water and toss with the liquid sauce."')
    app = app[:s] + new + app[e:]

    # 4-2. 맵탱 청양고추대파라면 소컵: 2024년 11월 말 편의점 선출시 확인
    s, e, blk = item_block(app, "samyang-maptaeng-cheongyang-small")
    new = rep(blk, 'cat:"soup", formats:["cup"],', 'cat:"soup", formats:["cup"],\n    releasedAt:"2024-11",')
    new = rep(new, '편의점 1,300원, 컬리 1,300원.",', '편의점 1,300원, 컬리 1,300원. 2024년 11월 말 편의점에 먼저 나왔다(뉴시스).",')
    new = rep(new, '₩1,300 at convenience stores and Kurly."', '₩1,300 at convenience stores and Kurly. It first reached convenience stores in late November 2024 (Newsis)."')
    app = app[:s] + new + app[e:]

    # 5) SORTS에 최신 출시순·이름순 추가
    app = rep(app,
              '  {id:"sodium", key:"sortSodium"}\n];',
              '  {id:"sodium", key:"sortSodium"},\n  {id:"newest", key:"sortNewest"},\n  {id:"name", key:"sortName"}\n];')

    # sortList 분기
    app = rep(app,
              '  if (ui.sort === "kcal" || ui.sort === "sodium") {\n    const key = ui.sort === "kcal" ? "kcal" : "na";',
              '  if (ui.sort === "newest") {\n'
              '    return list.slice().sort((a, b) => {\n'
              '      const da = parseReleased(a.releasedAt), db = parseReleased(b.releasedAt);\n'
              '      if (!da && !db) return 0;\n'
              '      if (!da) return 1;\n'
              '      if (!db) return -1;\n'
              '      return (db - da) || (avgOf(b) - avgOf(a));\n'
              '    });\n'
              '  }\n'
              '  if (ui.sort === "name") {\n'
              '    return list.slice().sort((a, b) => nm(a.name).localeCompare(nm(b.name), store.lang === "ko" ? "ko" : store.lang));\n'
              '  }\n'
              '  if (ui.sort === "kcal" || ui.sort === "sodium") {\n    const key = ui.sort === "kcal" ? "kcal" : "na";')

    # 6) S 사전: 정렬 라벨 + 백업 문구 + 버전/배지
    app = rep(app,
              '  sortSodium:["나트륨 낮은 순","Least sodium"],\n',
              '  sortSodium:["나트륨 낮은 순","Least sodium"],\n'
              '  sortNewest:["출시 최신순","Newest first"],\n'
              '  sortName:["이름순","Name A–Z"],\n')
    app = rep(app,
              '  stampHint:["먹어봤어요(✓)를 표시하면 제조사별 도장이 쌓여요","Mark bowls as tried (✓) to fill each maker\'s stamp"],\n',
              '  stampHint:["먹어봤어요(✓)를 표시하면 제조사별 도장이 쌓여요","Mark bowls as tried (✓) to fill each maker\'s stamp"],\n'
              '  /* v35: 내 기록 백업 (JSON 내보내기·가져오기) */\n'
              '  backupBtn:["기록 백업","Backup"],\n'
              '  bkTitle:["내 기록 백업","Back up my records"],\n'
              '  bkSub:["먹어본·찜·리뷰·TOP5·올림픽 기록을 JSON 파일로 내보내거나 백업 파일을 합쳐요.","Export tried, saved, reviews, TOP 5 and olympics records as a JSON file, or merge a backup."],\n'
              '  bkSum:["먹어본 {e} · 찜 {f} · 리뷰 {r} · TOP5 {t} · 올림픽 {o}","Tried {e} · Saved {f} · Reviews {r} · TOP 5 {t} · Olympics {o}"],\n'
              '  bkExport:["파일로 내보내기","Download file"],\n'
              '  bkPick:["백업 파일 고르기","Choose backup file"],\n'
              '  bkJsonLbl:["내보낸 JSON · 가져올 JSON 붙여넣기","Exported JSON · paste a backup to import"],\n'
              '  bkImport:["붙여넣은 JSON 가져오기","Import pasted JSON"],\n'
              '  bkDone:["백업에서 {n}개 기록을 더했어요","Merged {n} records from the backup"],\n'
              '  bkBad:["백업 파일 형식이 아니에요","Not a Ramen Dex backup file"],\n'
              '  bkSaved:["백업 파일을 내려받았어요","Backup file downloaded"],\n'
              '  bkDlFail:["다운로드가 막혀 있어요 — 아래 JSON을 복사해 보관해 주세요","Download blocked — copy the JSON below"],\n')
    app = rep(app, '  foot:["Ramen Dex · v34","Ramen Dex · v34"],\n', '  foot:["Ramen Dex · v35","Ramen Dex · v35"],\n')
    app = rep(app, '  distBadge:["440종 돌파","Past 440"],\n', '  distBadge:["450종 돌파","Past 450"],\n')

    # 7) 수집 줄에 '기록 백업' 버튼
    app = rep(app,
              '\'<button class="t-btn" type="button" data-taste="1">\' + esc(t("tasteBtn")) + \'</button></div>\' + stampHTML;',
              '\'<button class="t-btn" type="button" data-taste="1">\' + esc(t("tasteBtn")) + \'</button>\' +\n'
              '    \'<button class="t-btn" type="button" data-backup="1">\' + esc(t("backupBtn")) + \'</button></div>\' + stampHTML;')

    # 8) 백업 모듈 코드 (events 블록 앞에 삽입)
    bk_code = r'''/* ---------- v35: 내 기록 백업 (JSON 내보내기·가져오기) ----------
   먹어본(EAT)·찜(FAV)·최근 본(RECENT)·검색어(HIST)는 기기 전용 키에,
   리뷰·TOP5·올림픽·청원 공감은 store 에 담긴다. 두 묶음을 JSON 하나로
   내보내고, 다른 기기의 백업을 합쳐 들일 수 있다. */
const BK_FORMAT = "ramen-dex-backup";
function backupPayload() {
  const eaten = Object.keys(EAT).filter(id => EAT[id]);
  const fav = Object.keys(FAV).filter(id => FAV[id]);
  const rev = {};
  Object.keys(store.reviews || {}).forEach(id => {
    const list = mineOf(id);
    if (list.length) rev[id] = list;
  });
  const cheers = Object.keys((store.petition && store.petition.cheers) || {}).filter(k => store.petition.cheers[k]);
  const oly = (store.olympics && Array.isArray(store.olympics.history)) ? store.olympics.history : [];
  return {
    format: BK_FORMAT, version: 1,
    exportedAt: new Date().toISOString(),
    lang: store.lang,
    eaten: eaten, fav: fav,
    recent: RECENT.slice(0, RECENT_MAX),
    hist: HIST.slice(0, HIST_MAX),
    reviews: rev,
    top5: Array.isArray(store.top5) ? store.top5.slice(0, 5) : [],
    olympics: oly.slice(-40),
    cheers: cheers
  };
}
function backupCounts(b) {
  const p = b || backupPayload();
  const revN = Object.keys(p.reviews || {}).reduce((n, k) => n + (Array.isArray(p.reviews[k]) ? p.reviews[k].length : 0), 0);
  return {
    eaten: Array.isArray(p.eaten) ? p.eaten.length : 0,
    fav: Array.isArray(p.fav) ? p.fav.length : 0,
    reviews: revN,
    top5: Array.isArray(p.top5) ? p.top5.length : 0,
    olympics: Array.isArray(p.olympics) ? p.olympics.length : 0
  };
}
function cleanBackupReview(r, idx) {
  if (!r || typeof r !== "object") return null;
  const s = Number(r.s);
  if (!(s >= 1 && s <= 5)) return null;
  const rid = (typeof r.id === "string" && r.id) ? r.id.slice(0, 32) : ("b" + Date.now().toString(36) + idx);
  const out = {
    id: rid, s: s,
    sp: Number(r.sp) >= 1 && Number(r.sp) <= 5 ? Number(r.sp) : 3,
    t: String(typeof r.t === "string" ? r.t : ((r.t && r.t.ko) || "")).slice(0, 80),
    country: typeof r.country === "string" ? r.country.slice(0, 4) : store.country,
    at: typeof r.at === "number" ? r.at : Date.now()
  };
  if (r.taste && typeof r.taste === "object") {
    const tp = {};
    AXES.forEach(a => { if (typeof r.taste[a.k] === "number") tp[a.k] = r.taste[a.k]; });
    if (Object.keys(tp).length === AXES.length) out.taste = tp;
  }
  return out;
}
function applyBackup(data) {
  if (!data || typeof data !== "object" || data.format !== BK_FORMAT) return null;
  let nEat = 0, nFav = 0, nRev = 0, nTop = 0;
  if (Array.isArray(data.eaten)) data.eaten.forEach(id => {
    if (typeof id === "string" && id && !EAT[id]) { EAT[id] = true; nEat++; }
  });
  if (Array.isArray(data.fav)) data.fav.forEach(id => {
    if (typeof id === "string" && id && !FAV[id]) { FAV[id] = true; nFav++; }
  });
  if (Array.isArray(data.recent)) {
    const seen = {};
    RECENT = data.recent.filter(id => typeof id === "string" && id).concat(RECENT)
      .filter(id => { if (seen[id]) return false; seen[id] = 1; return true; }).slice(0, RECENT_MAX);
  }
  if (Array.isArray(data.hist)) {
    const seen = {};
    HIST = HIST.concat(data.hist.filter(x => typeof x === "string" && x.trim()))
      .map(x => String(x).trim()).filter(x => { if (seen[x]) return false; seen[x] = 1; return true; }).slice(0, HIST_MAX);
  }
  if (data.reviews && typeof data.reviews === "object") {
    Object.keys(data.reviews).forEach(id => {
      const incoming = Array.isArray(data.reviews[id]) ? data.reviews[id] : [];
      if (!incoming.length) return;
      const cur = Array.isArray(store.reviews[id]) ? store.reviews[id].slice() : [];
      const seen = {};
      cur.forEach(r => { if (r && r.id) seen[r.id] = 1; });
      incoming.forEach((r, i) => {
        const cl = cleanBackupReview(r, i);
        if (!cl || seen[cl.id]) return;
        seen[cl.id] = 1;
        cur.push(cl); nRev++;
      });
      if (cur.length) store.reviews[id] = cur;
    });
  }
  if (Array.isArray(data.top5) && store.top5.length < 5) {
    data.top5.forEach(id => {
      if (store.top5.length < 5 && typeof id === "string" && store.top5.indexOf(id) < 0) { store.top5.push(id); nTop++; }
    });
  }
  if (Array.isArray(data.olympics) && store.olympics) {
    const cur = Array.isArray(store.olympics.history) ? store.olympics.history.slice() : [];
    const seen = {};
    cur.forEach(h => { seen[[h && h.at, h && h.w].join("|")] = 1; });
    data.olympics.forEach(h => {
      if (!h || typeof h.w !== "string") return;
      const key = [h.at, h.w].join("|");
      if (seen[key]) return;
      seen[key] = 1;
      cur.push({
        w: h.w,
        n: {ko: String((h.n && h.n.ko) || "").slice(0, 40), en: String((h.n && h.n.en) || "").slice(0, 60)},
        c: ["all", "soup", "stir"].indexOf(h.c) >= 0 ? h.c : "all",
        s: OLY_SIZES.indexOf(h.s) >= 0 ? h.s : OLY_SIZES[OLY_SIZES.length - 1],
        at: typeof h.at === "number" ? h.at : Date.now()
      });
    });
    store.olympics.history = cur.slice(-40);
  }
  if (Array.isArray(data.cheers) && store.petition && store.petition.cheers) {
    data.cheers.forEach(k => { if (typeof k === "string" && DISC.some(d => d.id === k)) store.petition.cheers[k] = true; });
  }
  saveEat(); saveFav(); saveRecent(); saveHist(); save();
  paintAll();
  if (typeof renderSearchHist === "function") renderSearchHist();
  return { eaten: nEat, fav: nFav, reviews: nRev, top5: nTop, total: nEat + nFav + nRev + nTop };
}
function importBackupText(txt) {
  let data = null;
  try { data = JSON.parse(String(txt == null ? "" : txt)); } catch (e) { data = null; }
  const res = data ? applyBackup(data) : null;
  if (!res) return { ok: false, msg: t("bkBad") };
  return { ok: true, res: res, msg: t("bkDone").replace("{n}", res.total) };
}
function downloadBackupFile() {
  const txt = JSON.stringify(backupPayload(), null, 1);
  try {
    if (typeof Blob === "undefined" || typeof URL === "undefined" || !URL.createObjectURL) return false;
    const blob = new Blob([txt], {type: "application/json"});
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    const d = new Date();
    const stamp = d.getFullYear() + ("0" + (d.getMonth() + 1)).slice(-2) + ("0" + d.getDate()).slice(-2);
    a.href = url; a.download = "ramen-dex-backup-" + stamp + ".json";
    if (document.body && document.body.appendChild) document.body.appendChild(a);
    a.click();
    if (a.parentNode && a.parentNode.removeChild) a.parentNode.removeChild(a);
    setTimeout(() => { try { URL.revokeObjectURL(url); } catch (e) {} }, 1000);
    return true;
  } catch (e) { return false; }
}
function backupModalEl() {
  let d = document.getElementById("backupModal");
  if (!d) {
    d = document.createElement("div");
    d.id = "backupModal";
    if (d.setAttribute) d.setAttribute("id", "backupModal");
    d.className = "cmp-modal";
    if (d.setAttribute) d.setAttribute("class", "cmp-modal");
    d.innerHTML = '<div class="cmp-card bk-card" role="dialog" aria-modal="true" aria-labelledby="bkTitle"></div>';
    d.addEventListener("click", e => {
      if (e.target.closest("[data-bkexport]")) { e.stopPropagation(); doBackupExport(); return; }
      if (e.target.closest("[data-bkfile]")) {
        e.stopPropagation();
        const f = document.getElementById("bkFile");
        if (f && f.click) f.click();
        return;
      }
      if (e.target.closest("[data-bkimport]")) { e.stopPropagation(); doBackupImport(); return; }
      if (e.target === d || e.target.closest("[data-bkclose]")) closeBackupModal();
    });
    d.addEventListener("change", e => {
      if (!e.target || e.target.id !== "bkFile") return;
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      if (typeof FileReader === "undefined") return;
      const fr = new FileReader();
      fr.onload = () => { importBackupFromFile(String(fr.result || "")); };
      fr.readAsText(file);
    });
    document.body.appendChild(d);
  }
  return d;
}
function closeBackupModal() {
  const d = document.getElementById("backupModal");
  if (d) d.classList.remove("open");
}
function paintBackupModal(msg, ok) {
  const c = backupCounts();
  const card = backupModalEl().querySelector(".bk-card");
  if (card) {
    const sm = document.getElementById("bkSum");
    if (sm) sm.textContent = t("bkSum").replace("{e}", c.eaten).replace("{f}", c.fav).replace("{r}", c.reviews).replace("{t}", c.top5).replace("{o}", c.olympics);
  }
  const ta = document.getElementById("bkJson");
  if (ta && ok === true) ta.value = JSON.stringify(backupPayload(), null, 1);
  const m = document.getElementById("bkMsg");
  if (m) { m.textContent = msg || ""; m.className = "bk-msg" + (ok === false ? " bad" : (ok ? " good" : "")); }
}
function openBackup() {
  const c = backupCounts();
  const card = backupModalEl().querySelector(".bk-card");
  const sum = t("bkSum").replace("{e}", c.eaten).replace("{f}", c.fav).replace("{r}", c.reviews).replace("{t}", c.top5).replace("{o}", c.olympics);
  card.innerHTML =
    '<div class="cmp-head"><h3 id="bkTitle">' + esc(t("bkTitle")) + '</h3>' +
    '<button class="cmp-close" type="button" data-bkclose="1" aria-label="' + esc(t("cmpClose")) + '">✕</button></div>' +
    '<p class="bk-sub">' + esc(t("bkSub")) + '</p>' +
    '<p class="bk-sum" id="bkSum">' + esc(sum) + '</p>' +
    '<div class="bk-row">' +
      '<button class="btn btn-light" type="button" data-bkexport="1">' + esc(t("bkExport")) + '</button>' +
      '<button class="btn btn-ghost" type="button" data-bkfile="1">' + esc(t("bkPick")) + '</button>' +
      '<input type="file" id="bkFile" accept=".json,application/json" hidden>' +
    '</div>' +
    '<label class="bk-lbl" for="bkJson">' + esc(t("bkJsonLbl")) + '</label>' +
    '<textarea id="bkJson" class="bk-json" spellcheck="false"></textarea>' +
    '<div class="bk-row"><button class="btn btn-light" type="button" data-bkimport="1">' + esc(t("bkImport")) + '</button>' +
      '<span class="bk-msg" id="bkMsg" aria-live="polite"></span></div>';
  backupModalEl().classList.add("open");
  const ta = document.getElementById("bkJson");
  if (ta) ta.value = JSON.stringify(backupPayload(), null, 1);
}
function doBackupExport() {
  const ok = downloadBackupFile();
  const msg = ok ? t("bkSaved") : t("bkDlFail");
  paintBackupModal(msg, ok);
  toast(msg);
}
function importBackupFromFile(txt) {
  const r = importBackupText(txt);
  paintBackupModal(r.msg, r.ok);
  toast(r.msg);
  return r;
}
function doBackupImport() {
  const ta = document.getElementById("bkJson");
  const r = importBackupText(ta ? ta.value : "");
  paintBackupModal(r.msg, r.ok);
  toast(r.msg);
  return r;
}

'''
    app = rep(app, "/* ---------- events ---------- */\nfunction wire() {", bk_code + "/* ---------- events ---------- */\nfunction wire() {")

    # 9) 이벤트 연결
    app = rep(app,
              '    const tasteBtn = e.target.closest("[data-taste]");\n    if (tasteBtn) { openTaste(); return; }\n',
              '    const tasteBtn = e.target.closest("[data-taste]");\n    if (tasteBtn) { openTaste(); return; }\n\n'
              '    const backupBtn = e.target.closest("[data-backup]");\n    if (backupBtn) { openBackup(); return; }\n')
    app = rep(app,
              '    if (e.key === "Escape" && el.fbSheet && el.fbSheet.classList.contains("open")) closeFb();\n',
              '    if (e.key === "Escape" && el.fbSheet && el.fbSheet.classList.contains("open")) closeFb();\n'
              '    if (e.key === "Escape" && document.getElementById("backupModal") && document.getElementById("backupModal").classList.contains("open")) closeBackupModal();\n')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated")

    # 10) i18n.js
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    badd = []
    for k, v in BRANDS.items():
        badd.append('    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor2 = '\n    "홈플러스": {zh:"Homeplus"'
    at2 = i18n.index(anchor2)
    i18n = i18n[:at2] + "\n" + ",\n".join(badd) + "," + i18n[at2:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor3 = '    pkLowNa:    {zh:"低钠（1,500mg以下）", ja:"低塩分（1,500mg以下）", th:"โซเดียมต่ำ (≤1,500 มก.)", vi:"Ít natri (≤1.500 mg)", es:"Bajo en sodio (≤1.500 mg)"},\n'
    at3 = i18n.index(anchor3) + len(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    old_badge = '    distBadge:  {zh:"突破440种", ja:"440種突破", th:"เกิน 440 ชนิด", vi:"Vượt 440 loại", es:"Más de 440"},'
    new_badge = '    distBadge:  {zh:"突破450种", ja:"450種突破", th:"เกิน 450 ชนิด", vi:"Vượt 450 loại", es:"Más de 450"},'
    if old_badge not in i18n:
        raise SystemExit("distBadge not found")
    i18n = i18n.replace(old_badge, new_badge, 1)
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 11) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    for a, b in [("styles.css?v=34", "styles.css?v=35"), ("config.js?v=34", "config.js?v=35"),
                 ("i18n.js?v=34", "i18n.js?v=35"), ("app.js?v=34", "app.js?v=35"),
                 ('<span id="footNote">Ramen Dex · v34</span>', '<span id="footNote">Ramen Dex · v35</span>'),
                 ('<span class="dist-badge" id="distBadge">440종 돌파</span>', '<span class="dist-badge" id="distBadge">450종 돌파</span>')]:
        if a not in html:
            raise SystemExit("index.html anchor missing: " + a)
        html = html.replace(a, b, 1)
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated")

    # 12) styles.css (백업 모달)
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if ".bk-json" not in css:
        css += ("\n/* v35: 기록 백업 모달 */\n"
                ".bk-card{max-width:560px}\n"
                ".bk-sub{margin:0 0 10px;font-size:13px;line-height:1.5;color:#5b616b}\n"
                ".bk-sum{margin:0 0 12px;font-size:13px;font-weight:700;color:#1f2328}\n"
                ".bk-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}\n"
                ".bk-lbl{display:block;margin:8px 0 6px;font-size:12px;font-weight:700;color:#5b616b}\n"
                ".bk-json{width:100%;min-height:150px;box-sizing:border-box;border:1px solid #d9dde3;border-radius:10px;padding:10px;"
                "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;line-height:1.45;resize:vertical;background:#fafbfc;color:#1f2328}\n"
                ".bk-msg{font-size:12px;color:#5b616b}\n"
                ".bk-msg.good{color:#1a7f37}\n"
                ".bk-msg.bad{color:#c62828}\n")
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 13) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 442 + i) for i, it in enumerate(ITEMS))
    upd = []
    # 로컬 포스터화 130종
    for lid in LOCAL_IDS:
        upd.append("update public.ramen_items set poster_url = %s where id = %s;" % (q("images/%s.jpg" % lid), q(lid)))
    # 기존 보강
    upd.append("update public.ramen_items set cat = $rm$stir$rm$, desc_ko = %s, desc_en = %s where id = $rm$kan-jjamppong$rm$;" % (
        q("1980년대부터 팔린 삼양의 짬뽕 라면. 불맛과 마늘 향이 강하고 매운맛이 확실해서, 짬뽕 라면 중에서도 가장 공격적인 쪽이다. 물을 버리고 액상스프에 비벼 먹는 볶음면이다."),
        q("Samyang's jjamppong since the 1980s: heavy wok fire and garlic, and the hottest of the jjamppong line. Drain the water and toss with the liquid sauce.")))
    upd.append("update public.ramen_items set cat = $rm$stir$rm$, desc_ko = %s, desc_en = %s where id = $rm$kan-jjamppong-bigcup$rm$;" % (
        q("간짬뽕 엑스를 115g 큰컵에 담았다. 액상 스프의 불향과 해물 맛이 진하고 면이 굵다. 115g 470kcal·나트륨 1,350mg. 물을 버리고 액상스프에 비벼 먹는다."),
        q("Kan Jjamppong X in a 115 g cup: the liquid sauce brings wok aroma and seafood, with thick noodles. 115 g, 470 kcal, 1,350 mg sodium. Drain the water and toss with the liquid sauce.")))
    upd.append("update public.ramen_items set released_at = $rm$2024-11$rm$, desc_ko = %s, desc_en = %s where id = $rm$samyang-maptaeng-cheongyang-small$rm$;" % (
        q("맵탱 청양고추대파라면을 65g 소컵에 담은 제품. 청양고추의 매운맛과 대파 향이 어우러진 국물 라면이다. 65g 275kcal·나트륨 1,190mg. 편의점 1,300원, 컬리 1,300원. 2024년 11월 말 편의점에 먼저 나왔다(뉴시스)."),
        q("Maeptaeng's cheongyang chili and scallion soup noodle in a 65 g small cup: the chili heat meets scallion aroma in a clear broth. 65 g, 275 kcal, 1,190 mg sodium. ₩1,300 at convenience stores and Kurly. It first reached convenience stores in late November 2024 (Newsis).")))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + "\n" + "\n".join(upd) + seed[at:]
    if "기본 441종 시드 (v34: 신규 10종 추가)" not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace("기본 441종 시드 (v34: 신규 10종 추가)", "기본 454종 시드 (v35: 신규 13종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d updates=%d" % (len(ITEMS), len(upd)))


if __name__ == "__main__":
    main()
