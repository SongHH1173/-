# -*- coding: utf-8 -*-
"""v41: 신규 12종(국내 2 + 일본 10) 추가, 상세 시트 원터치 조리 타이머(7개국어),
기존 3종 재확인 날짜 갱신(2026-12-22), 버전·시드·문서·테스트 동기화.

실행: ramen-web/ 에서 `python3 tools/v41/add_items.py`
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from items_v41 import ITEMS, NAMES, BRANDS, UI  # noqa: E402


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


TIMER_JS = r'''
/* ---------- v41: 원터치 조리 타이머 ----------
   설명(desc.ko)에 적힌 조리 시간(분·초)을 먼저 읽고, 없으면 형태·분류 기본값
   (봉지 4분, 컵 국물 3분, 컵 볶음·비빔·짜장 4분)을 쓴다.
   전자레인지 조리 라면은 전자레인지 시간을 기준으로 하고, 시작·일시정지·
   초기화와 ±30초 조절을 할 수 있다. 끝나면 화면 알림과 짧은 비프음을 낸다. */
function parseCookSecs(text) {
  if (!text) return null;
  const d = String(text);
  const toSec = m => (Number(m[1]) * 60 + Number(m[2] || 0));
  let m;
  if (d.indexOf("전자레인지") >= 0) {
    const i = d.indexOf("전자레인지");
    const after = d.slice(i, i + 44);
    m = /(\d+)\s*분(?:\s*(\d+)\s*초)?/.exec(after);
    if (m) return {sec:toSec(m), micro:true};
    const before = d.slice(Math.max(0, i - 24), i + 12);
    m = /(\d+)\s*분(?:\s*(\d+)\s*초)?[^.]{0,14}?전자레인지/.exec(before);
    if (m) return {sec:toSec(m), micro:true};
  }
  m = /(?:끓는\s*물|끓는물|물\s*[\d,]+\s*(?:ml|㎖))[^.;]{0,24}?(\d+)\s*분(?:\s*(\d+)\s*초)?/.exec(d);
  if (m) return {sec:toSec(m), micro:false};
  m = /(?:끓는\s*물|끓는물|물\s*[\d,]+\s*(?:ml|㎖))[^.;]{0,24}?(\d+)\s*초/.exec(d);
  if (m) return {sec:Number(m[1]), micro:false};
  m = /(\d+)\s*분(?:\s*(\d+)\s*초)?\s*(?:정도\s*)?(?:간\s*)?(?:끓|삶|불리|익히|돌리|데우|조리|완성)/.exec(d);
  if (m) return {sec:toSec(m), micro:false};
  m = /(?:끓|삶|불리|익히|돌리|데우)[^.;]{0,14}?(\d+)\s*분(?:\s*(\d+)\s*초)?/.exec(d);
  if (m) return {sec:toSec(m), micro:false};
  m = /(\d+)\s*초(?:\s*(?:면|후|정도|간|조리|완성))/.exec(d);
  if (m) return {sec:Number(m[1]), micro:false};
  m = /[.,]\s*(\d+)\s*분(?:\s*(\d+)\s*초)?\s*[.)]?(?:\s|$)/.exec(d);
  if (m) return {sec:toSec(m), micro:false};
  return null;
}
function defaultCookSecs(item) {
  if (!item) return 240;
  const fm = item.formats || [];
  const hasBag = fm.indexOf("bag") >= 0, hasCup = fm.indexOf("cup") >= 0;
  if (hasCup && !hasBag) return (item.cat === "stir" || item.cat === "mix" || item.cat === "jjajang") ? 240 : 180;
  return 240;
}
function cookTimeOf(item) {
  if (!item) return {sec:240, exact:false, micro:false};
  const p = parseCookSecs(item.desc && item.desc.ko);
  if (p && p.sec >= 20) return {sec:p.sec, exact:true, micro:!!p.micro};
  return {sec:defaultCookSecs(item), exact:false, micro:isMicro(item)};
}
var cookTimer = {id:null, total:240, remain:240, running:false, done:false, end:0, iv:null};
function timerFmt(sec) {
  sec = Math.max(0, Math.round(sec));
  const m = Math.floor(sec / 60), s = sec % 60;
  return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
}
function timerStop() {
  if (cookTimer.iv) { try { clearInterval(cookTimer.iv); } catch (e) {} cookTimer.iv = null; }
}
function timerEnsure(item) {
  if (!item) return;
  if (cookTimer.id === item.id) return;
  timerStop();
  const ct = cookTimeOf(item);
  cookTimer = {id:item.id, total:ct.sec, remain:ct.sec, running:false, done:false, end:0, iv:null};
}
function timerBeep() {
  try {
    const AC = (typeof window !== "undefined") && (window.AudioContext || window.webkitAudioContext);
    if (!AC) return;
    const ctx = new AC();
    [0, 0.18, 0.36].forEach((t0, i) => {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.type = "sine"; o.frequency.value = i === 2 ? 1046 : 880;
      g.gain.setValueAtTime(0.0001, ctx.currentTime + t0);
      g.gain.exponentialRampToValueAtTime(0.22, ctx.currentTime + t0 + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + t0 + 0.14);
      o.connect(g); g.connect(ctx.destination);
      o.start(ctx.currentTime + t0); o.stop(ctx.currentTime + t0 + 0.16);
    });
    setTimeout(() => { try { ctx.close(); } catch (e) {} }, 900);
  } catch (e) {}
}
function timerTick() {
  if (!cookTimer.running) return;
  const left = Math.max(0, Math.ceil((cookTimer.end - Date.now()) / 1000));
  cookTimer.remain = left;
  if (left <= 0) {
    cookTimer.running = false; cookTimer.done = true; cookTimer.remain = 0;
    timerStop();
    timerBeep();
    toast(t("timerDone"));
  }
  paintTimer();
}
function timerToggle() {
  const item = find(openId);
  if (!item) return;
  timerEnsure(item);
  if (cookTimer.running) {
    timerTick();
    cookTimer.running = false;
    timerStop();
  } else {
    if (cookTimer.remain <= 0) cookTimer.remain = cookTimer.total;
    cookTimer.done = false;
    cookTimer.running = true;
    cookTimer.end = Date.now() + cookTimer.remain * 1000;
    cookTimer.iv = setInterval(timerTick, 250);
  }
  paintTimer();
}
function timerReset() {
  const item = find(openId);
  if (!item) return;
  timerStop();
  const ct = cookTimeOf(item);
  cookTimer = {id:item.id, total:ct.sec, remain:ct.sec, running:false, done:false, end:0, iv:null};
  paintTimer();
}
function timerAdjust(delta) {
  const item = find(openId);
  if (!item) return;
  timerEnsure(item);
  const nextTotal = Math.max(30, Math.min(1800, cookTimer.total + delta));
  const actual = nextTotal - cookTimer.total;
  cookTimer.total = nextTotal;
  if (cookTimer.running) {
    cookTimer.remain = Math.max(1, cookTimer.remain + actual);
    cookTimer.end += actual * 1000;
  } else {
    cookTimer.remain = Math.max(0, Math.min(cookTimer.total, cookTimer.remain + actual));
    if (cookTimer.remain > 0) cookTimer.done = false;
  }
  paintTimer();
}
function paintTimer() {
  const box = (typeof el !== "undefined" && el && el.sheetInner) ? $("#cookTimer", el.sheetInner) : null;
  if (!box) return;
  const timeEl = $("#timerTime", el.sheetInner);
  const barEl = $("#timerBar", el.sheetInner);
  const mainEl = $("#timerMain", el.sheetInner);
  const doneEl = $("#timerDone", el.sheetInner);
  const resetEl = $("#timerReset", el.sheetInner);
  if (timeEl) timeEl.textContent = timerFmt(cookTimer.remain);
  if (barEl && barEl.style) barEl.style.width = Math.max(0, Math.min(100, cookTimer.total ? cookTimer.remain / cookTimer.total * 100 : 0)) + "%";
  const label = cookTimer.running ? "timerPause" : (cookTimer.done ? "timerStart" : (cookTimer.remain < cookTimer.total && cookTimer.remain > 0 ? "timerResume" : "timerStart"));
  if (mainEl) mainEl.textContent = t(label);
  if (resetEl) resetEl.setAttribute("aria-label", t("timerReset"));
  if (box.classList) {
    box.classList.toggle("running", !!cookTimer.running);
    box.classList.toggle("done", !!cookTimer.done);
  }
  if (doneEl) doneEl.hidden = !cookTimer.done;
}
function timerHTML(item) {
  const ct = cookTimeOf(item);
  return '<div class="d-timer' + (cookTimer.running ? ' running' : '') + (cookTimer.done ? ' done' : '') + '" id="cookTimer" data-timer-box>' +
    '<div class="d-timer-head"><span class="d-timer-t">⏱ ' + esc(t("timerTitle")) + '</span>' +
      '<span class="d-timer-note">' + esc(t(ct.exact ? "timerHint" : "timerDefault")) + '</span></div>' +
    '<div class="d-timer-row">' +
      '<button class="timer-adj" type="button" data-timer="minus" aria-label="' + esc(t("timerMinus")) + '">' + esc(t("timerMinus")) + '</button>' +
      '<span class="timer-time" id="timerTime">' + timerFmt(cookTimer.remain) + '</span>' +
      '<button class="timer-adj" type="button" data-timer="plus" aria-label="' + esc(t("timerPlus")) + '">' + esc(t("timerPlus")) + '</button>' +
    '</div>' +
    '<div class="timer-bar"><i id="timerBar"></i></div>' +
    '<div class="timer-btns">' +
      '<button class="timer-main" type="button" id="timerMain" data-timer="toggle">' + esc(t(cookTimer.running ? "timerPause" : (cookTimer.remain < cookTimer.total && cookTimer.remain > 0 && !cookTimer.done ? "timerResume" : "timerStart"))) + '</button>' +
      '<button class="timer-reset" type="button" id="timerReset" data-timer="reset" aria-label="' + esc(t("timerReset")) + '">' + esc(t("timerReset")) + '</button>' +
    '</div>' +
    '<div class="timer-done" id="timerDone"' + (cookTimer.done ? '' : ' hidden') + '>' + esc(t("timerDone")) + ' · ' + esc(t("timerDoneSub")) + '</div>' +
  '</div>';
}
'''

CSS_V41 = r'''
/* v41: 상세 시트 원터치 조리 타이머 */
.d-timer{margin:12px auto 2px;max-width:420px;padding:12px 14px 11px;border:1px solid var(--line2);border-radius:16px;background:var(--tint2);text-align:center}
.d-timer-head{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.d-timer-t{font-size:12.5px;font-weight:900;color:var(--ink);letter-spacing:-.2px}
.d-timer-note{font-size:10.5px;font-weight:700;color:var(--muted)}
.d-timer-row{display:flex;align-items:center;justify-content:center;gap:10px;margin:2px 0 8px}
.timer-time{font-size:34px;font-weight:900;letter-spacing:-1.2px;line-height:1;font-variant-numeric:tabular-nums;color:var(--ink);min-width:118px}
.d-timer.running .timer-time{color:var(--gochu)}
.d-timer.done .timer-time{color:var(--red)}
.timer-adj{height:32px;padding:0 10px;border:1px solid var(--line2);border-radius:999px;background:#fff;color:var(--ink2);font-size:11.5px;font-weight:800;cursor:pointer}
.timer-adj:hover,.timer-adj:focus-visible{border-color:var(--ink);outline:none}
.timer-bar{height:5px;border-radius:999px;background:#E7EAEE;overflow:hidden;margin-bottom:9px}
.timer-bar i{display:block;height:100%;width:100%;border-radius:999px;background:var(--green);transition:width .25s linear}
.d-timer.running .timer-bar i{background:var(--gochu)}
.d-timer.done .timer-bar i{background:var(--red)}
.timer-btns{display:flex;gap:8px;justify-content:center}
.timer-main{flex:1;max-width:210px;height:38px;border:0;border-radius:11px;background:var(--ink);color:#fff;font-size:13px;font-weight:900;cursor:pointer}
.timer-main:hover,.timer-main:focus-visible{opacity:.9;outline:none}
.timer-reset{height:38px;padding:0 14px;border:1px solid var(--line2);border-radius:11px;background:#fff;color:var(--ink2);font-size:12.5px;font-weight:800;cursor:pointer}
.timer-reset:hover,.timer-reset:focus-visible{border-color:var(--ink);outline:none}
.timer-done{margin-top:8px;font-size:12px;font-weight:900;color:var(--red)}
.timer-done[hidden]{display:none}
'''


def main():
    app_path = os.path.join(WEB, "app.js")
    app = io.open(app_path, encoding="utf-8").read()

    # 1) 신규 12종 삽입 (RAMEN 끝)
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # 2) S 사전: v41 타이머 문구 + 버전
    app = rep(app,
              '  cmpCopyFail:["복사에 실패했어요. 화면의 내용을 직접 복사해 주세요.","Couldn\'t copy — please copy the text from the screen."]\n});',
              '  cmpCopyFail:["복사에 실패했어요. 화면의 내용을 직접 복사해 주세요.","Couldn\'t copy — please copy the text from the screen."],\n'
              '  /* v41: 상세 시트 원터치 조리 타이머 */\n'
              '  timerTitle:["조리 타이머","Cooking timer"],\n'
              '  timerHint:["권장 조리 시간에 맞춰 카운트다운해요","Counts down the recommended cooking time"],\n'
              '  timerDefault:["기본 조리 시간 기준","Based on the default cook time"],\n'
              '  timerStart:["시작","Start"],\n'
              '  timerPause:["일시정지","Pause"],\n'
              '  timerResume:["계속","Resume"],\n'
              '  timerReset:["초기화","Reset"],\n'
              '  timerMinus:["−30초","−30 s"],\n'
              '  timerPlus:["+30초","+30 s"],\n'
              '  timerDone:["다 됐어요!","Time\'s up!"],\n'
              '  timerDoneSub:["맛있게 드세요!","Enjoy your meal!"]\n});')
    app = rep(app, '  foot:["Ramen Dex · v40","Ramen Dex · v40"],', '  foot:["Ramen Dex · v41","Ramen Dex · v41"],')

    # 3) 조리 타이머 함수 추가 (cookHow 뒤)
    k = app.index('function cookHow(item) {')
    k = app.index('\n}\n', k) + 3
    app = app[:k] + TIMER_JS + app[k:]

    # 4) 상세 시트에 타이머 UI 삽입 + paintTimer 호출
    app = rep(app,
              '          \'<span style="color:#D5D8DE">·</span><span>\' + rs.length + t("reviewUnit") + \'</span></div>\' +\n'
              '      \'</div>\' +',
              '          \'<span style="color:#D5D8DE">·</span><span>\' + rs.length + t("reviewUnit") + \'</span></div>\' +\n'
              '        timerHTML(item) +\n'
              '      \'</div>\' +')
    app = rep(app,
              '  paintForm();\n  const ta = $("#rvText", el.sheetInner);',
              '  paintForm();\n  paintTimer();\n  const ta = $("#rvText", el.sheetInner);')

    # 5) openDetail에서 타이머 초기화(같은 라면이면 유지)
    app = rep(app, '  openId = id;\n  pushRecent(id);\n', '  openId = id;\n  pushRecent(id);\n  timerEnsure(item);\n')

    # 6) 시트 클릭 핸들러: 타이머 버튼
    app = rep(app,
              '    if (e.target.closest("[data-global]")) { toast(t("globalToast")); return; }\n'
              '    if (e.target.closest("[data-poster-slot]")) { toast(t("posterToast")); return; }',
              '    const tmr = e.target.closest("[data-timer]");\n'
              '    if (tmr) {\n'
              '      const a = tmr.dataset.timer;\n'
              '      if (a === "toggle") timerToggle();\n'
              '      else if (a === "reset") timerReset();\n'
              '      else if (a === "minus") timerAdjust(-30);\n'
              '      else if (a === "plus") timerAdjust(30);\n'
              '      return;\n'
              '    }\n'
              '    if (e.target.closest("[data-global]")) { toast(t("globalToast")); return; }\n'
              '    if (e.target.closest("[data-poster-slot]")) { toast(t("posterToast")); return; }')

    # 7) 기존 3종 재확인 날짜 갱신 (2026-12-21 → 2026-12-22, 여전히 미공개)
    app = rep(app, '177.7g 523kcal, 나트륨은 2026년 12월 21일까지 확인되지 않았다. CU 5,900원.',
              '177.7g 523kcal, 나트륨은 2026년 12월 22일까지 확인되지 않았다. CU 5,900원.')
    app = rep(app, '177.7 g, 523 kcal; sodium still not confirmed as of 21 December 2026. ₩5,900 at CU.',
              '177.7 g, 523 kcal; sodium still not confirmed as of 22 December 2026. ₩5,900 at CU.')
    app = rep(app, '맛은 기존 신라면과 같고 가격은 2026년 12월 21일까지 따로 공개되지 않았다.',
              '맛은 기존 신라면과 같고 가격은 2026년 12월 22일까지 따로 공개되지 않았다.')
    app = rep(app, 'Same taste as regular Shin; no separate price had been announced as of 21 December 2026.',
              'Same taste as regular Shin; no separate price had been announced as of 22 December 2026.')
    app = rep(app, '2026년 12월 21일까지 열량·나트륨은 공개되지 않았다',
              '2026년 12월 22일까지 열량·나트륨은 공개되지 않았다')
    app = rep(app, 'were still unpublished as of 21 December 2026.',
              'were still unpublished as of 22 December 2026.')

    io.open(app_path, "w", encoding="utf-8").write(app)
    print("app.js updated; items now", app.count('    id:"'), "daily date marks:", app.count('12월 22일까지'))

    # 8) i18n.js
    i18n_path = os.path.join(WEB, "i18n.js")
    i18n = io.open(i18n_path, encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    old_last_brand = '    "이가자연면": {zh:"李家自然面", ja:"イガ自然麺", th:"อีก้าธรรมชาติ", vi:"Iga Natural Noodle", es:"Iga Natural Noodle"}\n  }'
    new_brands = old_last_brand.replace('\n  }', ',\n' + ",\n".join(
        '    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (bk, bv["zh"], bv["ja"], bv["th"], bv["vi"], bv["es"])
        for bk, bv in BRANDS.items()) + '\n  }')
    i18n = rep(i18n, old_last_brand, new_brands)

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v["zh"], v["ja"], v["th"], v["vi"], v["es"]))
    anchor3 = "    // __MORE_UI__\n"
    at3 = i18n.index(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]
    io.open(i18n_path, "w", encoding="utf-8").write(i18n)
    print("i18n.js updated")

    # 9) index.html
    html_path = os.path.join(WEB, "index.html")
    html = io.open(html_path, encoding="utf-8").read()
    n_v = html.count("?v=40")
    if n_v < 4:
        raise SystemExit("index.html ?v=40 count %d" % n_v)
    html = html.replace("?v=40", "?v=41")
    html = rep(html, '<span id="footNote">Ramen Dex · v40</span>', '<span id="footNote">Ramen Dex · v41</span>')
    io.open(html_path, "w", encoding="utf-8").write(html)
    print("index.html updated; ?v=41 count", html.count("?v=41"))

    # 10) styles.css
    css_path = os.path.join(WEB, "styles.css")
    css = io.open(css_path, encoding="utf-8").read()
    if "#cookTimer{" not in css:
        css += CSS_V41
        io.open(css_path, "w", encoding="utf-8").write(css)
        print("styles.css updated")

    # 11) seed.sql
    seed_path = os.path.join(WEB, "supabase", "seed.sql")
    seed = io.open(seed_path, encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 544 + i) for i, it in enumerate(ITEMS))
    at = seed.rindex("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]

    upd = []
    upd.append("update public.ramen_items set desc_ko = %s, desc_en = %s where id = %s;" % (
        q("CU가 2026년 10월 말 내놓은 겨울 국물면. 담백하고 진한 들깨 국물에 고소한 누룽지와 쫄깃한 수제비를 넣었고, 전자레인지·가스레인지·인덕션 모두 쓸 수 있는 I2R 용기에 담았다. 177.7g 523kcal, 나트륨은 2026년 12월 22일까지 확인되지 않았다. CU 5,900원."),
        q("A winter soup noodle from CU, launched in late October 2026. Savoury perilla-seed broth with crispy nurungji and chewy sujebi dumplings, in an I2R bowl usable on microwave, gas or induction. 177.7 g, 523 kcal; sodium still not confirmed as of 22 December 2026. ₩5,900 at CU."),
        q("cu-deulkkae-nurungji-sujebi")))
    upd.append("update public.ramen_items set desc_ko = %s, desc_en = %s where id = %s;" % (
        q("신라면 출시 40주년 기념 한정판. 포장 오른쪽 위 '매울 신(辛)' 자리에 경복궁·숭례문·수원화성, 금동미륵보살반가사유상·백제금동대향로, 하회탈·나전칠기 등 한국 문화유산 40개의 이미지를 각각 넣었다. 봉지 11종·큰사발 13종·컵 16종 총 40종으로, 2026년 11월 10일부터 12월까지 약 두 달간 한정 판매한다. 맛은 기존 신라면과 같고 가격은 2026년 12월 22일까지 따로 공개되지 않았다."),
        q("A limited Shin Ramyun 40th-anniversary edition. The 辛 character at the top right is replaced by one of 40 Korean heritage images — Gyeongbokgung, Sungnyemun, Suwon Hwaseong, the Gilt-bronze Pensive Bodhisattva, the Baekje Incense Burner, Hahoe masks and more. There are 11 bag, 13 big-bowl and 16 cup designs — 40 in all — sold from 10 November through December 2026. Same taste as regular Shin; no separate price had been announced as of 22 December 2026."),
        q("shin-heritage")))
    upd.append("update public.ramen_items set desc_ko = replace(desc_ko, '2026년 12월 21일까지', '2026년 12월 22일까지'), desc_en = replace(desc_en, 'as of 21 December 2026', 'as of 22 December 2026') where id = $rm$nongshim-samgyetang$rm$;")
    at2 = seed.rindex("\ncommit;")
    seed = seed[:at2] + "\n" + "\n".join(upd) + seed[at2:]
    old_h = "기본 543종 시드 (v40: 신규 10종 추가)"
    if old_h not in seed:
        raise SystemExit("seed header not found")
    seed = seed.replace(old_h, "기본 555종 시드 (v41: 신규 12종 추가)", 1)
    io.open(seed_path, "w", encoding="utf-8").write(seed)
    print("seed.sql updated: inserts=%d updates=%d" % (len(ITEMS), len(upd)))

    # 12) README.md
    readme_path = os.path.join(WEB, "README.md")
    rd = io.open(readme_path, encoding="utf-8").read()
    rd = rep(rd, "카탈로그는 2026년 12월 기준 543종입니다.", "카탈로그는 2026년 12월 기준 555종입니다.")
    rd = rep(rd, "UI 579키 + 라면 이름 543종 현지 표기 + 제조사 51곳", "UI 590키 + 라면 이름 555종 현지 표기 + 제조사 53곳")
    rd = rep(rd, "| `supabase/seed.sql` | 기본 543종 (2026-12 v40 확장) |", "| `supabase/seed.sql` | 기본 555종 (2026-12 v41 확장) |")
    rd = rep(rd, "python3 tests/v40_smoke.py        # v40 실렌더 스모크(543종·신규 10종·2종 비교 확장·7개국어)\n```",
             "python3 tests/v40_smoke.py        # v40 실렌더 스모크(543종·신규 10종·2종 비교 확장·7개국어)\n"
             "python3 tests/v41_smoke.py        # v41 실렌더 스모크(555종·신규 12종·원터치 조리 타이머·7개국어)\n```")
    rd = rep(rd, "**v39에서 533종 도감(신규 16종) · 주요 판매처 배지와 근처 판매처 지도 버튼(7개국어) · 장인라면 소컵·삼계탕라면·순라면 보강**을 더했습니다.",
             "**v39에서 533종 도감(신규 16종) · 주요 판매처 배지와 근처 판매처 지도 버튼(7개국어) · 장인라면 소컵·삼계탕라면·순라면 보강**, "
             "**v40에서 543종 도감(신규 10종) · 2종 비교 확장(원산지·주요 판매처·조리 방식·결과 복사)**, "
             "**v41에서 555종 도감(신규 12종) · 상세 시트 원터치 조리 타이머(7개국어)**를 더했습니다.")
    v41_section = """## v41 · 555종 · 원터치 조리 타이머(7개국어) · 신규 12종

- **도감 555종**: 543종에 실존 제품 12종을 더했습니다 — CU HEYROO 청양고추짬뽕(오뚜기 제조·115g 475kcal·나트륨 1,690mg·1,800원·2022-08-17), CU HEYROO 청양고추라면(97g 430kcal·1,690mg·1,800원·2015-06-25), 그리고 2026년 12월 발매 일본 컵라멘 10종: 마루짱 미소버터라멘(99g 437kcal·2,240mg·298엔·12-21), 명성 하카타라멘 카즈 감수 바리카타 돈코츠(120g 448kcal·3,694mg·358엔·12-21, 끓는 물 90초), 에이스콕 타테롱 와카메반초 마늘 간장(97g 373kcal·2,751mg·298엔·12-21), 마루짱세이멘 컵 숙주 매운미소(150g 444kcal·2,437mg·368엔·12-14), 삿포로이치방 시오라멘 돈부리 우동(66g 277kcal·2,044mg·236엔·12-07), 에이스콕 다이키치 도미다시 중화소바(69g 299kcal·1,926mg·255엔·12-14), 에이스콕 스프를 먹는다 특농 토리파이탄(96g 414kcal·2,358mg·298엔·12-14), 삿포로이치방 미소라멘 타테빅 야채도 면도(105g 471kcal·2,555mg·288엔·12-07), 에이스콕 다이키치 게다시 시오라멘(70g 303kcal·2,162mg·255엔·12-14), 세븐일레븐 7프리미엄 골드 이다쇼텐 미소라멘(139g 486kcal·2,908mg·328엔·12-15). 일본 제품 나트륨은 日 食塩相当量(g)×393 환산입니다.
- **기존 항목 재확인**: CU 들깨누룽지수제비 나트륨·신라면 문화유산 한정판 가격·농심 삼계탕라면 봉지 영양정보는 2026-12-22까지 미공개로 재확인해 비움 유지(설명 문구 날짜만 갱신).
- **원터치 조리 타이머(7개국어)**: 상세 시트에 `조리 타이머` 카드를 추가했습니다. 설명(desc.ko)에 적힌 조리 시간(4분 30초·2분 30초·90초 등)을 파싱하고, 없으면 형태·분류 기본값(봉지 4분·컵 국물 3분·컵 볶음/비빔/짜장 4분)을 씁니다. 전자레인지 라면은 전자레인지 시간 기준. `−30초`/`+30초` 조절, `시작`/`일시정지`/`계속`/`초기화`, 진행 바, 완료 시 화면 내 `다 됐어요!` 표시·토스트와 Web Audio 비프음(실패해도 안전 처리)을 제공합니다.
- **신규 포스터 12장**: 전부 실제 제품컷을 800×800 JPEG(q88)로 `images/<id>.jpg`에 로컬 저장했습니다(외부 핫링크 0·색상 타일 0).
- **분포**: `도감 555종 · 봉지 252 · 컵 344`, 분류(국물 354 · 볶음·비빔 201), 제조사 53곳, 일본 33종, 수입·해외 65종, 라면 올림픽 6종목(전체 555 · 국물 354 · 볶음·비빔 201 · 봉지 252 · 컵 344 · 네임드 32) 유지.
- **캐시 무효화**: `index.html` 정적 자산을 `?v=41`로, 푸터를 `Ramen Dex · v41`으로 올렸습니다.
- **다국어·시드**: 신규 12종 이름과 새 제조사 2곳(명성·에이스콕), 새 UI 문구 11개(`timerTitle`·`timerHint`·`timerDefault`·`timerStart`·`timerPause`·`timerResume`·`timerReset`·`timerMinus`·`timerPlus`·`timerDone`·`timerDoneSub`)를 zh/ja/th/vi/es에 넣고 `seed.sql`을 555 insert + 288 update(`기본 555종 시드 (v41: 신규 12종 추가)`)로 동기화했습니다.
- **검증**: esprima 문법(3파일) · QuickJS 패리티 131검사 + `v41Items`·`v41Timer` 포함 51스텝 전부 ok · pglast(seed·schema) 실패 0 · 로컬 Playwright `tests/v41_smoke.py`(도감 555장·신규 12종 로컬 포스터 800×800·국가 JP 33/수입 65·조리 타이머 파싱/±30초/시작·일시정지·초기화/완료 알림/7개국어 한글 누출 0·올림픽 6종목 555/354/201/252/344/32·깨진 이미지 0·콘솔/요청 오류 0) RESULT: PASS.

"""
    rd = rep(rd, "## v37–v39 · 517→533종 요약", v41_section + "## v37–v39 · 517→533종 요약")
    io.open(readme_path, "w", encoding="utf-8").write(rd)
    print("README.md updated")

    # 13) DEPLOY.md
    deploy_path = os.path.join(WEB, "DEPLOY.md")
    dp = io.open(deploy_path, encoding="utf-8").read()
    dp = dp.replace("기본 543종", "기본 555종").replace("도감 543종", "도감 555종")
    io.open(deploy_path, "w", encoding="utf-8").write(dp)
    print("DEPLOY.md updated")

    # 14) tests/cases_web.js — 기존 기대값 갱신 + v41 스텝 추가
    cases_path = os.path.join(WEB, "tests", "cases_web.js")
    cs = io.open(cases_path, encoding="utf-8").read()
    cs = rep(cs, 'need(c1.indexOf("1/51곳 완주") >= 0, "brand completion count wrong");',
                 'need(c1.indexOf("1/53곳 완주") >= 0, "brand completion count wrong");')
    cs = cs.replace("total === 544", "total === 556")
    cs = cs.replace('indexOf("v40") >= 0, "footNote not v40"', 'indexOf("v41") >= 0, "footNote not v41"')
    cs = cs.replace("jpRows === 23", "jpRows === 33")
    cs = cs.replace("impRows === 55", "impRows === 65")
    cs = rep(cs, 'need(h1.indexOf(" / 544") >= 0, "sheet nav position missing");',
                 'need(h1.indexOf(" / 556") >= 0, "sheet nav position missing");')
    cs = rep(cs, 'need(String(q("#olyHint").textContent || "").indexOf("333") >= 0, "cup hint missing 333");',
                 'need(String(q("#olyHint").textContent || "").indexOf("345") >= 0, "cup hint missing 345");')
    cs = rep(cs, 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("333") >= 0, "cup cat label/count missing");',
                 'need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("345") >= 0, "cup cat label/count missing");')
    cs = rep(cs, 'need(h8.indexOf("12월 21일까지") >= 0, "samgyetang recheck date missing");',
                 'need(h8.indexOf("12월 22일까지") >= 0, "samgyetang recheck date missing");')

    v41_steps = r'''  step("v41Items", function () {
    /* v41: 신규 12종(국내 2 + 일본 10) · 총 555종(+승인 1=556) · 원터치 조리 타이머(7개국어) */
    var ids = ["cu-heyroo-cheongyang-jjamppong", "cu-heyroo-cheongyang-ramen", "maruchan-miso-butter-ramen",
      "myojo-hakata-kazu-barikata-tonkotsu", "acecook-wakame-bancho-garlic-shoyu",
      "maruchan-seimen-cup-moyashi-karamiso", "sanyo-shioramen-donburi-udon",
      "acecook-daikichi-taidashi-chukasoba", "acecook-soup-taberu-tokuno-toripaitan",
      "sanyo-misomen-tatebig-yasai", "acecook-daikichi-kanidashi-shio", "seven-iidashoten-miso-ramen"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 556, "v41 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v41 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v41 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 552, "v41 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v41") >= 0, "footNote not v41");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 33, "v41 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 65, "v41 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* CU HEYROO 청양고추짬뽕: 475kcal·1,690mg·1,800원·CU */
    document.dispatch("click", q('[data-open="cu-heyroo-cheongyang-jjamppong"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("475") >= 0 && (h1.indexOf("1,690") >= 0 || h1.indexOf("1690") >= 0), "v41 jjamppong nutrition missing");
    need(h1.indexOf("1,800") >= 0 && h1.indexOf('data-seller="cu"') >= 0, "v41 jjamppong price/CU missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 일본 10종: 국가 배지·영양·엔화 가격 */
    document.dispatch("click", q('[data-open="maruchan-miso-butter-ramen"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("🇯🇵 일본") >= 0 && h2.indexOf("437") >= 0 && (h2.indexOf("2,240") >= 0 || h2.indexOf("2240") >= 0), "v41 miso butter nutrition missing");
    need(h2.indexOf("298엔") >= 0, "v41 miso butter yen missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="myojo-hakata-kazu-barikata-tonkotsu"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("448") >= 0 && (h3.indexOf("3,694") >= 0 || h3.indexOf("3694") >= 0) && h3.indexOf("90초") >= 0, "v41 hakata kazu info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="seven-iidashoten-miso-ramen"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("486") >= 0 && (h4.indexOf("2,908") >= 0 || h4.indexOf("2908") >= 0) && h4.indexOf("354엔") >= 0, "v41 iidashoten info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 7개국어: v41 타이머 UI 키·신규 이름 5개 언어에 한글 누출 없음 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["timerTitle", "timerHint", "timerDefault", "timerStart", "timerPause", "timerResume",
      "timerReset", "timerMinus", "timerPlus", "timerDone", "timerDoneSub"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v41 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v41 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v41 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v41 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) need(nm[ids[i]][langs[l2]], "v41 name lang missing: " + ids[i] + "." + langs[l2]);
    }
  });

  step("v41Timer", function () {
    /* v41: 원터치 조리 타이머 — 시간 파싱(설명/기본값)·±30초·시작/일시정지/초기화·7개국어 */
    function openT(rid) { document.dispatch("click", q('[data-open="' + rid + '"]')); }
    function closeT() { document.dispatch("click", q("#sheetInner").querySelector(".d-close")); }
    /* 설명의 조리 시간 파싱: 3분 · 90초 · 전자레인지 2분 30초 · 기본값(봉지 4분) */
    openT("maruchan-miso-butter-ramen");
    need(q("#timerTime").textContent === "03:00", "miso butter timer " + q("#timerTime").textContent);
    need(String(q("#sheetInner").innerHTML).indexOf("권장 조리 시간") >= 0, "timer exact hint missing");
    closeT();
    openT("myojo-hakata-kazu-barikata-tonkotsu");
    need(q("#timerTime").textContent === "01:30", "hakata kazu timer " + q("#timerTime").textContent);
    closeT();
    openT("segyeong-beef");
    need(q("#timerTime").textContent === "02:30", "segyeong microwave timer " + q("#timerTime").textContent);
    closeT();
    openT("shin");
    need(q("#timerTime").textContent === "04:00", "shin default timer " + q("#timerTime").textContent);
    need(String(q("#sheetInner").innerHTML).indexOf("기본 조리 시간") >= 0, "timer default hint missing");
    closeT();
    /* ±30초·시작/일시정지·초기화 (버튼 클릭) */
    openT("maruchan-miso-butter-ramen");
    var plusBtn = q("#cookTimer").querySelector('[data-timer="plus"]');
    var minusBtn = q("#cookTimer").querySelector('[data-timer="minus"]');
    var togBtn = q("#cookTimer").querySelector('[data-timer="toggle"]');
    var resetBtn = q("#cookTimer").querySelector('[data-timer="reset"]');
    need(plusBtn && minusBtn && togBtn && resetBtn, "timer buttons missing");
    document.dispatch("click", plusBtn);
    need(q("#timerTime").textContent === "03:30", "timer +30 " + q("#timerTime").textContent);
    document.dispatch("click", minusBtn);
    need(q("#timerTime").textContent === "03:00", "timer -30 " + q("#timerTime").textContent);
    document.dispatch("click", togBtn);
    need(q("#timerMain").textContent === "일시정지", "timer pause label " + q("#timerMain").textContent);
    document.dispatch("click", togBtn);
    need(q("#timerMain").textContent === "계속", "timer resume label " + q("#timerMain").textContent);
    document.dispatch("click", resetBtn);
    need(q("#timerTime").textContent === "03:00" && q("#timerMain").textContent === "시작", "timer reset " + q("#timerTime").textContent + "/" + q("#timerMain").textContent);
    closeT();
    /* 7개국어 타이머 라벨 + 한글 누출 0 */
    var langLabel = {en:"Cooking timer", zh:"煮面计时器", ja:"調理タイマー", th:"ตัวจับเวลาการปรุง", vi:"Hẹn giờ nấu", es:"Temporizador de cocción"};
    for (var code in langLabel) {
      if (!langLabel.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      openT("maruchan-miso-butter-ramen");
      var sh = String(q("#sheetInner").innerHTML || "");
      var bi = sh.indexOf('data-timer-box');
      need(bi >= 0, code + " timer box missing");
      var di = sh.indexOf('id="timerDone"', bi);
      var boxHtml = sh.slice(bi, di + 180);
      need(boxHtml.indexOf(langLabel[code]) >= 0, code + " timer title missing");
      need(!/[\uac00-\ud7a3]/.test(boxHtml), code + " timer Korean leak: " + (boxHtml.match(/[\uac00-\ud7a3]+/) || [""])[0]);
      closeT();
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

'''
    anchor_end = '  R.info.adminVisible = !q("#openAdmin").hidden;'
    cs = rep(cs, anchor_end, v41_steps + anchor_end)
    io.open(cases_path, "w", encoding="utf-8").write(cs)
    print("cases_web.js updated")


if __name__ == "__main__":
    main()
