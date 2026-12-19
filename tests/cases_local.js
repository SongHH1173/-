/* =========================================================
   로컬(설정 없음) 모드 기능 점검 — v8과 v9에 같은 순서로 적용
   결과는 해시/개수만 남겨 두 실행을 그대로 비교한다.
   ========================================================= */
(function () {
  var R = { steps: [], counts: {}, hashes: {} };
  function q(sel) { return document.querySelector(sel); }
  function root(sel) { return document.querySelector(sel); }
  function all(sel, r) { return r ? r.querySelectorAll(sel) : document.querySelectorAll(sel); }
  function count(s, needle) {
    var n = 0, i = 0;
    s = String(s || "");
    while ((i = s.indexOf(needle, i)) >= 0) { n++; i += needle.length; }
    return n;
  }
  function hash(s) {
    s = String(s == null ? "" : s);
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    return h.toString(16);
  }
  function snap(tag) {
    var html = {
      grid: q("#grid").innerHTML,
      rank: q("#rankList").innerHTML,
      price: q("#priceList").innerHTML,
      pet: q("#petList").innerHTML,
      t5: q("#t5List").innerHTML,
      hero: q("#heroArt").innerHTML,
      sheet: q("#sheetInner").innerHTML,
      admin: q("#adminInner").innerHTML
    };
    /* v14에서 카드마다 붙은 찜 버튼은 ramen-web에만 있는 UI다.
       v8 스냅샷과 겹쳐 보이는 나머지 마크업이 같은지 비교하려고 걷어낸다. */
    html.grid = String(html.grid || "").replace(/<button class="card-fav"[\s\S]*?<\/button>/g, "");
    /* v22의 2종 비교 버튼도 ramen-web에만 있는 UI라 같은 이유로 걷어낸다. */
    html.grid = String(html.grid).replace(/<button class="card-cmp[\s\S]*?<\/button>/g, "");
    /* v36: 카드 위 국가 배지(국기+국가 이름)도 ramen-web에만 있는 UI라 걷어낸다. */
    html.grid = String(html.grid).replace(/<span class="card-country">[\s\S]*?<\/span>/g, "");
    R.hashes[tag] = {};
    Object.keys(html).forEach(function (k) { R.hashes[tag][k] = hash(html[k]); });
    R.counts[tag] = {
      grid: count(html.grid, "data-open="),
      rank: count(html.rank, "class=\"rank-row"),
      price: count(html.price, "class=\"pr-row"),
      pet: count(html.pet, "data-pet="),
      t5: count(html.t5, "class=\"t5-row"),
      heroName: q("#heroName").textContent,
      petSum: q("#petSum").innerHTML.replace(/<[^>]*>/g, ""),
      t5Sum: q("#t5Sum").textContent,
      badge: q("#adminBadge").textContent
    };
  }
  function step(name, fn) {
    try { fn(); R.steps.push(name + ":ok"); }
    catch (e) { R.steps.push(name + ":FAIL " + (e && e.message ? e.message : String(e))); }
  }

  step("boot", function () {
    if (!q("#grid").innerHTML) throw new Error("grid empty");
    if (!q("#rankList").innerHTML) throw new Error("rank empty");
  });
  snap("initial");

  step("review", function () {
    var card = all('[data-open="shin"]')[0];
    if (!card) throw new Error("shin card missing");
    document.dispatch("click", card);
    var stars = all("[data-star]", q("#sheetInner"));
    if (stars.length !== 5) throw new Error("stars " + stars.length);
    document.dispatch("click", stars[3]);
    var ta = q("#rvText");
    if (!ta) throw new Error("textarea missing");
    ta.value = "국물이 진하고 면이 쫄깃해요";
    document.dispatch("input", ta);
    var submit = q("#submitReview");
    if (!submit) throw new Error("submit missing");
    if (submit.disabled) throw new Error("submit disabled");
    document.dispatch("click", submit);
  });
  snap("afterReview");

  step("top5", function () {
    var add = q("#t5Add");
    if (!add) throw new Error("t5Add missing");
    document.dispatch("click", add);
    var picks = all("[data-t5pick]");
    var pick = null;
    for (var i = 0; i < picks.length; i++) if (picks[i].dataset.t5pick === "shin") pick = picks[i];
    if (!pick) throw new Error("picker has no shin");
    document.dispatch("click", pick);
    var add2 = q("#t5Add");
    document.dispatch("click", add2);
    var picks2 = all("[data-t5pick]");
    var pick2 = null;
    for (var j = 0; j < picks2.length; j++) if (picks2[j].dataset.t5pick === "jin-spicy") pick2 = picks2[j];
    if (!pick2) throw new Error("picker has no jin-spicy");
    document.dispatch("click", pick2);
    document.dispatch("click", q("#t5Save"));
  });
  snap("afterTop5");

  step("cheer", function () {
    var btns = all("[data-cheer]");
    var target = null;
    for (var i = 0; i < btns.length; i++) if (btns[i].dataset.cheer === "ibaeknyang") target = btns[i];
    if (!target) throw new Error("cheer button missing");
    document.dispatch("click", target);
  });
  snap("afterCheer");

  step("memo", function () {
    var btn = all('[data-memo="giseumyeon"]')[0];
    if (!btn) throw new Error("memo button missing");
    document.dispatch("click", btn);
    var inp = q("#petInput");
    if (!inp) throw new Error("memo input missing");
    inp.value = "중학교 때 매일 먹었는데";
    document.dispatch("input", inp);
    var send = all('[data-petsend="giseumyeon"]')[0];
    if (!send) throw new Error("memo send missing");
    document.dispatch("click", send);
  });
  snap("afterMemo");

  step("report", function () {
    document.dispatch("click", q("#addReport"));
    var name = q("#rpName");
    if (!name) throw new Error("report form missing");
    name.value = "테스트라면";
    q("#rpBrand").value = "테스트식품";
    q("#rpDesc").value = "테스트용 제보";
    q("#rpDate").value = "2026-11-01";
    var btn = q("#rpSubmit");
    if (!btn) throw new Error("report submit missing");
    document.dispatch("click", btn);
  });
  snap("afterReport");

  step("admin", function () {
    document.dispatch("click", q("#openAdmin"));
    var pin = q("#adPin");
    if (!pin) throw new Error("pin field missing");
    pin.value = "0000";
    document.dispatch("click", q("#adPinGo"));
    if (!q("#adminInner").innerHTML) throw new Error("admin list empty");
    var ap = all('[data-approve="seed-sacheon"]')[0];
    if (!ap) throw new Error("approve button missing");
    document.dispatch("click", ap);
  });
  snap("afterApprove");

  step("olympics", function () {
    document.dispatch("click", all('[data-tab="olympics"]')[0]);
    document.dispatch("click", all('[data-olycat="stir"]')[0]);
    document.dispatch("click", all('[data-olysize="8"]')[0]);
    document.dispatch("click", q("#olyStart"));
    for (var i = 0; i < 10; i++) {
      var cards = all("[data-oly]", q("#olyPlay"));
      if (!cards.length) break;
      document.dispatch("click", cards[0]);
    }
    if (!q("#olyHist").innerHTML) throw new Error("oly history empty");
  });

  step("lang", function () {
    document.dispatch("click", all('[data-lang="en"]')[0]);
    if (String(q("#grid").innerHTML).indexOf("Shin Ramyun") < 0) throw new Error("english names missing");
  });
  snap("afterEnglish");

  var raw = localStorage.getItem("ramenDex:v3") || "";
  var data = null;
  try { data = JSON.parse(raw); } catch (e) {}
  /* v10에서 추가된 국가 저장분(country·countryPicked)은 v8 스냅샷에 없는 필드라
     비교용 코어에서 빼고 나머지 저장 내용만 대조한다. */
  var core = data ? JSON.parse(JSON.stringify(data)) : null;
  if (core) {
    delete core.country;
    delete core.countryPicked;
    Object.keys(core.reviews || {}).forEach(function (k) {
      (core.reviews[k] || []).forEach(function (r) { delete r.country; });
    });
  }
  var coreRaw = core ? JSON.stringify(core) : "";
  R.local = {
    bytes: coreRaw.length,
    hash: hash(coreRaw),
    lang: data ? data.lang : null,
    reviewItems: data ? Object.keys(data.reviews || {}) : [],
    reviewCount: data ? Object.keys(data.reviews || {}).reduce(function (n, k) { return n + (data.reviews[k] || []).length; }, 0) : 0,
    top5: data ? data.top5 : null,
    cheers: data ? Object.keys(data.petition.cheers || {}) : [],
    memos: data ? Object.keys(data.petition.memos || {}).map(function (k) { return k + ":" + data.petition.memos[k].length; }) : [],
    pending: data ? (data.pending || []).length : 0,
    approved: data ? (data.approved || []).length : 0,
    rejected: data ? (data.rejected || []).length : 0,
    olympics: data ? (data.olympics.history || []).length : 0,
    adminOk: data ? data.adminOk : null
  };
  R.sheetHasReview = q("#sheetInner").innerHTML.indexOf("국물이 진하고") >= 0;
  globalThis.__RESULT = JSON.stringify(R);
})();
