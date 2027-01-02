/* =========================================================
   v11 신규 기능 전용 점검 (ramen-web 전용, v8에는 없는 화면)
   - 간편 제보(사진 없이 한 줄만), 필수값 검사
   - 관리자 검수: 제보를 열어 값 고친 뒤 승인
   - 이미 승인된 라면의 포스터 교체 저장
   - 개발자에게 한마디 제출 → 관리자 피드백 탭에서 확인
   - 로컬 모드 PIN 0000 경로가 그대로인지
   결과는 __RESULT2 로 넘긴다.
   ========================================================= */
(function () {
  var R = { steps: [], fails: [], info: {} };
  function q(sel) { return document.querySelector(sel); }
  function all(sel, r) { return r ? r.querySelectorAll(sel) : document.querySelectorAll(sel); }
  function step(name, fn) {
    try { fn(); R.steps.push(name + ":ok"); }
    catch (e) { R.steps.push(name + ":FAIL " + (e && e.message ? e.message : String(e))); R.fails.push(name); }
  }
  function store() {
    try { return JSON.parse(localStorage.getItem("ramenDex:v3") || "{}"); } catch (e) { return {}; }
  }
  function feedbackStore() {
    try { return JSON.parse(localStorage.getItem("ramenDex:feedback:v1") || "[]"); } catch (e) { return []; }
  }
  function need(cond, msg) { if (!cond) throw new Error(msg); }
  function isHidden(el) { return !el || el.getAttribute("hidden") !== null; }

  step("boot", function () {
    need(q("#grid").innerHTML, "grid empty");
    need(q("#adminBadge").textContent === "2", "badge " + q("#adminBadge").textContent);
    need(!q("#openAdmin").hidden, "admin button hidden in local mode");
  });

  step("simpleReport", function () {
    document.dispatch("click", q("#addReport"));
    var memo = q("#rpMemo");
    need(memo, "memo field missing");
    need(q("#rpPhotoBox"), "photo box missing");
    memo.value = "옛날에 먹던 옛날라면 찾아주세요";
    document.dispatch("input", memo);
    need(isHidden(q("#rpMore")), "detail fold should start hidden");
    document.dispatch("click", q("#rpSubmit"));
    var p = store().pending || [];
    need(p.length === 3, "pending " + p.length);
    var rec = p[p.length - 1];
    need(rec.memo === "옛날에 먹던 옛날라면 찾아주세요", "memo not saved: " + rec.memo);
    need(rec.name === "옛날에 먹던 옛날라면 찾아주세요", "name from memo: " + rec.name);
    need(!rec.photoData, "photo should be empty");
  });

  step("reportNeedsOne", function () {
    document.dispatch("click", q("#addReport"));
    document.dispatch("click", q("#rpSubmit"));
    need((store().pending || []).length === 3, "empty report was accepted");
    need(String(q("#toast").textContent).indexOf("사진이나") >= 0, "no warning toast: " + q("#toast").textContent);
    document.dispatch("click", q("[data-rclose]"));
  });

  step("detailToggle", function () {
    document.dispatch("click", q("#addReport"));
    var memo = q("#rpMemo");
    memo.value = "접기 테스트";
    document.dispatch("input", memo);
    document.dispatch("click", q("[data-rmore]"));
    need(!isHidden(q("#rpMore")), "detail fold did not open");
    need(q("#rpMemo").value === "접기 테스트", "memo lost on toggle: " + q("#rpMemo").value);
    document.dispatch("click", q("[data-rmore]"));
    need(isHidden(q("#rpMore")), "detail fold did not close");
    document.dispatch("click", q("[data-rclose]"));
  });

  step("adminPin", function () {
    document.dispatch("click", q("#openAdmin"));
    var pin = q("#adPin");
    need(pin, "pin field missing");
    pin.value = "0000";
    document.dispatch("click", q("#adPinGo"));
    need(q('[data-adtab="queue"]'), "queue tab missing");
    need(q('[data-adtab="dex"]'), "dex tab missing");
    need(q('[data-adtab="fb"]'), "feedback tab missing");
    need(all(".ad-card", q("#adminInner")).length === 3, "queue cards " + all(".ad-card", q("#adminInner")).length);
  });

  step("reviewEditApprove", function () {
    var edit = q('[data-adedit="seed-rolyeol"]');
    need(edit, "review button missing");
    document.dispatch("click", edit);
    need(q("#adNameKo"), "editor missing");
    q("#adNameKo").value = "로열라면 수정";
    q("#adBrandKo").value = "오뚜기";
    q("#adDescKo").value = "관리자가 고친 설명";
    q("#adPriceBag").value = "1500";
    q("#adAx-heat").value = "5";
    q("#adCat").value = "stir";
    document.dispatch("click", q("#adApprove"));
    need(q("#grid").innerHTML.indexOf("로열라면 수정") >= 0, "approved item not in dex");
    var st = store();
    need(st.pending.length === 2, "pending after approve " + st.pending.length);
    need(st.approved.length === 1, "approved " + st.approved.length);
    need(st.itemEdits && Object.keys(st.itemEdits).length === 1, "itemEdits not saved");
  });

  step("approvedItemEdit", function () {
    document.dispatch("click", q('[data-adtab="dex"]'));
    var row = q('[data-aditem="shin"]');
    need(row, "dex edit row missing");
    document.dispatch("click", row);
    need(q("#adPosterUrl"), "item editor missing");
    q("#adPosterUrl").value = "https://example.com/shin-poster.jpg";
    q("#adNameEn").value = "Shin Ramyun Fixed";
    document.dispatch("click", q("#adSave"));
    need(q("#grid").innerHTML.indexOf("example.com/shin-poster.jpg") >= 0, "poster not applied to grid");
    var st = store();
    need(st.itemEdits && st.itemEdits.shin, "item edit not persisted");
    need(st.itemEdits.shin.poster_url === "https://example.com/shin-poster.jpg", "poster url patch wrong");
    need(st.itemEdits.shin.name_en === "Shin Ramyun Fixed", "name_en patch wrong");
  });

  step("feedback", function () {
    document.dispatch("click", q("[data-aclose]"));
    document.dispatch("click", q("#fbOpen"));
    need(q("#fbBody"), "feedback form missing");
    document.dispatch("click", q("#fbSubmit"));
    need(feedbackStore().length === 0, "empty feedback was accepted");
    q("#fbContact").value = "테스터";
    q("#fbBody").value = "컵라면만 모아 보는 필터를 만들어 주세요";
    document.dispatch("click", q("#fbSubmit"));
    var fb = feedbackStore();
    need(fb.length === 1, "feedback not saved: " + fb.length);
    need(fb[0].body.indexOf("컵라면") >= 0, "feedback body wrong");
    need(String(q("#fbInner").innerHTML).indexOf("고마워요") >= 0, "thanks screen missing");
    document.dispatch("click", q("[data-fbclose]"));
  });

  step("feedbackInAdmin", function () {
    document.dispatch("click", q("#openAdmin"));
    document.dispatch("click", q('[data-adtab="fb"]'));
    var html = q("#adminInner").innerHTML;
    need(html.indexOf("컵라면만 모아 보는 필터") >= 0, "feedback not shown to admin");
    need(html.indexOf("테스터") >= 0, "feedback author not shown");
  });

  step("rejectFlow", function () {
    document.dispatch("click", q('[data-adtab="queue"]'));
    var rj = q('[data-reject="seed-sacheon"]');
    need(rj, "reject button missing");
    document.dispatch("click", rj);
    var st = store();
    need(st.pending.length === 1, "pending after reject " + st.pending.length);
    need(st.rejected.length === 1, "rejected " + st.rejected.length);
  });

  step("compare", function () {

    var a = q('[data-cmp="shin"]');
    need(a, "compare buttons missing");
    document.dispatch("click", a);
    var b = q('[data-cmp="jin-spicy"]');
    need(b, "second compare button missing");
    document.dispatch("click", b);
    var tray = null, i, kids = (document.body && document.body.children) || [];
    for (i = 0; i < kids.length; i++) if (String(kids[i].className).indexOf("cmp-tray") >= 0) tray = kids[i];
    need(tray && String(tray.className).indexOf("show") >= 0, "compare tray not shown");
    var html = String(tray.innerHTML);
    need(html.indexOf("2/2") >= 0, "compare count wrong");
    need(html.indexOf("data-cmpopen") >= 0 && html.indexOf("disabled") < 0, "compare open still disabled");
    /* 모달 열기·비우기는 실제 브라우저에서 확인한다(DOM 셰임이 동적 노드의
       부모 사슬을 따라가지 못한다). 여기서는 담기·개수·버튼 활성까지 본다. */
    need(html.indexOf("data-cmpclear") >= 0, "compare clear button missing");
  });

  step("taste", function () {
    /* 카드의 찜 버튼 3개를 눌러 취향 기록을 만들고, 요약 버튼이 뜨고 모달이 열리는지까지 본다.
       모달 내부 채우기·문구는 DOM 셰임이 따라가지 못해 실제 브라우저에서 확인한다. */
    var ids = ["shin", "jin-spicy", "buldak"], i;
    for (i = 0; i < ids.length; i++) {
      var b = q('[data-fav="' + ids[i] + '"]');
      need(b, "fav button missing " + ids[i]);
      document.dispatch("click", b);
    }
    need(String((q('[data-fav="shin"]') || {}).className).indexOf("on") >= 0, "fav not saved");
    var btn = q('[data-taste="1"]');
    need(btn, "taste button missing");
    document.dispatch("click", btn);
    var m = null, kids = (document.body && document.body.children) || [];
    for (i = 0; i < kids.length; i++) if (String(kids[i].className).indexOf("cmp-modal") >= 0) m = kids[i];
    need(m && String(m.className).indexOf("open") >= 0, "taste modal not open");
  });

  step("priceBand", function () {
    /* v24: 가격대 칩 4개(전체·1,000원 이하·1,000~1,500원·1,500원 초과).
       셰임의 querySelectorAll은 하위 선택자를 못 다루므로 그리드 HTML 문자열로 센다. */
    var chips = all("[data-pband]");
    need(chips.length === 4, "price band chips " + chips.length);

    function gridHtml() { return String(q("#grid").innerHTML); }
    function cardCount() {
      var s = gridHtml(), n = 0, i = 0;
      while ((i = s.indexOf("data-open=", i)) >= 0) { n++; i += 10; }
      return n;
    }
    function pricesNow() {
      var s = gridHtml(), out = [], i = 0, k;
      while ((k = s.indexOf("card-price", i)) >= 0) {
        var m = /<b>([\d,]+)원<\/b>/.exec(s.slice(k, k + 160));
        if (m) out.push(Number(String(m[1]).replace(/,/g, "")));
        i = k + 10;
      }
      return out;
    }
    var total = cardCount();
    need(total > 300, "grid too small " + total);

    document.dispatch("click", q('[data-pband="low"]'));
    var low = pricesNow();
    need(low.length > 0 && low.length < total, "low band count " + low.length + "/" + total);
    var i;
    for (i = 0; i < low.length; i++) need(low[i] <= 1000, "low band has " + low[i]);
    need(String(q('[data-pband="low"]').className).indexOf("on") >= 0, "low chip not active");

    document.dispatch("click", q('[data-pband="mid"]'));
    var mid = pricesNow();
    for (i = 0; i < mid.length; i++) need(mid[i] > 1000 && mid[i] <= 1500, "mid band has " + mid[i]);

    document.dispatch("click", q('[data-pband="high"]'));
    var high = pricesNow();
    for (i = 0; i < high.length; i++) need(high[i] > 1500, "high band has " + high[i]);

    document.dispatch("click", q('[data-pband="all"]'));
    need(cardCount() === total, "all band did not restore");
  });

  step("shareLink", function () {
    /* v24: 상세 시트 공유 버튼 → ?ramen=<id> 링크. 셰임에는 클립보드가 없으므로
       토스트에 링크가 그대로 뜨는 경로(shareManual)까지 확인한다. */
    var card = q('[data-open="soon-ansung"]');
    need(card, "new item card missing");
    document.dispatch("click", card);
    var share = q('[data-share="soon-ansung"]');
    need(share, "share button missing in sheet");
    document.dispatch("click", share);
    var msg = String(q("#toast").textContent);
    need(msg.length > 0, "share toast empty");
    need(msg.indexOf("ramen=soon-ansung") >= 0 || msg.indexOf("복사") >= 0, "share toast: " + msg);
    document.dispatch("click", q(".d-close"));
  });

  step("newItems", function () {
    /* v24 신규 10종이 도감에 있고 상세가 열리는지 */
    var ids = ["soon-ansung", "saengsaeng-napjak-tteokbokki", "udon-sagol-gomtang", "hamhung-bibim",
      "jinjja-jjolmyeon", "mashullang-maratang", "mashullang-maraxiangguo", "yeol-tteokbokki",
      "cupnoodle-highprotein-maraxiangguo", "royal-cup"];
    var i;
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing new item " + ids[i]);
    }
    document.dispatch("click", q('[data-open="royal-cup"]'));
    need(String(q("#sheetInner").innerHTML).indexOf("로열라면") >= 0, "royal cup detail not opened");
    document.dispatch("click", q(".d-close"));
  });

  step("v25Items", function () {
    /* v25 신규 11종이 도감에 있고 상세가 열리는지 */
    var ids = ["chickenking-cup", "maptaeng-kimchi-bibim", "rose-napjak-dangmyeon",
      "cupnoodle-sesame", "cj-katsuo-udon", "cj-eolkeun-udon", "themisik-bibim",
      "maptaeng-cheongyang", "cupnoodle-jinjjamppong", "chungjungone-myeolchi", "cupnoodle-yeol"];
    var i;
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v25 item " + ids[i]);
    document.dispatch("click", q('[data-open="chickenking-cup"]'));
    need(String(q("#sheetInner").innerHTML).indexOf("치킨왕") >= 0, "chicken king detail not opened");
    document.dispatch("click", q(".d-close"));
    /* 신규 포스터는 로컬 images/ 경로를 쓴다 */
    var html = String(q("#grid").innerHTML);
    need(html.indexOf("images/chickenking-cup.jpg") >= 0, "v25 poster not local");
    need(html.indexOf("images/cj-katsuo-udon.jpg") >= 0, "v25 poster not local (udon)");
  });

  step("revivalArchive", function () {
    /* v25: 단종 청원 탭 맨 위 재출시 성공 아카이브 */
    var box = q("#revArch");
    need(box, "revArch missing");
    var html = String(box.innerHTML);
    need(html.indexOf("볶음너구리") >= 0, "revival list missing bokkeum neoguri");
    need(html.indexOf("꼬꼬면") >= 0, "revival list missing kokomen");
    need(html.indexOf('data-open="nongshim-bokkeum-neoguri"') >= 0, "revival link missing");
    document.dispatch("click", q('[data-open="nongshim-bokkeum-neoguri"]'));
    need(String(q("#sheetInner").innerHTML).indexOf("볶음너구리") >= 0, "revival card did not open catalog item");
    document.dispatch("click", q(".d-close"));
  });

  step("pickShare", function () {
    /* v25: ‘오늘 뭐 먹지?’ 결과를 글로 공유 */
    document.dispatch("click", q('[data-tab="price"]'));
    need(q("#pkRoll"), "pk roll missing");
    document.dispatch("click", q("#pkRoll"));
    var btn = q("[data-pkshare]");
    need(btn, "pick share button missing");
    document.dispatch("click", btn);
    var msg = String(q("#toast").textContent);
    need(msg.indexOf("ramen=") >= 0 || msg.indexOf("공유") >= 0 || msg.indexOf("복사") >= 0, "pick share toast: " + msg);
    document.dispatch("click", q('[data-tab="dex"]'));
  });

  step("top5Share", function () {
    /* v25: 나만의 TOP 5 공유 — 두 종을 담은 뒤 버튼이 생기는지 */
    document.dispatch("click", q('[data-tab="top5"]'));
    document.dispatch("click", q("#t5Add"));
    var a = q('[data-t5pick="shin"]'), b = q('[data-t5pick="jin-spicy"]');
    need(a && b, "top5 picker rows missing");
    document.dispatch("click", a);
    document.dispatch("click", q('[data-t5pick="jin-spicy"]'));
    var btn = q("[data-t5share]");
    need(btn, "top5 share button missing");
    document.dispatch("click", btn);
    var msg = String(q("#toast").textContent);
    need(msg.indexOf("TOP 5") >= 0 || msg.indexOf("ramen=") >= 0 || msg.indexOf("공유") >= 0, "top5 share toast: " + msg);
  });

  step("v26Items", function () {
    /* v26 신규 11종이 도감에 있고, 포스터·가격·영양 표기가 붙었는지 */
    var ids = ["shin-toomba-big", "baehongdong-big", "gamjatang-big", "gamja-spicy-big",
      "cupnoodle-vietnam", "light-cupnoodle-yeoldak", "jin-slight-smallcup",
      "cj-kkudeok-chicken", "themisik-bibim-cup", "wow-saewoo-smallcup", "ottogi-chu-ramyeon"];
    var i;
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v26 item " + ids[i]);
    document.dispatch("click", q('[data-open="shin-toomba-big"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("툼바") >= 0, "toomba detail not opened");
    need(html.indexOf("1,110") >= 0 || html.indexOf("1110") >= 0, "toomba sodium missing");
    document.dispatch("click", q(".d-close"));
    var grid = String(q("#grid").innerHTML);
    need(grid.indexOf("images/shin-toomba-big.jpg") >= 0, "v26 poster not local");
    need(grid.indexOf("images/gamjatang-big.jpg") >= 0, "v26 poster not local (gamjatang)");
  });

  step("tastePick", function () {
    /* v26: 취향 요약에서 바로 ‘오늘 뭐 먹지?’ 조건을 잡고 한 종 뽑기.
       셰임은 동적 id를 못 찾아 모달이 여러 개 생기므로, 내용이 찬 모달에서 버튼을 찾는다. */
    var open = q('[data-taste="1"]');
    need(open, "taste open button missing");
    document.dispatch("click", open);
    var kk = (document.body && document.body.children) || [], i, btn = null;
    for (i = 0; i < kk.length; i++) {
      if (String(kk[i].className).indexOf("cmp-modal") < 0) continue;
      var b = kk[i].querySelector("[data-tastepick]");
      if (b) btn = b;
    }
    need(btn, "taste pick button missing");
    document.dispatch("click", btn);
    need(!q("#view-dex").hidden, "dex tab not shown");
    var pkHtml = String(q("#picker").innerHTML);
    need(pkHtml.indexOf("pk-seg on") >= 0, "picker conditions not applied");
    need(q("[data-pkopen]"), "no pick result after taste pick");
  });

  step("t5CloseLabel", function () {
    /* v26: TOP5 선택창 닫기 버튼 aria-label 이 언어에 따라 바뀐다 */
    var close = q("#t5PickClose");
    need(close, "t5 close missing");
    need(close.getAttribute("aria-label") === "닫기", "ko label: " + close.getAttribute("aria-label"));
    document.dispatch("click", q('[data-lang="en"]'));
    need(close.getAttribute("aria-label") === "Close", "en label: " + close.getAttribute("aria-label"));
    document.dispatch("click", q('[data-lang="ko"]'));
    need(close.getAttribute("aria-label") === "닫기", "ko label restored: " + close.getAttribute("aria-label"));
  });

  step("v27Items", function () {
    /* v27 신규 10종과 로컬 포스터·영양 표기 */
    var ids = ["shin-kimchi-bokkeum", "shin-superstar-cup", "cj-seup-kimchi", "ottogi-ttaengcho-cream",
      "harim-dak-kalguksu", "harim-sagol-ssal", "ottogi-chik-naengmyeon", "ottogi-jjol-naengmyeon",
      "koko-curry-udon", "ottogi-chamkkae-bigcup"];
    var i;
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v27 item " + ids[i]);
    document.dispatch("click", q('[data-open="cj-seup-kimchi"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("습 김치볶음면") >= 0, "seup detail not opened");
    need(html.indexOf("1,600") >= 0 || html.indexOf("1600") >= 0, "seup sodium missing");
    need(html.indexOf("images/cj-seup-kimchi.jpg") >= 0, "v27 poster not local");
    need(html.indexOf("580") >= 0, "seup kcal missing");
  });

  step("lighterPick", function () {
    /* v27: 같은 맛, 더 가벼운 선택 — 영양 정보가 있는 라면의 상세 시트에만 나온다 */
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("더 가벼운") >= 0, "lighter section missing");
    var sims = q(".d-body").querySelectorAll("[data-sim]");
    need(sims && sims.length > 0, "no lighter candidates");
    var deltas = String(q("#sheetInner").innerHTML);
    need(deltas.indexOf("kcal 적음") >= 0 || deltas.indexOf("mg 적음") >= 0, "delta tag missing");
    document.dispatch("click", q(".d-close"));
  });

  step("filterReset", function () {
    /* v27: 필터를 걸면 초기화 버튼이 나타나고, 누르면 전부 풀린다 */
    var btn = q("#filterReset");
    need(btn, "filter reset button missing");
    need(!!btn.hidden, "reset button shown with no filter");
    var before = String(q("#metaLeft").innerHTML);
    document.dispatch("click", q('[data-filter="soup"]'));
    need(!btn.hidden, "reset button hidden with filter");
    need(String(btn.textContent).indexOf("필터 초기화") >= 0, "reset label: " + btn.textContent);
    document.dispatch("click", btn);
    need(!!btn.hidden, "reset button still shown after reset");
    var left = String(q("#metaLeft").innerHTML);
    need(left === before, "grid not restored: " + left + " vs " + before);
  });

  step("v28Items", function () {
    /* v28 신규 11종과 로컬 포스터·영양 표기 */
    var ids = ["ottogi-chamkkaeran-bokki", "harim-hula", "harim-hula-cup", "maeil-double-beef",
      "maeil-double-jjajang", "ottogi-bunsik-kim", "kimzzi-myeon", "emart24-ttangs-budae",
      "emart24-daebak-bulgmat", "emart24-daebak-gochu", "samlip-haimyeon-onmyeon"];
    var i;
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v28 item " + ids[i]);
    document.dispatch("click", q('[data-open="kimzzi-myeon"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("김찌면") >= 0, "kimzzi detail not opened");
    need(html.indexOf("1,840") >= 0 || html.indexOf("1840") >= 0, "kimzzi sodium missing");
    need(html.indexOf("480") >= 0, "kimzzi kcal missing");
    need(html.indexOf("images/kimzzi-myeon.jpg") >= 0, "v28 poster not local");
    document.dispatch("click", q(".d-close"));
    var grid = String(q("#grid").innerHTML);
    need(grid.indexOf("images/ottogi-chamkkaeran.jpg") >= 0, "v28 poster not local (chamkkaeran)");
  });

  step("untriedOnly", function () {
    /* v28: '안 먹어본 것만' 필터 — 먹어봄 표시한 라면은 목록에서 빠진다
       셰임은 385장 카드를 한 번에 다시 파싱하면 메모리가 부족하므로
       검색어로 목록을 줄여 놓고 확인한다. */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var search = q("#q");
    need(search, "search input missing");
    search.value = "하림";
    document.dispatch("input", search);
    var before = cnt(q("#grid").innerHTML);
    need(before > 1, "search did not narrow the list: " + before);
    document.dispatch("click", q('[data-open="harim-hula"]'));
    var eat = q('[data-eat="harim-hula"]');
    need(eat, "eat button missing");
    document.dispatch("click", eat);
    document.dispatch("click", q(".d-close"));
    var chip = q('[data-filter="untried"]');
    need(chip, "untried chip missing");
    document.dispatch("click", chip);
    var after = cnt(q("#grid").innerHTML);
    need(after === before - 1, "untried filter rows " + after + " vs " + before);
    document.dispatch("click", q('[data-filter="eaten"]'));
    var eaten = cnt(q("#grid").innerHTML);
    need(eaten === 1, "eaten filter rows " + eaten);
    need(String(q("#metaLeft").innerHTML).indexOf("1") >= 0, "eaten meta lost");
  });

  step("v29Items", function () {
    /* v29 신규 9종·하림 간장비빔면 138g 보강 */
    var ids = ["harim-tsuyang-ginaesik", "baek-kimchi-jjigae-cup", "odeng-budae-cup",
      "seven-daepa-yeol-cup", "nobrand-geonmyeon-original", "ichunsam-jjajang",
      "ihaebong-jjamppong", "ijinguk-sogogi", "emart24-minsaeng-ramen"];
    var i;
    /* 앞 단계(untriedOnly)가 남긴 검색어·필터를 먼저 되돌린다 */
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v29 item " + ids[i]);
    document.dispatch("click", q('[data-open="harim-tsuyang-ginaesik"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("쯔양 기내식라면") >= 0, "tsuyang detail not opened");
    need(html.indexOf("1,900") >= 0 || html.indexOf("1900") >= 0, "tsuyang sodium missing");
    need(html.indexOf("575") >= 0, "tsuyang kcal missing");
    need(html.indexOf("images/harim-tsuyang-ginaesik.jpg") >= 0, "v29 poster not local");
    document.dispatch("click", q(".d-close"));
    var grid = String(q("#grid").innerHTML);
    need(grid.indexOf("images/ichunsam-jjajang.jpg") >= 0, "v29 poster not local (ichunsam)");
    document.dispatch("click", q('[data-open="harim-ganjang-bibim"]'));
    var hb = String(q("#sheetInner").innerHTML);
    need(hb.indexOf("138") >= 0, "ganjang bibim weight not 138g");
    need(hb.indexOf("1,450") >= 0 || hb.indexOf("1450") >= 0, "ganjang bibim price missing");
    document.dispatch("click", q(".d-close"));
  });

  step("microFilter", function () {
    /* v29: 전자레인지 조리 배지·필터·뽑기 토글 */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var chip = q('[data-filter="micro"]');
    need(chip, "micro chip missing");
    /* 셰임은 중첩 요소의 innerHTML 을 읽지 못하므로 컨테이너 문자열에서 확인한다 */
    var chips = String(q("#chips").innerHTML);
    need(chips.indexOf('data-filter="micro"') >= 0, "micro chip missing in chips row");
    need(/data-filter="micro"[^>]*>[^<]*<span class="chip-n">(\d+)</.test(chips), "micro chip count missing: " + chips.slice(-400));
    var n = Number(/data-filter="micro"[^>]*>[^<]*<span class="chip-n">(\d+)</.exec(chips)[1]);
    need(n >= 21, "micro count shrank: " + n);
    document.dispatch("click", chip);
    var rows = cnt(q("#grid").innerHTML);
    need(rows === n, "micro filter rows " + rows + " vs " + n);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="ottogi-curry-cup"') >= 0, "micro filter lost curry cup");
    need(listed.indexOf('data-open="shin"') < 0, "micro filter kept a bag ramyun");
    document.dispatch("click", q('[data-open="ottogi-curry-cup"]'));
    var sheet = String(q("#sheetInner").innerHTML);
    need(sheet.indexOf("전자레인지 3분") >= 0, "micro badge text missing: " + sheet.slice(0, 200));
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-filter="all"]'));
    /* 앞 단계(tastePick)가 남긴 뽑기 조건을 '전체'로 되돌린다 */
    var segs = document.querySelectorAll('[data-pk]');
    var si;
    for (si = 0; si < segs.length; si++) {
      if (segs[si].getAttribute("data-pkv") === "any") document.dispatch("click", segs[si]);
    }
    var pk = q('[data-pktoggle="micro"]');
    need(pk, "picker micro toggle missing");
    document.dispatch("click", pk);
    var pool = String(q("#picker").innerHTML);
    need(pool.indexOf(String(n)) >= 0, "picker pool did not narrow to " + n);
    document.dispatch("click", q("#pkRoll"));
    var picked = q("[data-pkopen]");
    need(picked, "picker produced no result");
    var pid = picked.getAttribute("data-pkopen");
    need(pid && pid.length > 0, "picker result id missing");
    document.dispatch("click", picked);
    var ps = String(q("#sheetInner").innerHTML);
    need(ps.indexOf("전자레인지") >= 0, "picked ramen is not microwave-safe");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", pk);
  });

  step("v30Items", function () {
    /* v30 신규 9종·로컬 포스터·가격/영양 표기 */
    var ids = ["ottogi-jin-akyak-cup", "nongshim-shin-cup", "ottogi-jin-sunhan-cup",
      "samyang-matitneun-small", "nongshim-shin-red-big", "harim-mazesoba",
      "seven-takamatsu-udon", "seven-gyodong-jjamppong", "emart24-yellow-seafood-noodle"];
    var i;
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v30 item " + ids[i]);
    document.dispatch("click", q('[data-open="ottogi-jin-akyak-cup"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("진라면 약간매운맛 용기면") >= 0, "v30 detail not opened");
    need(html.indexOf("495") >= 0, "jin akyak kcal missing");
    need(html.indexOf("1,550") >= 0 || html.indexOf("1550") >= 0, "jin akyak sodium missing");
    need(html.indexOf("images/ottogi-jin-akyak-cup.jpg") >= 0, "v30 poster not local");
    document.dispatch("click", q(".d-close"));
    var grid = String(q("#grid").innerHTML);
    need(grid.indexOf("images/nongshim-shin-red-big.jpg") >= 0, "v30 poster not local (red big)");
    document.dispatch("click", q('[data-open="harim-mazesoba"]'));
    var hb = String(q("#sheetInner").innerHTML);
    need(hb.indexOf("1,245") >= 0 || hb.indexOf("1245") >= 0, "mazesoba price missing");
    need(hb.indexOf("1,410") >= 0 || hb.indexOf("1410") >= 0, "mazesoba sodium missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="seven-gyodong-jjamppong"]'));
    var hg = String(q("#sheetInner").innerHTML);
    need(hg.indexOf("430") >= 0, "gyodong kcal missing");
    document.dispatch("click", q(".d-close"));
  });

  step("heatFilter", function () {
    /* v30: 맵기 단계 칩 — 칩에 적힌 종수만큼만 보이고, 다른 단계는 빠진다 */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var chips = String(q("#heatChips").innerHTML);
    need(chips.indexOf('data-heat="5"') >= 0, "heat chips missing");
    need(chips.indexOf('data-heat="all"') >= 0, "heat all chip missing");
    var m5 = /data-heat="5"[^>]*>[^<]*<span class="chip-n">(\d+)</.exec(chips);
    need(m5, "heat 5 count missing: " + chips.slice(-300));
    var n5 = Number(m5[1]);
    need(n5 > 0, "heat 5 count zero");
    document.dispatch("click", q('[data-heat="5"]'));
    var rows = cnt(q("#grid").innerHTML);
    need(rows === n5, "heat 5 rows " + rows + " vs " + n5);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="nongshim-shin-red-big"') >= 0, "heat filter lost shin red big");
    need(listed.indexOf('data-open="shin"') < 0, "heat filter kept a medium-heat ramyun");
    need(String(q("#filterReset").innerHTML || q("#filterReset").textContent).indexOf("1") >= 0, "heat filter not counted in reset");
    document.dispatch("click", q('[data-heat="all"]'));
    need(cnt(q("#grid").innerHTML) > n5, "heat all did not restore list");
  });

  step("distCard", function () {
    /* v30: 400종 초과 분포 요약 + 분류/제조사 바로가기 (셰임은 중첩 innerHTML 을 읽지 못해 카드 문자열로 확인) */
    var body = String(q("#distBody").innerHTML);
    var dm = /dist-line[^>]*>[^0-9]*(\d+)/.exec(body);
    need(dm && Number(dm[1]) >= 403, "dist total not 403+: " + body.slice(0, 160));
    need(body.indexOf('data-filter="soup"') >= 0, "dist soup jump missing");
    need(body.indexOf('data-filter="jjajang"') >= 0, "dist jjajang jump missing");
    need(body.indexOf("data-brand=") >= 0, "dist brand jump missing");
    need(body.indexOf("chip-n") >= 0, "dist counts missing");
    var badge = String(q("#distBadge").innerHTML || q("#distBadge").textContent);
    need(badge.length > 0, "dist badge empty");
  });

  step("v31Items", function () {
    /* v31 신규 9종·로컬 포스터·영양/가격 표기 */
    var ids = ["isdg-junghwabang-malat", "gs25-sagol-carbonara", "baekje-eolkeun-rice-noodle",
      "yaeju-omachi-beef-cup", "yaeju-omachi-pork-cup", "tanghwakungfu-mala-ramen",
      "tanghwakungfu-mala-bokkeum", "kkondae-gosaron", "choe-spicy-cream-jjamppong"];
    var i;
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v31 item " + ids[i]);
    document.dispatch("click", q('[data-open="gs25-sagol-carbonara"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf("631") >= 0, "sagol kcal missing");
    need(html.indexOf("1,180") >= 0 || html.indexOf("1180") >= 0, "sagol sodium missing");
    need(html.indexOf("4,200") >= 0 || html.indexOf("4200") >= 0, "sagol price missing");
    need(html.indexOf("images/gs25-sagol-carbonara.jpg") >= 0, "v31 poster not local");
    need(html.indexOf("1일 기준치") >= 0, "daily reference block missing");
    need(html.indexOf("32%") >= 0, "sagol daily kcal share missing");
    need(html.indexOf("59%") >= 0, "sagol daily sodium share missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="isdg-junghwabang-malat"]'));
    var hm = String(q("#sheetInner").innerHTML);
    need(hm.indexOf("331") >= 0, "malatang kcal missing");
    need(hm.indexOf("2,900") >= 0 || hm.indexOf("2900") >= 0, "malatang price missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="kkondae-gosaron"]'));
    var hg = String(q("#sheetInner").innerHTML);
    need(hg.indexOf("1,828") >= 0 || hg.indexOf("1828") >= 0, "gosaron sodium missing");
    document.dispatch("click", q(".d-close"));
  });

  step("freshFilter", function () {
    /* v31: 2026 신제품 칩 — 칩에 적힌 종수만큼만 보이고, 초기화로 돌아온다 */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var chips = String(q("#freshChips").innerHTML);
    need(chips.indexOf('data-fresh="2026"') >= 0, "fresh chip missing");
    var m = /data-fresh="2026"[^>]*>[^<]*<span class="chip-n">(\d+)</.exec(chips);
    need(m, "fresh count missing: " + chips.slice(-200));
    var n = Number(m[1]);
    need(n >= 60, "fresh count too small: " + n);
    var all = cnt(q("#grid").innerHTML);
    document.dispatch("click", q('[data-fresh="2026"]'));
    var rows = cnt(q("#grid").innerHTML);
    need(rows === n, "fresh rows " + rows + " vs " + n);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="gs25-sagol-carbonara"') >= 0, "fresh filter lost 2026 item");
    need(listed.indexOf('data-open="shin"') < 0, "fresh filter kept an undated item");
    need(String(q("#filterReset").innerHTML || q("#filterReset").textContent).indexOf("1") >= 0, "fresh filter not counted in reset");
    document.dispatch("click", q("#filterReset"));
    need(cnt(q("#grid").innerHTML) === all, "fresh reset did not restore list");
  });

  step("v32Items", function () {
    /* v32 신규 9종·로컬 포스터·영양/가격 표기 */
    var ids = ["indomie-migoreng", "nissin-cupnoodle-seafood", "mama-cup-shrimp-tomyum",
      "gs25-myeonwang", "theborn-baek-jjajang-cup", "cu-chocobi-jjajang",
      "cu-heundungi-white-soup", "samlip-myeongin-udon", "cj-gome-jungwha-jjamppong"];
    var i;
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v32 item " + ids[i]);
    document.dispatch("click", q('[data-open="indomie-migoreng"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("423") >= 0, "indomie kcal missing");
    need(h1.indexOf("808") >= 0, "indomie sodium missing");
    need(h1.indexOf("696") >= 0, "indomie price missing");
    need(h1.indexOf("images/indomie-migoreng.jpg") >= 0, "v32 poster not local");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="cj-gome-jungwha-jjamppong"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("464") >= 0, "gome kcal missing");
    need(h2.indexOf("2,340") >= 0 || h2.indexOf("2340") >= 0, "gome sodium missing");
    need(h2.indexOf("2,988") >= 0 || h2.indexOf("2988") >= 0, "gome price missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="samlip-myeongin-udon"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("2,230") >= 0 || h3.indexOf("2230") >= 0, "samlip sodium missing");
    document.dispatch("click", q(".d-close"));
  });

  step("originFilter", function () {
    /* v32: 원산 칩 — 수입 라면만 골라 보고 초기화로 돌아온다 */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var chips = String(q("#originChips").innerHTML);
    need(chips.indexOf('data-origin="import"') >= 0, "origin chip missing");
    need(chips.indexOf('data-origin="kr"') >= 0, "domestic chip missing");
    var m = /data-origin="import"[^>]*>[^<]*<span class="chip-n">(\d+)</.exec(chips);
    need(m, "origin count missing: " + chips.slice(-200));
    var n = Number(m[1]);
    need(n >= 8, "origin count too small: " + n);
    var all = cnt(q("#grid").innerHTML);
    document.dispatch("click", q('[data-origin="import"]'));
    var rows = cnt(q("#grid").innerHTML);
    need(rows === n, "origin rows " + rows + " vs " + n);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="indomie-migoreng"') >= 0, "origin filter lost imported item");
    need(listed.indexOf('data-open="shin"') < 0, "origin filter kept a domestic item");
    need(String(q("#filterReset").innerHTML || q("#filterReset").textContent).indexOf("1") >= 0, "origin filter not counted in reset");
    var dist = String(q("#distBody").innerHTML);
    need(dist.indexOf('data-origin="import"') >= 0, "dist import chip missing");
    document.dispatch("click", q("#filterReset"));
    need(cnt(q("#grid").innerHTML) === all, "origin reset did not restore list");
  });

  step("v33Items", function () {
    /* v33 신규 10종·로컬 포스터·영양/가격 표기 */
    var ids = ["busan-dwae-guk-cup", "gs25-yongsa-ramyeon", "samyang-ppp-buldak-cup",
      "ottogi-ramyeon-maptsodi", "fromtoday-konjac-naengmyeon", "nongshim-shin-toomba-bag",
      "kidari-beef-rice-noodle", "kidari-jungwha-jjamppong", "kidari-janchi-rice-noodle",
      "nongshim-kimchi-jjaguri"];
    var i;
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v33 item " + ids[i]);
    document.dispatch("click", q('[data-open="busan-dwae-guk-cup"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("430") >= 0, "busan kcal missing");
    need(h1.indexOf("1,480") >= 0 || h1.indexOf("1480") >= 0, "busan sodium missing");
    need(h1.indexOf("2,000") >= 0, "busan price missing");
    need(h1.indexOf("images/busan-dwae-guk-cup.jpg") >= 0, "v33 poster not local");
    need(h1.indexOf("저나트륨") >= 0, "low sodium tag missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="gs25-yongsa-ramyeon"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("465") >= 0, "yongsa kcal missing");
    need(h2.indexOf("1,890") >= 0 || h2.indexOf("1890") >= 0, "yongsa sodium missing");
    need(h2.indexOf("23,000") >= 0 || h2.indexOf("23000") >= 0, "yongsa scoville missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="ottogi-ramyeon-maptsodi"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("530") >= 0, "maptsodi kcal missing");
    need(h3.indexOf("764") >= 0, "maptsodi price missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="fromtoday-konjac-naengmyeon"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("48") >= 0, "konjac kcal missing");
    need(h4.indexOf("1,590") >= 0 || h4.indexOf("1590") >= 0, "konjac sodium missing");
    need(h4.indexOf("4,500") >= 0 || h4.indexOf("4500") >= 0, "konjac price missing");
    document.dispatch("click", q(".d-close"));
  });

  step("lowNaFilter", function () {
    /* v33: 저나트륨 필터·분포 칩·조건 뽑기 토글 */
    function cnt(s) { return String(s).split("data-open=").length - 1; }
    var chips = String(q("#naChips").innerHTML);
    need(chips.indexOf('data-na="low"') >= 0, "na chip missing");
    var m = /data-na="low"[^>]*>[^<]*<span class="chip-n">(\d+)</.exec(chips);
    need(m, "na count missing: " + chips.slice(-200));
    var n = Number(m[1]);
    need(n >= 100, "low sodium count too small: " + n);
    var all = cnt(q("#grid").innerHTML);
    document.dispatch("click", q('[data-na="low"]'));
    var rows = cnt(q("#grid").innerHTML);
    need(rows === n, "na rows " + rows + " vs " + n);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="busan-dwae-guk-cup"') >= 0, "na filter lost low item");
    need(listed.indexOf('data-open="samyang-ppp-buldak-cup"') >= 0, "na filter lost 1010mg item");
    need(listed.indexOf('data-open="shin"') < 0, "na filter kept high sodium item");
    need(String(q("#filterReset").innerHTML || q("#filterReset").textContent).indexOf("1") >= 0, "na filter not counted in reset");
    var dist = String(q("#distBody").innerHTML);
    need(dist.indexOf('data-na="low"') >= 0, "dist low-na chip missing");
    document.dispatch("click", q("#filterReset"));
    need(cnt(q("#grid").innerHTML) === all, "na reset did not restore list");
    function poolTxt() {
      var h = String(q("#picker").innerHTML);
      var m = /class="pk-pool">([^<]*)</.exec(h);
      return m ? m[1] : "";
    }
    var before = poolTxt();
    var toggle = q('[data-pktoggle="lowNa"]');
    need(toggle, "picker lowNa toggle missing");
    document.dispatch("click", toggle);
    var after = poolTxt();
    need(after !== before && after.length > 0, "picker lowNa did not shrink pool: " + before + " -> " + after);
    need(q('[data-pktoggle="lowNa"]').getAttribute("aria-pressed") === "true", "picker lowNa not pressed");
    document.dispatch("click", q('[data-pktoggle="lowNa"]'));
  });

  step("v34Items", function () {
    /* v34 신규 10종·로컬 포스터·영양/가격, 기존 5종 보강치 */
    var ids = ["nongshim-shin-burger-cup", "nongshim-shin-spicyqueen-cup",
      "samyang-maptaeng-cheongyang-small", "harim-dokushima-ramen", "maruchan-mochi-udon",
      "doll-chomyeonwang-chili", "doll-chomyeonwang-oyster", "mijungdang-vietnam-rice-noodle",
      "samlip-haimyeon-chongqing-malatang", "bobae-banjeom-jjamppong-eomuk-cup"];
    var i;
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v34 item " + ids[i]);
    var grid = String(q("#grid").innerHTML);
    need(grid.indexOf("images/nongshim-shin-burger-cup.jpg") >= 0, "v34 poster not local (burger)");
    need(grid.indexOf("images/doll-chomyeonwang-chili.jpg") >= 0, "v34 poster not local (doll)");
    document.dispatch("click", q('[data-open="nongshim-shin-burger-cup"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("285") >= 0, "burger kcal missing");
    need(h1.indexOf("1,240") >= 0 || h1.indexOf("1240") >= 0, "burger sodium missing");
    need(h1.indexOf("1,300") >= 0 || h1.indexOf("1300") >= 0, "burger price missing");
    need(h1.indexOf("images/nongshim-shin-burger-cup.jpg") >= 0, "burger poster not local");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="harim-dokushima-ramen"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("475") >= 0, "dokushima kcal missing");
    need(h2.indexOf("1,710") >= 0 || h2.indexOf("1710") >= 0, "dokushima sodium missing");
    need(h2.indexOf("2,200") >= 0 || h2.indexOf("2200") >= 0, "dokushima price missing");
    need(h2.indexOf("images/harim-dokushima-ramen.jpg") >= 0, "dokushima poster not local");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="samlip-haimyeon-chongqing-malatang"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("446") >= 0, "haimyeon weight missing");
    need(h3.indexOf("8,500") >= 0 || h3.indexOf("8500") >= 0, "haimyeon price missing");
    need(h3.indexOf("images/samlip-haimyeon-chongqing-malatang.jpg") >= 0, "haimyeon poster not local");
    document.dispatch("click", q(".d-close"));
    /* 보강: 신라면 해물&어묵(영양·가격), 스낵면 누룽지(나트륨), 맵탱 마늘조개 컵(가격) */
    document.dispatch("click", q('[data-open="haemul-eomuk"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("550") >= 0, "haemul kcal missing");
    need(h4.indexOf("1,780") >= 0 || h4.indexOf("1780") >= 0, "haemul sodium missing");
    need(h4.indexOf("1,900") >= 0 || h4.indexOf("1900") >= 0, "haemul price missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="snackmyeon-nurungji"]'));
    var h5 = String(q("#sheetInner").innerHTML);
    need(h5.indexOf("1,740") >= 0 || h5.indexOf("1740") >= 0, "snackmyeon sodium missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="maptang-cup"]'));
    var h6 = String(q("#sheetInner").innerHTML);
    need(h6.indexOf("1,300") >= 0 || h6.indexOf("1300") >= 0, "maptang cup price missing");
    document.dispatch("click", q(".d-close"));
  });

  step("v34Picker", function () {
    /* v34: '오늘 뭐 먹지?' 가성비(1,500원 이하)·저칼로리(400kcal 이하) 토글 */
    function poolTxt() {
      var h = String(q("#picker").innerHTML);
      var m = /class="pk-pool">([^<]*)</.exec(h);
      return m ? m[1] : "";
    }
    var base = poolTxt();
    need(base.length > 0, "picker pool missing");
    var vt = q('[data-pktoggle="value"]');
    var lt = q('[data-pktoggle="light"]');
    need(vt && lt, "v34 picker toggles missing");
    document.dispatch("click", vt);
    var vPool = poolTxt();
    need(vPool !== base && vPool.length > 0, "value toggle did not change pool: " + base + " -> " + vPool);
    need(q('[data-pktoggle="value"]').getAttribute("aria-pressed") === "true", "value toggle not pressed");
    document.dispatch("click", q('[data-pktoggle="light"]'));
    var both = poolTxt();
    need(both !== vPool && both.length > 0, "light toggle did not shrink value pool: " + vPool + " -> " + both);
    document.dispatch("click", q('[data-pktoggle="value"]'));
    document.dispatch("click", q('[data-pktoggle="light"]'));
    need(poolTxt() === base, "picker toggles did not restore pool");
  });

  step("v34BrandStamp", function () {
    /* v34: 제조사 도장깨기 — 먹어본 라면이 있는 제조사 칩과 완주 표시 */
    var c0 = String(q("#collect").innerHTML);
    var allCount = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(allCount >= 441, "catalog count too small: " + allCount);
    need(c0.indexOf("도장깨기") >= 0, "brand stamp title missing");
    need(c0.indexOf("곳 완주") >= 0, "brand stamp summary missing");
    var sb = q("#q");
    if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    /* 앞 단계에서 하림 1종을 먹어봄 표시했다 → 하림 칩이 보여야 한다 */
    need(c0.indexOf('data-brand="하림"') >= 0, "harim stamp missing after eating one");
    /* 새 브랜드 '돌'의 2종을 모두 먹어봄 표시 → 2/2 완주 */
    var o1 = q('[data-open="doll-chomyeonwang-chili"]');
    need(o1, "doll chili card missing");
    document.dispatch("click", o1);
    var e1 = q('[data-eat="doll-chomyeonwang-chili"]');
    need(e1, "doll chili eat button missing; sheet=" + String(q("#sheetInner").innerHTML).slice(0, 120));
    document.dispatch("click", e1);
    document.dispatch("click", q(".d-close"));
    var o2 = q('[data-open="doll-chomyeonwang-oyster"]');
    need(o2, "doll oyster card missing");
    document.dispatch("click", o2);
    var e2 = q('[data-eat="doll-chomyeonwang-oyster"]');
    need(e2, "doll oyster eat button missing");
    document.dispatch("click", e2);
    document.dispatch("click", q(".d-close"));
    var c1 = String(q("#collect").innerHTML);
    var m = /<button class="bstamp-chip[^"]*done[^"]*" type="button" data-brand="돌"/.exec(c1);
    need(m, "doll stamp not marked done: " + c1.slice(0, 400));
    need(c1.indexOf("2/2 ✓") >= 0, "doll stamp progress missing");
    need(c1.indexOf("1/77곳 완주") >= 0, "brand completion count wrong");
    /* 도장 칩을 누르면 그 제조사로 거른다 */
    var stampBtn = q("#collect").querySelector('[data-brand="돌"]');
    need(stampBtn, "doll stamp button missing");
    document.dispatch("click", stampBtn);
    var rows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(rows === 2, "brand stamp filter rows " + rows);
    var listed = String(q("#grid").innerHTML);
    need(listed.indexOf('data-open="doll-chomyeonwang-chili"') >= 0, "stamp filter lost chili");
    need(listed.indexOf('data-open="doll-chomyeonwang-oyster"') >= 0, "stamp filter lost oyster");
    need(String(q("#filterReset").innerHTML || q("#filterReset").textContent).indexOf("1") >= 0, "brand filter not counted in reset");
    document.dispatch("click", q("#filterReset"));
    var restored = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(restored === allCount, "brand reset did not restore list: " + restored + " vs " + allCount);
  });

  step("v35Items", function () {
    /* v35: 신규 13종 · 총 454종 · 신규/로컬화 포스터 · 영양·가격 */
    var ids = ["ottogi-yeollyeora-cup", "ottogi-chamkkae-bokkeum-cup", "ottogi-ramyeon-bokki-bigcup",
      "ottogi-big-cupnoodle-maratang", "ottogi-highprotein-cupnoodle-rose", "samyang-maptang-garlic-bigcup",
      "samyang-ganjjamppong-cup", "nissin-cupnoodle-seafood-curry", "nissin-donbei-tempura-udon",
      "haidilao-majiangfen", "mama-shrimp-creamy-tomyum", "ottogi-katsuo-sanuki-udon-2p", "ottogi-gogiri-perilla-makguksu-2p"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v35 catalog total " + total);
    for (i = 0; i < ids.length; i++) need(q('[data-open="' + ids[i] + '"]'), "missing v35 item " + ids[i]);
    need(grid.indexOf("images/ottogi-yeollyeora-cup.jpg") >= 0, "v35 poster not local (yeollyeora)");
    need(grid.indexOf("images/haidilao-majiangfen.jpg") >= 0, "v35 poster not local (haidilao)");
    for (i = 0; i < ids.length; i++) {
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v35 item poster not local: " + ids[i]);
    }
    need(grid.indexOf('src="images/jjawang-big.jpg"') >= 0, "tile poster not localized (jjawang)");
    need(grid.indexOf('src="images/samyang-hot.jpg"') >= 0, "hotlink poster not localized (samyang-hot)");
    need(grid.split('src="images/').length - 1 >= 453, "local poster count too small: " + (grid.split('src="images/').length - 1));
    document.dispatch("click", q('[data-open="ottogi-yeollyeora-cup"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("500") >= 0, "yeollyeora kcal missing");
    need(h1.indexOf("1,710") >= 0 || h1.indexOf("1710") >= 0, "yeollyeora sodium missing");
    need(h1.indexOf("2,200") >= 0 || h1.indexOf("2200") >= 0, "yeollyeora price missing");
    need(h1.indexOf("images/ottogi-yeollyeora-cup.jpg") >= 0, "yeollyeora poster not local");
    need(h1.indexOf("전자레인지 2분") >= 0, "yeollyeora microwave tip missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="haidilao-majiangfen"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("531") >= 0, "haidilao kcal missing");
    need(h2.indexOf("2,940") >= 0 || h2.indexOf("2940") >= 0, "haidilao sodium missing");
    need(h2.indexOf("2,480") >= 0 || h2.indexOf("2480") >= 0, "haidilao price missing");
    need(h2.indexOf("images/haidilao-majiangfen.jpg") >= 0, "haidilao poster not local");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="ottogi-gogiri-perilla-makguksu-2p"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("445") >= 0, "gogiri kcal missing");
    need(h3.indexOf("1,720") >= 0 || h3.indexOf("1720") >= 0, "gogiri sodium missing");
    need(h3.indexOf("9,960") >= 0 || h3.indexOf("9960") >= 0, "gogiri price missing");
    document.dispatch("click", q(".d-close"));
    /* 로컬화한 기존 타일·핫링크 포스터와 볶음면 분류 보정 */
    document.dispatch("click", q('[data-open="kan-jjamppong-bigcup"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("images/kan-jjamppong-bigcup.jpg") >= 0, "tile poster not localized (kan bigcup)");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-filter="stir"]'));
    var sg = String(q("#grid").innerHTML);
    need(sg.indexOf('data-open="kan-jjamppong"') >= 0, "kan-jjamppong not in stir filter");
    need(sg.indexOf('data-open="kan-jjamppong-bigcup"') >= 0, "kan bigcup not in stir filter");
    need(sg.indexOf('data-open="samyang-ganjjamppong-cup"') >= 0, "ganjjamppong cup not in stir filter");
    document.dispatch("click", q('[data-filter="all"]'));
    /* 맵탱 청양 소컵 출시 2024.11 */
    document.dispatch("click", q('[data-open="samyang-maptaeng-cheongyang-small"]'));
    var h5 = String(q("#sheetInner").innerHTML);
    need(h5.indexOf("2024.11") >= 0 || h5.indexOf("2024-11") >= 0, "maptaeng small releasedAt missing");
    document.dispatch("click", q(".d-close"));
    /* 로컬 포스터 454종 전부 images/ 로 시작 */
    need(grid.indexOf('src="images/') >= 0, "local poster src missing");
  });

  step("v35Sort", function () {
    /* v35: 정렬에 '출시 최신순'·'이름순' 추가 */
    var sel = q("#sortSel");
    need(sel, "sort select missing");
    var opts = String(sel.innerHTML);
    need(opts.indexOf("출시 최신순") >= 0, "newest sort label missing");
    need(opts.indexOf("이름순") >= 0, "name sort label missing");
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    sel.value = "newest";
    document.dispatch("change", sel);
    var firstNew = /data-open="([^"]+)"/.exec(String(q("#grid").innerHTML));
    need(firstNew && firstNew[1] === "kraft-cheesy-ramen-spicy-us", "newest sort first item " + (firstNew && firstNew[1]));
    sel.value = "name";
    document.dispatch("change", sel);
    var firstNm = /data-open="([^"]+)"/.exec(String(q("#grid").innerHTML));
    need(firstNm && firstNm[1] === "fromtoday-konjac-naengmyeon", "name sort first item " + (firstNm && firstNm[1]));
    sel.value = "default";
    document.dispatch("change", sel);
    var firstDef = /data-open="([^"]+)"/.exec(String(q("#grid").innerHTML));
    need(firstDef && firstDef[1] === "shin", "default sort not restored: " + (firstDef && firstDef[1]));
  });

  step("v35Backup", function () {
    /* v35: 내 기록 JSON 백업 — 내보내기 JSON 모양·붙여넣기 가져오기 병합·잘못된 JSON 안내 */
    function bkModal() {
      var kids = (document.body && document.body.children) || [];
      for (var i = 0; i < kids.length; i++) if (kids[i].id === "backupModal") return kids[i];
      return null;
    }
    need(String(q("#collect").innerHTML).indexOf("기록 백업") >= 0, "backup button missing");
    document.dispatch("click", q('[data-backup="1"]'));
    var modal = bkModal();
    need(modal && modal.classList.contains("open"), "backup modal not open");
    var ta = modal.querySelector("#bkJson");
    need(ta && ta.value.length > 0, "backup json empty");
    var data = JSON.parse(ta.value);
    need(data.format === "ramen-dex-backup", "backup format wrong: " + data.format);
    need(data.eaten.length >= 1, "backup eaten empty");
    need(data.reviews && typeof data.reviews === "object", "backup reviews missing");
    var payload = { format: "ramen-dex-backup", version: 1,
      eaten: ["shin"], fav: ["jin-spicy"],
      recent: ["shin"], hist: ["신라면"],
      reviews: { "shin": [{ id: "bk-r1", s: 5, sp: 4, t: "백업 리뷰", country: "KR", at: 1700000000000 }] },
      top5: ["shin"], olympics: [{ w: "shin", n: { ko: "신라면", en: "Shin Ramyun" }, c: "all", s: 8, at: 1700000000001 }],
      cheers: [] };
    ta.value = JSON.stringify(payload);
    document.dispatch("click", modal.querySelector('[data-bkimport="1"]'));
    var afterEat = JSON.parse(localStorage.getItem("ramenDex:eaten:v1") || "{}");
    var afterFav = JSON.parse(localStorage.getItem("ramenDex:fav:v1") || "{}");
    need(!!afterEat["shin"], "backup eaten not merged");
    need(!!afterFav["jin-spicy"], "backup fav not merged");
    var st = store();
    need(st.reviews && st.reviews["shin"] && st.reviews["shin"].length >= 1, "backup review not merged");
    need(String(st.reviews["shin"].map(function (r) { return r.id; }).join(",")).indexOf("bk-r1") >= 0, "backup review id missing");
    need((st.top5 || []).indexOf("shin") >= 0 || (st.top5 || []).length >= 1, "backup top5 not merged");
    need((st.olympics && st.olympics.history || []).some(function (h) { return h.at === 1700000000001; }), "backup olympics not merged");
    var hist = JSON.parse(localStorage.getItem("ramenDex:searchhist:v1") || "[]");
    need(hist.indexOf("신라면") >= 0, "backup hist not merged");
    var msgEl = modal.querySelector("#bkMsg");
    need(String(msgEl.textContent || "").indexOf("기록") >= 0, "backup done message missing: " + msgEl.textContent);
    modal.querySelector("#bkJson").value = "{not json";
    document.dispatch("click", modal.querySelector('[data-bkimport="1"]'));
    need(String(msgEl.textContent || "").indexOf("형식") >= 0, "backup bad message missing");
    document.dispatch("click", modal.querySelector("[data-bkclose]"));
    need(!modal.classList.contains("open"), "backup modal not closed");
    /* 같은 백업을 다시 들여도 리뷰가 중복되지 않는다 */
    document.dispatch("click", q('[data-backup="1"]'));
    modal.querySelector("#bkJson").value = JSON.stringify(payload);
    document.dispatch("click", modal.querySelector('[data-bkimport="1"]'));
    var st2 = store();
    need(st2.reviews["shin"].filter(function (r) { return r.id === "bk-r1"; }).length === 1, "backup review duplicated");
    document.dispatch("click", modal.querySelector("[data-bkclose]"));
    /* 내보내기 버튼: dom_shim 에 Blob 이 없어도 오류 없이 안내 문구가 남는다 */
    document.dispatch("click", q('[data-backup="1"]'));
    document.dispatch("click", modal.querySelector('[data-bkexport="1"]'));
    need(String(modal.querySelector("#bkMsg").textContent || "").length > 0, "backup export message missing");
    document.dispatch("click", modal.querySelector("[data-bkclose]"));
  });

  step("v36Items", function () {
    /* v36: 신규 50종(국내 30 + 해외 20) · 총 504종(+승인 1=505) · 국가 코드·국기 배지·국가 필터 */
    var ids = ["nongshim-ramyun", "nongshim-kong-ramyun", "gs25-gonggangchun", "seven-yeolpadak-bigcup",
      "pulmuone-saengmyeon-hot", "ottogi-naengmobil", "ottogi-jin-jjolmyeon", "samyang-maptaeng-cheongyang-bigcup",
      "tanggle-garlic-oil-bigcup", "ottogi-gul-jjamppong-bowl", "cu-jjanggu-baebulleo", "ottogi-bbaekjjajang-bag",
      "samyang-bigcup-samgyetang", "paldo-teumsae-bbalgye-cup", "paldo-sangnamja-garlic-yuk",
      "nissin-cupnoodle-original", "nissin-chicken-ramen", "nissin-ufo-yakisoba", "sapporo-ichiban-miso",
      "indomie-rendang", "indomie-ayam-panggang", "mie-sedaap-goreng", "mykuali-white-curry", "mykuali-red-tomyum",
      "prima-laksa", "prima-curry", "maggi-masala", "mama-shrimp-tomyum", "haohao-tom-chua-cay",
      "haohao-fried-noodle", "vifon-beef-rice-noodle", "nissin-donbei-kitsune", "marutai-tonkotsu",
      "tw-weilih-zhajiang", "masterkong-hongshao-beef"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v36 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v36 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v36 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 516, "v36 local poster count too small");
    need(grid.indexOf("card-country") >= 0, "country badge missing on cards");
    need(grid.indexOf("🇰🇷 한국") >= 0, "KR flag label missing");
    need(grid.indexOf("🇯🇵 일본") >= 0, "JP flag label missing");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#countryChips").innerHTML).indexOf('data-country="JP"') >= 0, "country JP chip missing");
    need(String(q("#countryChips").innerHTML).indexOf('data-country="KR"') >= 0, "country KR chip missing");
    /* 국가 필터: 일본만 보기 → JP 9종, 신라면 빠짐 */
    document.dispatch("click", q('[data-country="JP"]'));
    var jp = String(q("#grid").innerHTML);
    var jpRows = jp.split("data-open=").length - 1;
    need(jpRows === 143, "JP country filter rows " + jpRows);
    need(jp.indexOf('data-open="nissin-ufo-yakisoba"') >= 0, "JP filter lost ufo yakisoba");
    need(jp.indexOf('data-open="shin"') < 0, "JP filter kept shin");
    need(q("#filterReset").hidden === false, "country filter not counted in reset");
    document.dispatch("click", q("#filterReset"));
    /* 원산 필터: 수입·해외 35종 */
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "import filter rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 상세 시트 국가 배지 + 새 항목 정보 */
    document.dispatch("click", q('[data-open="nissin-ufo-yakisoba"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("tag-country") >= 0 && h1.indexOf("🇯🇵 일본") >= 0, "sheet country tag missing (JP)");
    need(h1.indexOf("555") >= 0, "ufo kcal missing");
    need(h1.indexOf("2,120") >= 0 || h1.indexOf("2120") >= 0, "ufo sodium missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="gs25-gonggangchun"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("945") >= 0 && (h2.indexOf("3,922") >= 0 || h2.indexOf("3922") >= 0), "gonggangchun nutrition missing");
    need(h2.indexOf("12,300") >= 0 || h2.indexOf("12300") >= 0, "gonggangchun price missing");
    need(h2.indexOf("2023.11.02") >= 0 || h2.indexOf("2023-11-02") >= 0, "gonggangchun releasedAt missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="indomie-rendang"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("🇮🇩 인도네시아") >= 0, "sheet country tag missing (ID)");
    need(h3.indexOf("420") >= 0, "rendang kcal missing");
    document.dispatch("click", q(".d-close"));
    document.dispatch("click", q('[data-open="pulmuone-saengmyeon-hot"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need((h4.indexOf("1,610") >= 0 || h4.indexOf("1610") >= 0) && h4.indexOf("340") >= 0, "saengmyeon hot nutrition missing");
    document.dispatch("click", q(".d-close"));
    /* 영어 모드: 국가 이름·칩이 영어 */
    document.dispatch("click", q('[data-lang="en"]'));
    var enChips = String(q("#countryChips").innerHTML);
    need(enChips.indexOf("🇯🇵 Japan") >= 0, "en JP country label missing");
    need(enChips.indexOf("🇰🇷 Korea") >= 0, "en KR country label missing");
    var enGrid = String(q("#grid").innerHTML);
    need(enGrid.indexOf("🇯🇵 Japan") >= 0, "en card country badge missing");
    need(enGrid.indexOf("Indomie Mi Goreng Rendang") >= 0, "en indomie name missing");
    document.dispatch("click", q('[data-lang="ko"]'));
  });


  step("v37Items", function () {
    /* v37: 신규 13종(국내 6 + 해외 7) · 총 517종(+승인 1=518) · 필리핀(PH) 국가 추가 · 상세 시트 이전/다음 이동 · 최근 본 맛 맞춤 추천 */
    var ids = ["chilgab-buldak-jjolmyeon-cup", "hanil-katsu-cold-soba-cup", "hanil-kimchi-bokkeum-udon-cup",
      "yeokjeon-kimchi-udon-cup", "emart24-golbaengi-bibimyeon", "emart24-gochujang-jeyuk-bokkeum-myeon",
      "nissin-raoh-shoyu", "sapporo-ichiban-shio", "nissin-cupnoodle-curry", "peyoung-sauce-yakisoba",
      "masterkong-laotan-beef", "unipresident-rouzao-bowl", "luckyme-pancit-canton"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v37 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v37 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v37 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 516, "v37 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(grid.indexOf("🇵🇭 필리핀") >= 0, "PH flag label missing on cards");
    var cchips = String(q("#countryChips").innerHTML);
    need(cchips.indexOf('data-country="PH"') >= 0, "country PH chip missing");
    need(String(q("#countryChips").innerHTML).indexOf("🇵🇭 필리핀") >= 0, "PH chip label missing");
    /* 필리핀 필터: 1종 */
    document.dispatch("click", q('[data-country="PH"]'));
    var phRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(phRows === 4, "PH country filter rows " + phRows);
    need(String(q("#grid").innerHTML).indexOf('data-open="luckyme-pancit-canton"') >= 0, "PH filter lost lucky me");
    document.dispatch("click", q("#filterReset"));
    /* 일본 13종·수입 42종 */
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v37 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v37 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 신규 항목 상세: 영양·국가 배지 */
    document.dispatch("click", q('[data-open="nissin-raoh-shoyu"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("🇯🇵 일본") >= 0, "raoh country tag missing");
    need(h1.indexOf("430") >= 0 && (h1.indexOf("2,320") >= 0 || h1.indexOf("2320") >= 0), "raoh nutrition missing");
    /* 상세 시트 이전/다음 이동 버튼 + 위치 표시 */
    need(h1.indexOf("d-nav") >= 0 && h1.indexOf("d-navbtn") >= 0, "sheet nav missing");
    need(h1.indexOf(" / 848") >= 0, "sheet nav position missing");
    var pos1 = h1.match(/d-navpos">([^<]+)/);
    var t1 = (h1.match(/id="dTitle">([^<]*)</) || [])[1] || "";
    document.dispatch("click", q("#sheetInner").querySelector('[data-nav="1"]'));
    var h2b = String(q("#sheetInner").innerHTML);
    var pos2 = h2b.match(/d-navpos">([^<]+)/);
    var t2 = (h2b.match(/id="dTitle">([^<]*)</) || [])[1] || "";
    need(pos1 && pos2 && pos1[1] !== pos2[1], "nav did not move position " + (pos1 && pos1[1]) + " -> " + (pos2 && pos2[1]));
    need(t1 && t2 && t1 !== t2, "nav did not change detail title: " + t1 + " -> " + t2);
    document.dispatchKey("ArrowLeft", q("#sheet"));
    var h2c = String(q("#sheetInner").innerHTML);
    var t3 = (h2c.match(/id="dTitle">([^<]*)</) || [])[1] || "";
    need(t3 === t1, "ArrowLeft did not return to previous ramen: " + t3 + " vs " + t1);
    var si = q("#sheetInner");
    var hasDc = String(si.innerHTML).indexOf("d-close") >= 0;
    var dcEl = document.querySelector(".d-close");
    need(hasDc && dcEl, "d-close missing html=" + hasDc + " el=" + !!dcEl);
    document.dispatch("click", dcEl);
    /* 기존 항목 보강: 시경픽 육개장칼면 영양정보 */
    document.dispatch("click", q('[data-open="segyeong-beef"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("545") >= 0 && (h3.indexOf("1,840") >= 0 || h3.indexOf("1840") >= 0), "segyeong nutrition missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 최근 본 맛 기반 맞춤 추천: 최근 본 2종 → 추천 줄 표시 */
    document.dispatch("click", q('[data-open="shin"]')); document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="buldak"]')); document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    var recRow = String(q("#recRow").innerHTML);
    var recN = recRow.split("rec-item").length - 1;
    need(recN === 4, "recent rec count " + recN);
    need(q("#recWrap").hidden === false, "recWrap hidden with recs");
    need(recRow.indexOf('data-recent="shin"') < 0 && recRow.indexOf('data-recent="buldak"') < 0, "recs include recent items");
    need(String(q("#recLbl").textContent || "").indexOf("최근 본 맛") >= 0, "recLbl text missing");
    /* 영어·일본어·태국어·베트남어·스페인어·중국어: 신규 이름·국가·UI 문구 */
    document.dispatch("click", q('[data-lang="en"]'));
    need(String(q("#countryChips").innerHTML).indexOf("🇵🇭 Philippines") >= 0, "en PH chip missing");
    need(String(q("#grid").innerHTML).indexOf("Lucky Me! Pancit Canton Original") >= 0, "en new name missing");
    need(String(q("#recLbl").textContent || "").indexOf("More like what you viewed") >= 0, "en recLbl missing");
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q("#recentClear"));
 });

  step("v38Olympics", function () {
    /* v38: 올림픽 종목 확장 — 봉지라면(246)·컵라면(311)·네임드(한국 대표 베스트 32) 고정 명단 */
    var seeds = ["shin", "shin-black", "jin-spicy", "jin-mild", "ansung", "neoguri", "jjapagetti", "samyang",
      "buldak", "carbonara", "bibim", "yeol", "chamkkae", "yukgaejang", "wangttukkeong", "teumsae",
      "jin-jjamppong", "samyang-buldak-bigcup", "ojingeo", "sarigomtang", "twigim-udon", "gimchi-sabal",
      "ottogi-ramyeon-bokki", "ottogi-cupnoodle-spicy", "snackmyeon", "mukpama", "jjawang", "baehongdong",
      "paldo-dosirak", "kokomen", "kan-jjamppong", "nagasaki"];
    document.dispatch("click", all('[data-tab="olympics"]')[0]);
    var cats = all("[data-olycat]", q("#olyCats"));
    need(cats.length === 6, "oly cat count " + cats.length);
    var catHtml = String(q("#olyCats").innerHTML);
    need(catHtml.indexOf('data-olycat="bag"') >= 0 && catHtml.indexOf('data-olycat="cup"') >= 0 && catHtml.indexOf('data-olycat="named"') >= 0, "new oly cats missing");
    need(catHtml.indexOf("봉지라면") >= 0 && catHtml.indexOf("332") >= 0, "bag cat label/count missing: " + catHtml.slice(0, 280));
    need(catHtml.indexOf("컵라면") >= 0 && catHtml.indexOf("559") >= 0, "cup cat label/count missing: " + catHtml.slice(catHtml.indexOf("컵라면"), catHtml.indexOf("컵라면") + 120));
    need(catHtml.indexOf("네임드 올림픽") >= 0 && catHtml.indexOf("32") >= 0, "named cat label/count missing");
    function catBtn(id) { return all('[data-olycat="' + id + '"]', q("#olyCats"))[0]; }
    function sizeBtn(n) { return all('[data-olysize="' + n + '"]', q("#olySizes"))[0]; }
    need(q("#olyModes").hidden === true, "olyModes should be hidden on all cat");
    /* 봉지라면: 247종(승인 1종 포함) → 32·16·8강 전부 열림 */
    document.dispatch("click", catBtn("bag"));
    need(sizeBtn(32).getAttribute("disabled") === null, "bag 32 size disabled");
    need(String(q("#olyHint").textContent || "").indexOf("332") >= 0, "bag hint missing 332: " + String(q("#olyHint").textContent || "").slice(0, 160));
    document.dispatch("click", q("#olyStart"));
    var play = String(q("#olyPlay").innerHTML);
    need(play.indexOf('class="oly-round">32강<') >= 0, "bag 32 round missing");
    need(all("[data-oly]", q("#olyPlay")).length === 2, "bag match cards missing");
    document.dispatch("click", all("[data-olyquit]", q("#olyPlay"))[0]);
    /* 컵라면: 312종(승인 1종 포함) → 32강 열림 */
    document.dispatch("click", catBtn("cup"));
    need(sizeBtn(32).getAttribute("disabled") === null, "cup 32 size disabled");
    need(String(q("#olyHint").textContent || "").indexOf("559") >= 0, "cup hint missing 559: " + String(q("#olyHint").textContent || "").slice(0, 160));
    document.dispatch("click", q("#olyStart"));
    need(String(q("#olyPlay").innerHTML).indexOf('class="oly-round">32강<') >= 0, "cup 32 round missing");
    document.dispatch("click", all("[data-olyquit]", q("#olyPlay"))[0]);
    /* 네임드: 한국 대표 베스트 32 고정 명단 + 잠긴 인기 32 모드 */
    document.dispatch("click", catBtn("named"));
    need(q("#olyModes").hidden === false, "olyModes hidden on named");
    var modesHtml = String(q("#olyModes").innerHTML);
    need(modesHtml.indexOf("한국에서 가장 대중적인 대표 라면 32종") >= 0, "named desc missing");
    need(modesHtml.indexOf("베스트 32") >= 0 && modesHtml.indexOf("인기 32") >= 0, "named mode buttons missing");
    var popBtn = all('[data-olymode="popular"]', q("#olyModes"))[0];
    need(popBtn && popBtn.getAttribute("aria-disabled") === "true" && popBtn.getAttribute("disabled") !== null, "popular should be locked");
    need(modesHtml.indexOf("/32") >= 0, "popular lock progress missing");
    document.dispatch("click", popBtn);
    need(all('[data-olymode="best"]', q("#olyModes"))[0].getAttribute("aria-pressed") === "true", "locked popular toggled");
    need(String(q("#olyHint").textContent || "").indexOf("32") >= 0, "named hint missing 32");
    document.dispatch("click", q("#olyStart"));
    need(String(q("#olyPlay").innerHTML).indexOf('class="oly-round">32강<') >= 0, "named 32 round missing");
    var cards = all("[data-oly]", q("#olyPlay"));
    need(cards.length === 2, "named match cards missing");
    for (var ci = 0; ci < cards.length; ci++) need(seeds.indexOf(cards[ci].dataset.oly) >= 0, "named card not in seeds: " + cards[ci].dataset.oly);
    for (var g = 0; g < 40; g++) {
      var cs = all("[data-oly]", q("#olyPlay"));
      if (!cs.length) break;
      document.dispatch("click", cs[0]);
    }
    var winHtml = String(q("#olyWin").innerHTML);
    need(winHtml.indexOf("네임드 올림픽") >= 0 && winHtml.indexOf("32강 우승") >= 0, "named win meta missing");
    document.dispatch("click", all("[data-olyother]", q("#olyWin"))[0]);
    need(q("#olyHome").hidden === false, "olyHome not back after other");
    need(String(q("#olyHist").innerHTML).indexOf("네임드") >= 0, "named history row missing");
    /* 7개국어: 새 종목·모드 라벨 + 비한국어 화면 한글 누출 0 */
    var langMap = {
      en: ["Bag ramen", "Cup ramen", "Named · Best 32", "Best 32", "Popular 32"],
      zh: ["袋装拉面", "杯装拉面", "名人堂 · 韩国最佳32", "最佳32", "人气32"],
      ja: ["袋麺", "カップ麺", "ネームド・韓国ベスト32", "ベスト32", "人気32"],
      th: ["บะหมี่ซอง", "บะหมี่ถ้วย", "เนมด์ · 32 ตำนานเกาหลี", "32 ที่สุด", "ยอดนิยม 32"],
      vi: ["Mì gói", "Mì ly", "Huyền thoại · Top 32 Hàn Quốc", "Top 32", "Phổ biến 32"],
      es: ["Ramen en bolsa", "Ramen en vaso", "Named · Top 32 de Corea", "Mejores 32", "Populares 32"]
    };
    for (var code in langMap) {
      if (!langMap.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var ch = String(q("#olyCats").innerHTML), mh = String(q("#olyModes").innerHTML);
      var ex = langMap[code];
      need(ch.indexOf(ex[0]) >= 0 && ch.indexOf(ex[1]) >= 0 && ch.indexOf(ex[2]) >= 0, code + " oly cats not translated");
      need(mh.indexOf(ex[3]) >= 0 && mh.indexOf(ex[4]) >= 0, code + " named modes not translated");
      var blob = ch + mh + String(q("#olyHint").textContent || "") + String(q("#olyNote").textContent || "") + String(q("#olyHist").innerHTML);
      need(!/[\uac00-\ud7a3]/.test(blob), code + " olympics Korean leak: " + (blob.match(/[\uac00-\ud7a3]+/) || [""])[0]);
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });


  step("v39Items", function () {
    /* v39: 신규 16종(국내 6 + 해외 10) · 총 533종(+승인 1=534) · 판매처 배지·근처 판매처 지도(7개국어) */
    var ids = ["paldofood-ari-truffle-cup", "paldofood-ari-gochujang-butter-cup", "paldofood-ari-huchu-rabokki-cup",
      "cu-deulkkae-nurungji-sujebi", "cu-fried-kimchi-nabe-udon", "shin-heritage",
      "nissin-cupnoodle-domino-chili-tomato", "nissin-cupnoodle-gindaco", "nissin-cupnoodle-karamucho",
      "nissin-cupnoodle-gohandesuyo", "nissin-cupnoodle-black-pepper-crab",
      "nissin-cupnoodle-mentaiko-creamy-seafood-big", "samyang-buldak-swicy",
      "indomie-korean-k-rose", "indomie-korean-spicy-ramyeon", "indomie-korean-fiery-chikin"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v39 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v39 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v39 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 530, "v39 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    /* 원산 필터: 수입·해외 51종(일본 19종) */
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v39 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v39 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 신규 국내 항목: 영양·가격·판매처 배지(이마트24·롯데마트) + 네이버지도 링크 */
    document.dispatch("click", q('[data-open="paldofood-ari-truffle-cup"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("500") >= 0 && (h1.indexOf("1,340") >= 0 || h1.indexOf("1340") >= 0), "ari truffle nutrition missing");
    need(h1.indexOf("2,200") >= 0, "ari truffle price missing");
    need(h1.indexOf("data-seller-box") >= 0 && h1.indexOf("주요 판매처") >= 0, "seller box/title missing");
    need(h1.indexOf('data-seller="emart24"') >= 0 && h1.indexOf('data-seller="lotte"') >= 0, "ari seller badges missing");
    need(h1.indexOf('data-seller="cu"') < 0, "ari should not show CU badge");
    need(h1.indexOf("https://map.naver.com/p/search/") >= 0, "naver map link missing");
    need(h1.indexOf('data-seller-map="emart24"') >= 0, "primary map seller should be emart24");
    need(h1.indexOf("실시간 재고와 다를 수 있어요") >= 0, "seller note missing");
    /* CU 항목: CU 배지 + CU 기준 지도 검색 */
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="cu-deulkkae-nurungji-sujebi"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf('data-seller="cu"') >= 0, "CU badge missing on cu item");
    need(h2.indexOf("https://map.naver.com/p/search/CU") >= 0, "CU map link missing: " + (h2.match(/map\.naver\.com\/p\/search\/[^"]{0,40}/) || [""])[0]);
    need(h2.indexOf("523") >= 0, "cu deulkkae kcal missing");
    /* 신라면 문화유산 한정판: 판매처 미지정 → 대형마트·온라인 배지 */
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="shin-heritage"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("40주년") >= 0 && h3.indexOf("2026.11.10") >= 0, "shin heritage info missing");
    need(h3.indexOf('data-seller="mart"') >= 0 && h3.indexOf("대형마트·온라인") >= 0, "fallback seller badge missing");
    need(h3.indexOf("https://map.naver.com/p/search/") >= 0, "fallback naver map missing");
    /* 해외 항목: 닛신 도미노·삼양 스와이시·인도미 K-로제 */
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-cupnoodle-domino-chili-tomato"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("GDPR") < 0 && h4.indexOf("🇯🇵 일본") >= 0, "domino country tag missing");
    need(h4.indexOf("390") >= 0 && (h4.indexOf("1,808") >= 0 || h4.indexOf("1808") >= 0), "domino nutrition missing");
    need(h4.indexOf("248") >= 0, "domino yen price missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="samyang-buldak-swicy"]'));
    var h5 = String(q("#sheetInner").innerHTML);
    need(h5.indexOf("1,920") >= 0 && h5.indexOf("500") >= 0 && (h5.indexOf("1,230") >= 0 || h5.indexOf("1230") >= 0), "swicy info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="indomie-korean-k-rose"]'));
    var h6 = String(q("#sheetInner").innerHTML);
    need(h6.indexOf("🇮🇩 인도네시아") >= 0 && h6.indexOf("390") >= 0 && (h6.indexOf("1,000") >= 0 || h6.indexOf("1000") >= 0), "indomie k-rose info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 기존 항목 보강: 장인라면 소컵 CU 2,400원·71g, 삼계탕라면 12-21 재확인, 세븐일레븐 배지 */
    document.dispatch("click", q('[data-open="mishi-dambak-cup"]'));
    var h7 = String(q("#sheetInner").innerHTML);
    need(h7.indexOf("2,400") >= 0 && h7.indexOf("71g") >= 0 && h7.indexOf("235") >= 0, "mishi dambak cup update missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nongshim-samgyetang"]'));
    var h8 = String(q("#sheetInner").innerHTML);
    need(h8.indexOf("1,780") >= 0 && h8.indexOf("500") >= 0 && h8.indexOf("121g") >= 0, "samgyetang nutrition missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="segyeong-beef"]'));
    var h9 = String(q("#sheetInner").innerHTML);
    need(h9.indexOf('data-seller="seven"') >= 0, "7-Eleven badge missing on segyeong");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 7개국어: 판매처 라벨·지도 버튼·외국어 모드 Google Maps + 한글 누출 0 */
    var smap = {
      en: ["Emart24", "Lotte Mart", "Open nearby stores map", "Where to buy"],
      zh: ["易买得24", "乐天玛特", "查看附近销售点地图", "主要销售渠道"],
      ja: ["イーマート24", "ロッテマート", "近くの販売店マップを見る", "主な販売店"],
      th: ["อีมาร์ท24", "โลตัส Mart", "ดูแผนที่ร้านค้าใกล้เคียง", "ช่องทางจำหน่ายหลัก"],
      vi: ["Emart24", "Lotte Mart", "Xem bản đồ cửa hàng gần đây", "Nơi bán chính"],
      es: ["Emart24", "Lotte Mart", "Ver mapa de tiendas cercanas", "Dónde comprarlo"]
    };
    smap.th[1] = "โลตัสมาร์ท";
    for (var code in smap) {
      if (!smap.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="paldofood-ari-truffle-cup"]'));
      var hs = String(q("#sheetInner").innerHTML);
      var ex = smap[code];
      need(hs.indexOf(ex[0]) >= 0 && hs.indexOf(ex[1]) >= 0, code + " seller badge labels missing");
      need(hs.indexOf(ex[2]) >= 0 && hs.indexOf(ex[3]) >= 0, code + " seller map button/title missing");
      need(hs.indexOf("https://www.google.com/maps/search/") >= 0, code + " google maps link missing");
      need(hs.indexOf("map.naver.com") < 0, code + " naver link leaked in " + code);
      var si0 = hs.indexOf('class="seller-wrap"');
      var seg = hs.slice(si0, hs.indexOf('class="seller-note"', si0) + 220);
      need(si0 >= 0 && !/[\uac00-\ud7a3]/.test(seg), code + " seller Korean leak: " + (seg.match(/[\uac00-\ud7a3]+/) || [""])[0]);
      var d0 = hs.indexOf('class="d-desc"');
      var dseg = hs.slice(d0, hs.indexOf("</p>", d0));
      need(d0 >= 0 && !/[\uac00-\ud7a3]/.test(dseg), code + " desc Korean leak: " + (dseg.match(/[\uac00-\ud7a3]+/) || [""])[0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });


  step("v40Items", function () {
    /* v40: 신규 10종(국내 5 + 해외·수출 5) · 총 543종(+승인 1=544) · 2종 비교 원산지·판매처·조리 방식·복사 버튼 */
    var ids = ["hanil-pocha-bajirak-kalguksu", "hanil-mala-flat-noodle-bokki", "iga-hankki-nurungji-sujebi",
      "gs25-hyeja-jeontong-udon", "gs25-real-deep-kalguksu", "seven-jp-chiikawa-haidoku-ramen",
      "nissin-saikyo-donbei-kamodashi-soba", "nissin-sapporo-ichimaru-ginger-miso",
      "nissin-cupnoodle-winter-milk-seafood", "samyang-buldak-truffle"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v40 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v40 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v40 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 540, "v40 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    /* 국가 필터: 일본 23종 · 수입·해외 55종 */
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v40 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v40 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* CU 한일 포차바지락칼국수: 365kcal·나트륨 2,200mg·CU 배지·5,500원 */
    document.dispatch("click", q('[data-open="hanil-pocha-bajirak-kalguksu"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("365") >= 0 && (h1.indexOf("2,200") >= 0 || h1.indexOf("2200") >= 0), "pocha kalguksu nutrition missing");
    need(h1.indexOf("5,500") >= 0 && h1.indexOf('data-seller="cu"') >= 0, "pocha kalguksu price/CU badge missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* GS25 리얼프라이스 깊은 감칠맛의 칼국수: 342kcal·1,780mg·GS25 배지·전자레인지 */
    document.dispatch("click", q('[data-open="gs25-real-deep-kalguksu"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("342") >= 0 && (h2.indexOf("1,780") >= 0 || h2.indexOf("1780") >= 0), "real kalguksu nutrition missing");
    need(h2.indexOf('data-seller="gs25"') >= 0 && h2.indexOf("전자레인지") >= 0, "real kalguksu seller/cook missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 이가 한끼 누룽지수제비: 447kcal·나트륨 미확인·CU */
    document.dispatch("click", q('[data-open="iga-hankki-nurungji-sujebi"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("447") >= 0 && h3.indexOf("확인되지 않았다") >= 0, "iga nurungji info missing");
    need(h3.indexOf('data-seller="cu"') >= 0, "iga nurungji CU badge missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 세븐일레븐 재팬 배덕 라멘: 일본·431kcal·1,847mg */
    document.dispatch("click", q('[data-open="seven-jp-chiikawa-haidoku-ramen"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("🇯🇵 일본") >= 0 && h4.indexOf("431") >= 0 && (h4.indexOf("1,847") >= 0 || h4.indexOf("1847") >= 0), "chiikawa ramen info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 삼양 불닭 트러플: 한국 제조·520kcal·1,490mg */
    document.dispatch("click", q('[data-open="samyang-buldak-truffle"]'));
    var h5 = String(q("#sheetInner").innerHTML);
    need(h5.indexOf("🇰🇷 한국") >= 0 && h5.indexOf("520") >= 0 && (h5.indexOf("1,490") >= 0 || h5.indexOf("1490") >= 0), "buldak truffle info missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 7개국어: v40 비교 UI 키·신규 이름 5개 언어에 한글 누출 없음 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["cmpRowOrigin", "cmpRowSeller", "cmpRowCook", "cookBag", "cmpCopy", "cmpCopied", "cmpCopyFail"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v40 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v40 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v40 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v40 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) need(nm[ids[i]][langs[l2]], "v40 name lang missing: " + ids[i] + "." + langs[l2]);
    }
  });


  step("v41Items", function () {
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
    need(total === 848, "v41 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v41 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v41 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 552, "v41 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v41 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v41 import rows " + impRows);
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

  step("v42Items", function () {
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
    need(total === 848, "v42 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v42 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v42 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 564, "v42 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v42 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v42 import rows " + impRows);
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
    var sm0 = /(\d+)\/13개국 완주/.exec(c0);
    need(c0.indexOf("국가별 도장깨기") >= 0 && sm0, "country stamp summary missing " + c0.slice(0, 300));
    need(c0.indexOf('class="bstamp-chip cstamp-chip') >= 0, "country stamp chips missing");
    /* 필리핀(1종) 완주 + 일본 1종 먹음 표시 */
    document.dispatch("click", q('[data-open="luckyme-pancit-canton"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="luckyme-pancit-canton"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="luckyme-pancit-canton-chilimansi"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="luckyme-pancit-canton-chilimansi"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="luckyme-pancit-canton-original-barbecue"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="luckyme-pancit-canton-original-barbecue"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="luckyme-pancit-canton-extra-hot-chili-cheese"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="luckyme-pancit-canton-extra-hot-chili-cheese"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-cupnoodle-miso"]'));
    document.dispatch("click", q("#sheetInner").querySelector('[data-eat="nissin-cupnoodle-miso"]'));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    var c1 = String(q("#collect").innerHTML);
    var sm1 = /(\d+)\/13개국 완주/.exec(c1);
    need(sm1 && Number(sm1[1]) === Number(sm0[1]) + 1, "country stamp done count wrong " + (sm1 && sm1[0]) + " from " + (sm0 && sm0[0]));
    var ph = q("#collect").querySelector('[data-country="PH"]');
    need(ph && ph.className.indexOf("done") >= 0, "PH country stamp not done");
    var phHtml = /<button[^>]*data-country="PH"[^>]*>[\s\S]*?<\/button>/.exec(c1);
    need(phHtml && phHtml[0].indexOf("4/4") >= 0 && phHtml[0].indexOf("✓") >= 0, "PH stamp count missing " + (phHtml && phHtml[0]));
    need(phHtml[0].indexOf("🇵🇭") >= 0 && phHtml[0].indexOf("필리핀") >= 0, "PH flag/name missing");
    var jpHtml = /<button[^>]*data-country="JP"[^>]*>[\s\S]*?<\/button>/.exec(c1);
    need(jpHtml && jpHtml[0].indexOf("1/143") >= 0, "JP stamp count missing");
    /* 칩 클릭 → 국가 필터로 이동 */
    document.dispatch("click", ph);
    var phRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(phRows === 4, "country stamp click rows " + phRows);
    need(q("#countryChips").querySelector('[data-country="PH"]').className.indexOf("on") >= 0, "country filter chip not on");
    need(q("#collect").querySelector('[data-country="PH"]').className.indexOf("on") >= 0, "country stamp chip not on");
    document.dispatch("click", q("#filterReset"));
    /* 7개국어: 국가별 도장깨기 라벨 */
    var cLang = {ja:"国別制覇スタンプ", zh:"国家制霸印章", th:"สะสมตราตามประเทศ", vi:"Bộ tem theo quốc gia", es:"Sellos por país"};
    for (var code in cLang) {
      if (!cLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var ccss = String(q("#collect").innerHTML || "");
      var cc = ccss.slice(ccss.indexOf('class="bstamp cstamp"'));
      need(cc.indexOf(cLang[code]) >= 0, code + " country stamp title missing: " + cc.slice(0, 260));
      need(!/[\uac00-\ud7a3]/.test(cc), code + " country stamp Korean leak");
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  step("v43Items", function () {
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
    need(total === 848, "v43 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v43 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v43 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 575, "v43 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v43 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v43 import rows " + impRows);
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
    need(card2.indexOf("볶음") >= 0, "stats top category missing");
    need(card2.indexOf("봉지") >= 0, "stats top format missing");
    var share2 = String(modal2.querySelector("#statsShare").value || "");
    need(share2.indexOf("볶음") >= 0 && share2.indexOf("봉지") >= 0, "stats share top cat/form missing: " + share2.slice(0, 200));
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

  step("v44Items", function () {
    /* v44: 신규 12종(국내 1 + 일본 5 + 해외 6) · 총 591종(+승인 1=592) · 빠른 컬렉션(7개국어) */
    var ids = ["pulmuone-seoul-kalguksu", "acecook-corn-shio-butter", "acecook-asari-shoyu-butter", "seven-premium-sendai-karamiso", "myojo-ippei-chan-yakisoba", "acecook-supercup-tonkotsu", "unipresident-manhan-tsaoshao-beef", "unipresident-laotan-suancai-beef", "luckyme-pancit-canton-chilimansi", "popmie-ayam-bawang", "waiwai-tom-yum-shrimp", "maggi-kari"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v44 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v44 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v44 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v44 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v44 import rows " + impRows);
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
    /* v44: 빠른 컬렉션 7칩 — 한 번 눌러 테마만 보기, 다시 누르면 해제, 7개국어 키 */
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var chips = all("[data-qc]", q("#qcChips"));
    need(chips.length === 7, "quick collection chip count " + chips.length);
    need(String(q("#qcLbl").textContent || "").indexOf("빠른 컬렉션") >= 0, "quick collection label missing");
    function countOf(id) {
      var m = new RegExp('data-qc="' + id + '"[^>]*>[^<]*<span class="chip-n">(\\d+)<\\/span>').exec(String(q("#qcChips").innerHTML));
      return m ? Number(m[1]) : NaN;
    }
    var cnt = {}, expCnt = {new: 257, light: 273, lowna: 247, value: 98, hot: 37, micro: 66, import: 280};
    var qids = ["new", "light", "lowna", "value", "hot", "micro", "import"];
    for (var ci = 0; ci < qids.length; ci++) {
      cnt[qids[ci]] = countOf(qids[ci]);
      need(cnt[qids[ci]] >= expCnt[qids[ci]] && cnt[qids[ci]] <= expCnt[qids[ci]] + 1, "quick count " + qids[ci] + " " + cnt[qids[ci]] + " vs " + expCnt[qids[ci]]);
    }
    /* 2026 신상: 한 번 눌러 그 컬렉션만 */
    document.dispatch("click", q('[data-qc="new"]'));
    var nNew = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nNew === cnt.new, "new quick rows " + nNew + " != " + cnt.new);
    need(q('[data-qc="new"]').getAttribute("aria-pressed") === "true", "new chip not pressed");
    need(q('[data-fresh="2026"]').classList.contains("on"), "fresh filter chip not synced");
    /* 다른 필터가 켜져 있어도 컬렉션은 그 테마만 보여 준다 */
    document.dispatch("click", q('[data-brand="농심"]'));
    document.dispatch("click", q('[data-qc="hot"]'));
    var nHot = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nHot === cnt.hot, "hot quick rows " + nHot + " != " + cnt.hot);
    need(q('[data-qc="new"]').getAttribute("aria-pressed") === "false", "new chip still pressed");
    need(q('[data-qc="hot"]').getAttribute("aria-pressed") === "true", "hot chip not pressed");
    need(q('[data-brand="all"]').classList.contains("on"), "brand filter not cleared");
    /* 수입·해외 컬렉션은 일본 49 + 해외 38 */
    document.dispatch("click", q('[data-qc="import"]'));
    var nImp = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nImp === cnt.import, "import quick rows " + nImp + " != " + cnt.import);
    need(q('[data-origin="import"]').classList.contains("on"), "origin filter chip not synced");
    /* 다시 누르면 해제 */
    document.dispatch("click", q('[data-qc="import"]'));
    var nAll = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nAll === 848, "quick off rows " + nAll);
    need(q('[data-qc="import"]').getAttribute("aria-pressed") === "false", "import chip still pressed");
    /* 5개 언어 라벨은 사전에서 확인 (한글 누출 0) */
    var ui = window.RAMEN_I18N.ui;
    var qLang = {ja:["クイックコレクション", "2026新作"], zh:["快捷合集", "2026新品"], th:["คอลเลกชันด่วน", "ใหม่ปี 2026"], vi:["Bộ sưu tập nhanh", "Hàng mới 2026"], es:["Colecciones rápidas", "Novedades 2026"]};
    for (var code in qLang) {
      if (!qLang.hasOwnProperty(code)) continue;
      need(ui.qcLbl[code] === qLang[code][0], code + " qcLbl " + ui.qcLbl[code]);
      need(ui.qcNew[code] === qLang[code][1], code + " qcNew " + ui.qcNew[code]);
    }
  });

  step("v45Items", function () {
    /* v45: 신규 12종(국내 2 + 일본 6 + 해외 4) · 총 603종(+승인 1=604) · 미국(US) 국가 추가 · 600종 돌파 */
    var ids = ["cu-cheatkey-fried-udon", "hanil-jinhan-gogi-jjamppong", "sapporo-misogin-miso-butter-corn", "myojo-charumera-fugu-shio", "acecook-sakebishio-miso", "maruchan-kogane-tanuki-soba", "myojo-bakuabura-haitoku-aburasoba", "yamadai-sugomen-sugoi-shoyu", "indomie-mi-goreng-satay", "prima-taste-chilli-crab-lamian", "nissin-demae-iccho-big-cup-sesame-oil", "maruchan-ramen-chicken-us"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v45 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v45 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v45 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v45 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="US"]'));
    var usHtml = String(q("#grid").innerHTML);
    var usRows = usHtml.split("data-open=").length - 1;
    need(usRows === 36 && usHtml.indexOf('data-open="maruchan-ramen-chicken-us"') >= 0 && usHtml.indexOf('data-open="nissin-cupnoodles-spicy-birria-beef-us"') >= 0 && usHtml.indexOf('data-open="nissin-cupnoodles-spicy-jalapeno-chicken-us"') >= 0, "v45 US rows " + usRows);
    need(usHtml.indexOf("🇺🇸 미국") >= 0, "v45 US badge missing");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-origin="import"]'));
    var impRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(impRows === 280, "v45 import rows " + impRows);
    document.dispatch("click", q("#filterReset"));
    /* 국내 2종: 가격·설명 */
    var krChecks = [
      ["cu-cheatkey-fried-udon", ["2,200", "카레우동", "2026-12-21"]],
      ["hanil-jinhan-gogi-jjamppong", ["5,900", "고기짬뽕", "2026-12-21"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v45 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 6종: 영양·엔화·국가 배지 */
    var jpChecks = [
      ["sapporo-misogin-miso-butter-corn", ["445", "2,201", "288엔"]],
      ["myojo-charumera-fugu-shio", ["300", "1,690", "252엔"]],
      ["acecook-sakebishio-miso", ["386", "1,808", "298엔"]],
      ["maruchan-kogane-tanuki-soba", ["729", "2,908", "298엔"]],
      ["myojo-bakuabura-haitoku-aburasoba", ["790", "2,397", "324엔"]],
      ["yamadai-sugomen-sugoi-shoyu", ["414", "2,869", "308엔"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v45 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v45 JP badge missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 4종: 국가 배지·영양·현지 가격/조리 */
    var ovChecks = [
      ["indomie-mi-goreng-satay", "🇮🇩 인도네시아", "374", "721", "£0.55"],
      ["prima-taste-chilli-crab-lamian", "🇸🇬 싱가포르", "573", "1,598", "S$9.91"],
      ["nissin-demae-iccho-big-cup-sesame-oil", "🇭🇰 홍콩", "445", "1,960", "3분"],
      ["maruchan-ramen-chicken-us", "🇺🇸 미국", "370", "1,520", "$3.58"]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v45 country badge missing " + ovChecks[i][0]);
      need(ho.indexOf(ovChecks[i][2]) >= 0 && ho.indexOf(ovChecks[i][3]) >= 0, "v45 nutrition missing " + ovChecks[i][0]);
      need(ho.indexOf(ovChecks[i][4]) >= 0, "v45 local info missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: 새 UI 2키·이름 12종·브랜드 야마다이·국가 US */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, co = window.RAMEN_I18N.countries, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["distHeat", "distCountry"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v45 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v45 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v45 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v45 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v45 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v45 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    need(br["야마다이"], "v45 brand translation missing: 야마다이");
    for (var l3 = 0; l3 < langs.length; l3++) need(br["야마다이"][langs[l3]], "v45 brand lang missing: " + langs[l3]);
    need(co.US, "v45 US country translation missing");
    for (var l4 = 0; l4 < langs.length; l4++) {
      need(co.US[langs[l4]], "v45 US lang missing: " + langs[l4]);
      need(!/[\uac00-\ud7a3]/.test(co.US[langs[l4]]), "v45 US Korean leak: " + langs[l4]);
    }
  });

  step("v45Dist", function () {
    /* v45: 도감 분포 확장 — 맵기 5단계 막대 + 국가별 분포 막대, 누르면 필터 연동, 7개국어 */
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var db = String(q("#distBody").innerHTML);
    var heats = db.split('data-dbar="heat-').length - 1;
    var ctry = db.split('data-dbar="country-').length - 1;
    need(heats === 5, "dist heat bars " + heats);
    need(ctry === 13, "dist country bars " + ctry);
    function barN(key) {
      var re = new RegExp('data-dbar="' + key + '"[\\s\\S]*?<span class="dist-bar-n">(\\d+)<\\/span>');
      var m = re.exec(db);
      return m ? Number(m[1]) : NaN;
    }
    var sum = 0, hs = [];
    for (var lv = 1; lv <= 5; lv++) { var v = barN("heat-" + lv); hs.push(v); sum += v; }
    need(sum === 848, "dist heat sum " + sum);
    need(hs[0] === 253 && hs[4] === 38, "dist heat counts " + hs.join(","));
    need(barN("country-KR") === 568 && barN("country-JP") === 143 && barN("country-US") === 36, "dist country counts KR/JP/US: " + [barN("country-KR"), barN("country-JP"), barN("country-US")]);
    need(db.indexOf("🇺🇸 미국") >= 0, "dist country US label missing");
    /* 맵기 막대 클릭 → 아주 매움 30종, 필터 칩·막대 켜짐 */
    document.dispatch("click", q('[data-dbar="heat-5"]'));
    var nHot = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nHot === 38, "dist heat5 rows " + nHot);
    need(q('[data-heat="5"]').classList.contains("on"), "heat chip not synced from dist bar");
    need(q('[data-dbar="heat-5"]').getAttribute("aria-pressed") === "true", "dist heat bar not pressed");
    document.dispatch("click", q("#filterReset"));
    /* 국가 막대 클릭 → 미국 1종, 국가 칩·막대 켜짐 */
    document.dispatch("click", q('[data-dbar="country-US"]'));
    var nUS = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nUS === 36, "dist country US rows " + nUS);
    need(q('[data-country="US"]').classList.contains("on"), "country chip not synced from dist bar");
    need(q('[data-dbar="country-US"]').getAttribute("aria-pressed") === "true", "dist country bar not pressed");
    document.dispatch("click", q("#filterReset"));
    var nAll = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(nAll === 848, "dist reset rows " + nAll);
    /* 7개국어 라벨·배지·한글 누출 0 */
    var dLang = {ja:["辛さの内訳", "国別の内訳", "800種突破"], zh:["辣度分布", "国家分布", "突破800种"], th:["การกระจายความเผ็ด", "การกระจายตามประเทศ", "เกิน 800 ชนิด"], vi:["Phân bố độ cay", "Phân bố theo quốc gia", "Vượt 800 loại"], es:["Reparto de picante", "Reparto por país", "Más de 800"]};
    for (var code in dLang) {
      if (!dLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var dbody = String(q("#distBody").innerHTML);
      var dtxt = String(q("#distTitle").textContent || "") + " " + String(q("#distBadge").textContent || "");
      var dtext = String(q("#distBody").textContent || "");
      need(dbody.indexOf(dLang[code][0]) >= 0, code + " distHeat label missing");
      need(dbody.indexOf(dLang[code][1]) >= 0, code + " distCountry label missing");
      need(dtxt.indexOf(dLang[code][2]) >= 0, code + " distBadge missing");
      need(!/[\uac00-\ud7a3]/.test(dtext + " " + dtxt), code + " dist Korean leak: " + (dtext.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  step("v46Items", function () {
    /* v46: 신규 12종(국내 2 + 일본 4 + 해외 6) · 총 615종(+승인 1=616) · 100g당 비교 지표 */
    var ids = ["cu-miseong-haejang-pollock", "cu-miseong-haejang-eomuk", "seven-premium-hakata-motsunabe-ramen", "nissin-mao-daimaou-miso", "myojo-megami-sapporo-black-shoyu", "sanyo-goma-mania-tantanmen", "nissin-cupnoodles-spicy-birria-beef-us", "nissin-cupnoodles-spicy-jalapeno-chicken-us", "nissin-geki-kimcheese-in", "nissin-geki-truffcarbo-in", "luckyme-pancit-canton-original-barbecue", "luckyme-pancit-canton-extra-hot-chili-cheese"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v46 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v46 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v46 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    var jpRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(jpRows === 143, "v46 JP rows " + jpRows);
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="US"]'));
    var usHtml = String(q("#grid").innerHTML);
    need(usHtml.split("data-open=").length - 1 === 36 && usHtml.indexOf('data-open="nissin-cupnoodles-spicy-birria-beef-us"') >= 0, "v46 US rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="IN"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 4, "v46 IN rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="PH"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 4, "v46 PH rows");
    document.dispatch("click", q("#filterReset"));
    /* 국내 2종 상세 */
    var krChecks = [
      ["cu-miseong-haejang-pollock", ["1,800", "해장", "2026-12-21"]],
      ["cu-miseong-haejang-eomuk", ["1,800", "해장", "2026-12-21"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v46 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 4종 */
    var jpChecks = [
      ["seven-premium-hakata-motsunabe-ramen", ["462", "2,751", "248엔"]],
      ["nissin-mao-daimaou-miso", ["426", "2,476", "368엔"]],
      ["myojo-megami-sapporo-black-shoyu", ["376", "2,672", "300엔"]],
      ["sanyo-goma-mania-tantanmen", ["523", "2,044", "278엔"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v46 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v46 JP badge missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 6종 */
    var ovChecks = [
      ["nissin-cupnoodles-spicy-birria-beef-us", "🇺🇸 미국", ["290", "1,210"]],
      ["nissin-cupnoodles-spicy-jalapeno-chicken-us", "🇺🇸 미국", ["290", "1,200"]],
      ["nissin-geki-kimcheese-in", "🇮🇳 인도", ["574", "3,028", "₹102"]],
      ["nissin-geki-truffcarbo-in", "🇮🇳 인도", ["585", "2,404", "₹102"]],
      ["luckyme-pancit-canton-original-barbecue", "🇵🇭 필리핀", ["324", "₱16"]],
      ["luckyme-pancit-canton-extra-hot-chili-cheese", "🇵🇭 필리핀", ["₱16"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v46 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v46 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: 새 UI 8키·이름 12종·브랜드 미성 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["p100Title", "p100Kcal", "p100Na", "p100Avg", "p100Low", "p100High", "p100Same", "p100Note"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v46 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v46 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v46 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v46 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v46 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v46 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    need(br["미성"], "v46 brand translation missing: 미성");
    for (var l3 = 0; l3 < langs.length; l3++) need(br["미성"][langs[l3]] && !/[\uac00-\ud7a3]/.test(br["미성"][langs[l3]]), "v46 brand lang missing: " + langs[l3]);
  });

  step("v46Per100", function () {
    /* v46: 상세 시트 100g당 비교 지표 — 도감 평균과 비교, 7개국어 (v49 갱신: 398kcal·1,544mg·461종) */
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-open="nissin-mao-daimaou-miso"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf('id="per100"') >= 0, "per100 block missing");
    need(html.indexOf('data-p100="kcal"') >= 0 && html.indexOf('data-p100="na"') >= 0, "per100 rows missing");
    var kcBox = /<div class="d-p100-item" data-p100="kcal">[\s\S]*?<\/div>/.exec(html);
    var naBox = /<div class="d-p100-item" data-p100="na">[\s\S]*?<\/div>/.exec(html);
    need(kcBox && kcBox[0].indexOf("355") >= 0 && kcBox[0].indexOf("398") >= 0 && kcBox[0].indexOf("11%") >= 0, "per100 kcal row: " + (kcBox ? kcBox[0] : ""));
    need(naBox && naBox[0].indexOf("2,063") >= 0 && naBox[0].indexOf("1,613") >= 0 && naBox[0].indexOf("28%") >= 0, "per100 na row: " + (naBox ? naBox[0] : ""));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-cupnoodles-spicy-birria-beef-us"]'));
    var us = String(q("#sheetInner").innerHTML);
    need(us.indexOf('data-p100="kcal"') >= 0 && us.indexOf("453") >= 0 && us.indexOf("1,891") >= 0, "per100 US row missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="cu-miseong-haejang-pollock"]'));
    need(String(q("#sheetInner").innerHTML).indexOf('id="per100"') < 0, "per100 should be empty when weight/kcal unknown");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="luckyme-pancit-canton-extra-hot-chili-cheese"]'));
    need(String(q("#sheetInner").innerHTML).indexOf('id="per100"') < 0, "per100 should be empty for chili cheese");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    var pLang = {ja: ["100gあたり比較", "平均より"], zh: ["每100克对比", "比平均"], th: ["เปรียบเทียบต่อ 100 กรัม", "ต่ำกว่าค่าเฉลี่ย"], vi: ["So sánh mỗi 100 g", "Thấp hơn trung bình"], es: ["Por 100 g", "por debajo de la media"]};
    for (var code in pLang) {
      if (!pLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="nissin-mao-daimaou-miso"]'));
      var box = String(q("#sheetInner").innerHTML);
      var p100 = /<div class="d-p100" id="per100">[\s\S]*?d-p100-note">[\s\S]*?<\/span><\/div>/.exec(box);
      var seg = p100 ? p100[0].replace(/<[^>]+>/g, " ") : "";
      need(seg.indexOf(pLang[code][0]) >= 0 && seg.indexOf(pLang[code][1]) >= 0, code + " per100 label missing: " + seg.slice(0, 80));
      need(!/[\uac00-\ud7a3]/.test(seg), code + " per100 Korean leak: " + (seg.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  step("v47Items", function () {
    /* v47: 신규 12종(국내 2 + 일본 4 + 해외 6) · 총 627종(+승인 1=628) · 해외 통화별 가격 표시 */
    var ids = ["nongshim-kaguri-bag", "ottogi-snackmyeon-bigcup", "acecook-wakame-ramen-goma-shoyu", "sanyo-cupstar-miso",
      "nissin-donbei-tempura-soba-east", "sanyo-cupstar-curry-udon", "nissin-cupnoodles-protein-hot-spicy-chicken-us",
      "nissin-cupnoodles-vampire-noodles-us", "indomie-goreng-cabe-ijo", "maggi-korean-bbq-chicken-in",
      "mama-cup-creamy-tom-yum-kung", "unipresident-laiyike-shrimp-fishcake"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v47 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v47 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v47 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 143, "v47 JP rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="US"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 36, "v47 US rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="TW"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 23, "v47 TW rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="TH"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 24, "v47 TH rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="ID"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 20, "v47 ID rows");
    document.dispatch("click", q("#filterReset"));
    /* 국내 2종 */
    var krChecks = [
      ["nongshim-kaguri-bag", ["1,245", "530", "1,600", "2022.02.25"]],
      ["ottogi-snackmyeon-bigcup", ["1,380", "390", "1,750", "2013.05"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v47 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("편의점 기준가") >= 0, "v47 KR price label missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 4종 */
    var jpChecks = [
      ["acecook-wakame-ramen-goma-shoyu", ["329", "2,279", "255엔"]],
      ["sanyo-cupstar-miso", ["371", "1,847", "236엔"]],
      ["nissin-donbei-tempura-soba-east", ["491", "2,083", "248엔"]],
      ["sanyo-cupstar-curry-udon", ["362", "1,769", "236엔"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v47 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v47 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf("현지 통화 기준") >= 0, "v47 JP local currency label missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 6종 */
    var ovChecks = [
      ["nissin-cupnoodles-protein-hot-spicy-chicken-us", "🇺🇸 미국", ["320", "1,520", "$1.33"]],
      ["nissin-cupnoodles-vampire-noodles-us", "🇺🇸 미국", ["360", "960", "$1.18"]],
      ["indomie-goreng-cabe-ijo", "🇮🇩 인도네시아", ["410", "830", "Rp 3,560"]],
      ["maggi-korean-bbq-chicken-in", "🇮🇳 인도", ["302", "773", "₹57"]],
      ["mama-cup-creamy-tom-yum-kung", "🇹🇭 태국", ["270", "1,800", "฿14"]],
      ["unipresident-laiyike-shrimp-fishcake", "🇹🇼 대만", ["292", "1,419", "NT$25"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v47 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v47 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("미공개") < 0 && ho.indexOf("현지 통화 기준") >= 0, "v47 overseas local price missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* v47 통화 표시: 기존 일본 엔화 숫자 항목이 '248원'이 아니라 '248엔'으로 보인다 */
    document.dispatch("click", q('[data-open="sanyo-kuzefuku-wafu-curry-udon"]'));
    var hy = String(q("#sheetInner").innerHTML);
    need(hy.indexOf("248엔") >= 0, "v47 old JP item yen text missing");
    need(hy.indexOf("248원") < 0, "v47 old JP item still shown in won");
    need(hy.indexOf("현지 통화 기준") >= 0, "v47 old JP local currency label missing");
    need(hy.indexOf("priceLocalNote") < 0 && hy.indexOf("현지 통화로 표시") >= 0, "v47 local currency note missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 일본 엔화 항목 카드에는 원화 최저가가 붙지 않고, 가격대 필터에도 들어가지 않는다 */
    var jpCard = String(q('[data-open="sanyo-kuzefuku-wafu-curry-udon"]').innerHTML);
    need(jpCard.indexOf("card-price") < 0 && jpCard.indexOf("248원") < 0, "v47 JP card still shows won price");
    /* 한국에서 원화로 파는 수입 라면은 원화 그대로 */
    document.dispatch("click", q('[data-open="indomie-migoreng"]'));
    var hi = String(q("#sheetInner").innerHTML);
    need(hi.indexOf("696원") >= 0 && hi.indexOf("Rp") < 0, "v47 KR-sold import price should stay in won");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 가격대 필터: 저가(1,000원 이하)에 엔화 항목이 섞이지 않는다 */
    document.dispatch("click", q('[data-pband="low"]'));
    var lowHtml = String(q("#grid").innerHTML);
    need(lowHtml.indexOf('data-open="sanyo-kuzefuku-wafu-curry-udon"') < 0, "v47 yen item leaked into low price band");
    need(lowHtml.indexOf('data-open="indomie-migoreng"') >= 0, "v47 KR-sold Indomie lost from low band");
    var lowN = lowHtml.split("data-open=").length - 1;
    need(lowN === 98, "v47 low band rows " + lowN);
    document.dispatch("click", q('[data-pband="all"]'));
    /* 사전: 새 UI 2키·이름 12종 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["priceLocal", "priceLocalNote"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v47 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v47 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v47 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v47 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v47 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v47 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
  });

  step("v47Per100", function () {
    /* v47: 100g당 비교 지표에 신규 12종 반영 (v49 갱신: 461종, 평균 398kcal·1,544mg) */
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-open="nongshim-kaguri-bag"]'));
    var html = String(q("#sheetInner").innerHTML);
    need(html.indexOf('id="per100"') >= 0, "v47 per100 missing kaguri");
    need(html.indexOf("424") >= 0 && html.indexOf("1,280") >= 0 && html.indexOf("398") >= 0 && html.indexOf("1,613") >= 0 && html.indexOf("607종") >= 0, "v47 per100 values kaguri");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-cupnoodles-vampire-noodles-us"]'));
    var us = String(q("#sheetInner").innerHTML);
    need(us.indexOf('data-p100="na"') >= 0 && us.indexOf("462") >= 0 && us.indexOf("1,231") >= 0, "v47 per100 vampire");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="maggi-korean-bbq-chicken-in"]'));
    var mg = String(q("#sheetInner").innerHTML);
    need(mg.indexOf('id="per100"') >= 0 && mg.indexOf("336") >= 0 && mg.indexOf("859") >= 0, "v47 per100 maggi");
    need(mg.indexOf("₹57") >= 0 && mg.indexOf("₹57") >= 0 && mg.indexOf("57원") < 0, "v47 maggi local price missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 6개 언어: v47 신규 항목 설명·이름 번역 확인(설명 본문에 한국어 원문 누출 0) */
    var mlang = {zh: "Indomie 炒面 青辣椒味", ja: "インドミー ミーゴレン カベ・イジョ", th: "อินโดมี กอเรง", vi: "Indomie Mi Goreng Cabe Ijo", es: "Indomie Mi Goreng Cabe Ijo"};
    for (var code in mlang) {
      if (!mlang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="indomie-goreng-cabe-ijo"]'));
      var box = String(q("#sheetInner").innerHTML);
      need(box.indexOf(mlang[code]) >= 0, code + " v47 translated name missing");
      var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
      need(dseg && dseg[1].length > 10, code + " v47 desc block missing");
      need(dseg[1].indexOf("인도네시아 인도미") < 0 && !/[\uac00-\ud7a3]/.test(dseg[1]), code + " v47 desc Korean leak: " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v48Items", function () {
    /* v48: 신규 12종(국내 2 + 일본 5 + 해외 5) · 총 639종(+승인 1=640) · 100g당 지표 정렬 */
    var ids = ["nobrand-oldestaco-birria-ramen", "samyang-bigcup-jjajjaroni",
      "myojo-charumera-shotens-taidashi-shoyu", "nissin-donbei-kitsune-soba",
      "acecook-hachiya-asahikawa-shoyu-oomori", "nissin-u-f-o-black-garimayo-ikasu",
      "nissin-black-donbei-seabura-shoyu-udon",
      "maruchan-instant-lunch-flamin-hot-chicken-us", "nissin-cupnoodles-kansas-city-bbq-us",
      "maruchan-saucy-noods-spicy-creamy-chicken-us", "mama-ok-rose-high-protein-th", "mama-dried-squid-soup-th"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v48 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v48 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v48 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 650, "v48 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 143, "v48 JP rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="US"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 36, "v48 US rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="TH"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 24, "v48 TH rows");
    document.dispatch("click", q("#filterReset"));
    /* 국내 2종 */
    var krChecks = [
      ["nobrand-oldestaco-birria-ramen", ["2,980", "425", "2,450", "2026.06"]],
      ["samyang-bigcup-jjajjaroni", ["1,400", "455", "1,030"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v48 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("편의점 기준가") >= 0, "v48 KR price label missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    document.dispatch("click", q('[data-open="nobrand-oldestaco-birria-ramen"]'));
    var hb = String(q("#sheetInner").innerHTML);
    need(hb.indexOf('id="per100"') >= 0 && hb.indexOf("188") >= 0 && hb.indexOf("1,084") >= 0, "v48 birria per100 missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 일본 5종 */
    var jpChecks = [
      ["myojo-charumera-shotens-taidashi-shoyu", ["291", "1,493", "252엔"]],
      ["nissin-donbei-kitsune-soba", ["367", "2,044", "248엔"]],
      ["acecook-hachiya-asahikawa-shoyu-oomori", ["461", "2,987", "266엔"]],
      ["nissin-u-f-o-black-garimayo-ikasu", ["445", "1,493", "248엔"]],
      ["nissin-black-donbei-seabura-shoyu-udon", ["377", "1,847", "248엔"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v48 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v48 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf("현지 통화 기준") >= 0, "v48 JP local currency label missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["maruchan-instant-lunch-flamin-hot-chicken-us", "🇺🇸 미국", ["280", "1,330", "$0.78"]],
      ["nissin-cupnoodles-kansas-city-bbq-us", "🇺🇸 미국", ["380", "1,280", "$1.18"]],
      ["maruchan-saucy-noods-spicy-creamy-chicken-us", "🇺🇸 미국", ["410", "1,290", "$1.29"]],
      ["mama-ok-rose-high-protein-th", "🇹🇭 태국", ["17", "฿25"]],
      ["mama-dried-squid-soup-th", "🇹🇭 태국", ["60g", "฿7"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v48 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v48 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("미공개") < 0 && ho.indexOf("현지 통화 기준") >= 0, "v48 overseas local price missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 열량·나트륨 미공개인 마마 2종은 100g당 지표를 띄우지 않는다 */
    document.dispatch("click", q('[data-open="mama-ok-rose-high-protein-th"]'));
    need(String(q("#sheetInner").innerHTML).indexOf('id="per100"') < 0, "v48 mama ok per100 should be empty");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="mama-dried-squid-soup-th"]'));
    need(String(q("#sheetInner").innerHTML).indexOf('id="per100"') < 0, "v48 mama squid per100 should be empty");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 사전: 새 UI 2키·이름 12종 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["sortP100Kcal", "sortP100Na"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v48 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v48 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v48 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v48 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v48 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v48 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 신규 항목 이름·설명 번역 확인(한국어 원문 누출 0) */
    var mlang = {zh: "比尔里亚拉面", ja: "ビリアラーメン", th: "บีเรียราเมน", vi: "Mì Birria No Brand", es: "Ramen Birria No Brand"};
    for (var code in mlang) {
      if (!mlang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="nobrand-oldestaco-birria-ramen"]'));
      var box = String(q("#sheetInner").innerHTML);
      need(box.indexOf(mlang[code]) >= 0, code + " v48 translated name missing");
      var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
      need(dseg && dseg[1].length > 10, code + " v48 desc block missing");
      need(dseg[1].indexOf("올디스타코") < 0 && !/[\uac00-\ud7a3]/.test(dseg[1]), code + " v48 desc Korean leak: " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v48Sort", function () {
    /* v48: 100g당 칼로리·나트륨 낮은 순 정렬 — 카드에 100g당 수치 칩, 미확인 항목은 뒤로 */
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var sel = q("#sortSel");
    var opts = String(sel.innerHTML);
    need(opts.indexOf("100g당 칼로리 낮은 순") >= 0, "p100 kcal sort label missing");
    need(opts.indexOf("100g당 나트륨 낮은 순") >= 0, "p100 na sort label missing");
    need((opts.match(/<option /g) || []).length === 10, "sort option count " + (opts.match(/<option /g) || []).length);
    sel.value = "p100kcal";
    document.dispatch("change", sel);
    var g1 = String(q("#grid").innerHTML);
    var first1 = /data-open="([^"]+)"/.exec(g1);
    need(first1 && first1[1] === "ottogi-chik-naengmyeon", "p100kcal first item " + (first1 && first1[1]));
    var flagN = g1.split("p100-flag").length - 1;
    need(flagN >= 457, "p100kcal card flags " + flagN);
    need(g1.indexOf("106 kcal / 100 g") < 0 && g1.indexOf("100g당") >= 0 && g1.indexOf(">106</b>kcal") >= 0 && g1.indexOf("-73%") >= 0, "p100kcal chip text missing (v59)");
    var mamaCard = /<div class="card[^"]*" role="button" tabindex="0" data-open="mama-ok-rose-high-protein-th"[\s\S]*?<\/div>/.exec(g1);
    need(mamaCard && mamaCard[0].indexOf("p100-flag") < 0, "p100kcal unknown item should not show flag");
    var cards1 = g1.split('data-open="').slice(1).map(function (x) { return x.split('"')[0]; });
    var lastId = cards1[cards1.length - 1];
    need(g1.indexOf("p100-flag") < g1.lastIndexOf('data-open="' + lastId + '"'), "p100kcal unknown items not last: " + lastId);
    sel.value = "p100na";
    document.dispatch("change", sel);
    var g2 = String(q("#grid").innerHTML);
    var first2 = /data-open="([^"]+)"/.exec(g2);
    need(first2 && first2[1] === "koko-curry-udon", "p100na first item " + (first2 && first2[1]));
    need(g2.indexOf("412 mg / 100 g") < 0 && g2.indexOf(">412</b>mg") >= 0 && g2.indexOf("-74%") >= 0, "p100na chip text missing (v59)");
    var flagN2 = g2.split("p100-flag").length - 1;
    need(flagN2 >= 400 && flagN2 < flagN, "p100na card flags " + flagN2);
    sel.value = "default";
    document.dispatch("change", sel);
    var g3 = String(q("#grid").innerHTML);
    var first3 = /data-open="([^"]+)"/.exec(g3);
    need(first3 && first3[1] === "shin", "p100 sort default not restored: " + (first3 && first3[1]));
    need(g3.indexOf("p100-flag") < 0, "p100-flag left after default sort");
    /* 5개 언어: 정렬 라벨 번역·한글 누출 0 */
    var ui = window.RAMEN_I18N.ui;
    var sortLang = {zh: ["每100克热量从低到高", "每100克钠含量从低到高"], ja: ["100gあたりカロリーが低い順", "100gあたりナトリウムが少ない順"], th: ["แคลอรีต่อ 100 กรัมต่ำสุด", "โซเดียมต่อ 100 กรัมต่ำสุด"], vi: ["Ít calo nhất trên 100 g", "Ít natri nhất trên 100 g"], es: ["Menos kcal por 100 g", "Menos sodio por 100 g"]};
    for (var code in sortLang) {
      if (!sortLang.hasOwnProperty(code)) continue;
      need(ui.sortP100Kcal[code] === sortLang[code][0], code + " sortP100Kcal label " + ui.sortP100Kcal[code]);
      need(ui.sortP100Na[code] === sortLang[code][1], code + " sortP100Na label " + ui.sortP100Na[code]);
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var so = String(q("#sortSel").innerHTML);
      need(so.indexOf(sortLang[code][0]) >= 0 && so.indexOf(sortLang[code][1]) >= 0, code + " sort options not translated");
      need(!/[\uac00-\ud7a3]/.test(so), code + " sort options Korean leak");
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v49Items", function () {
    /* v49: 신규 12종(국내 2 + 일본 5 + 해외 5) · 총 651종(+승인 1=652) · 2종 비교 100g당 지표 행 */
    var ids = ["ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup",
      "nissin-isekai-seafood-gohandesuyo", "nissin-isekai-curry-karamucho",
      "acecook-jut-wonton-malatang", "myojo-ippei-stamina-kimchi", "acecook-mengaumai-miso-oomori",
      "nissin-bold-tokyo-dan-dan-us", "nissin-bold-tokyo-tonkotsu-us", "nissin-bold-tokyo-spicy-miso-us",
      "nissin-sg-yokohama-tonkotsu", "nissin-th-hot-chili-carbonara"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v49 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v49 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v49 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 650, "v49 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    document.dispatch("click", q('[data-country="JP"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 143, "v49 JP rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="US"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 36, "v49 US rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="TH"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 24, "v49 TH rows");
    document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-country="SG"]'));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 4, "v49 SG rows");
    document.dispatch("click", q("#filterReset"));
    /* 국내 2종 — 오뚜기 참깨라면 크리스마스 에디션 용기/컵 */
    var krChecks = [
      ["ottogi-sesame-christmas-bowl", ["1,580", "515", "1,580", "110g", "2026.11"], ["468", "1,436"]],
      ["ottogi-sesame-christmas-cup", ["1,280", "285", "1,310", "65g", "2026.11"], ["438", "2,015"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v49 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("편의점 기준가") >= 0, "v49 KR price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v49 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["nissin-isekai-seafood-gohandesuyo", ["327", "1,690", "259엔", "2026.11.09"], ["442", "2,284"]],
      ["nissin-isekai-curry-karamucho", ["384", "1,729", "259엔", "2026.11.09"], ["480", "2,161"]],
      ["acecook-jut-wonton-malatang", ["220", "1,454", "255엔", "2026.11.16"], ["407", "2,693"]],
      ["myojo-ippei-stamina-kimchi", ["518", "1,572", "252엔", "2026.11.16"], ["443", "1,344"]],
      ["acecook-mengaumai-miso-oomori", ["391", "2,358", "271엔", "2026.11.09"], ["412", "2,482"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v49 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v49 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v49 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["nissin-bold-tokyo-dan-dan-us", "🇺🇸 미국", ["560", "2,030", "$1.6", "130g", "2026.07"], ["431", "1,562"]],
      ["nissin-bold-tokyo-tonkotsu-us", "🇺🇸 미국", ["580", "2,160", "$1.6", "130g"], ["446", "1,662"]],
      ["nissin-bold-tokyo-spicy-miso-us", "🇺🇸 미국", ["550", "2,270", "$1.6", "130g"], ["423", "1,746"]],
      ["nissin-sg-yokohama-tonkotsu", "🇸🇬 싱가포르", ["320", "1,510", "S$1.49", "71g", "2026.06.01"], ["451", "2,127"]],
      ["nissin-th-hot-chili-carbonara", "🇹🇭 태국", ["270", "920", "฿10", "60g", "2026.02.10"], ["450", "1,533"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v49 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v49 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0 && ho.indexOf("미공개") < 0, "v49 overseas local price missing " + ovChecks[i][0]);
      need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v49 overseas per100 missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v49 UI 2키(+cmpWinHint 갱신) · 이름 12종, 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["cmpRowP100Kcal", "cmpRowP100Na"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v49 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v49 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v49 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < langs.length; i++) {
      var hv = ui.cmpWinHint[langs[i]] || "";
      need(hv.indexOf("100") >= 0, "v49 cmpWinHint not updated for " + langs[i]);
      need(!/[\uac00-\ud7a3]/.test(hv), "v49 cmpWinHint Korean leak: " + langs[i]);
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v49 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v49 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v49 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 대표 신규 5종 설명 번역 확인(한국어 원문 누출 0) */
    var descIds = ["ottogi-sesame-christmas-bowl", "nissin-isekai-seafood-gohandesuyo", "acecook-jut-wonton-malatang",
      "nissin-bold-tokyo-dan-dan-us", "nissin-sg-yokohama-tonkotsu", "nissin-th-hot-chili-carbonara"];
    var mlang = {zh: "不倒翁", ja: "オットギ", th: "ออตโตกิ", vi: "Ottogi", es: "Ottogi"};
    for (var code in mlang) {
      if (!mlang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v49 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v49 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v49 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        var dnm = /<span class="d-alt">([\s\S]*?)<\/span>/.exec(box);
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v49Compare", function () {
    /* v49: 2종 비교 선반에 신규 2종 담기·빼기. 모달의 100g당 지표 행은 DOM 셰임이
       동적 모달을 따라가지 못해 실제 브라우저(tests/v49_smoke.py)에서 확인한다. */
    document.dispatch("click", q('[data-lang="ko"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var i;
    /* 앞선 compare 스텝이 담아 둔 항목 포함, 담겨 있는 카드는 눌러서 비운다 */
    var pre = ["shin", "jin-spicy", "ottogi-sesame-christmas-bowl", "ottogi-sesame-christmas-cup"];
    for (i = 0; i < pre.length; i++) {
      var pb = q('[data-cmp="' + pre[i] + '"]');
      if (pb && String(pb.className).indexOf(" on") >= 0) document.dispatch("click", pb);
    }
    var a = q('[data-cmp="ottogi-sesame-christmas-bowl"]');
    var b = q('[data-cmp="ottogi-sesame-christmas-cup"]');
    need(a && b, "v49 compare buttons missing");
    document.dispatch("click", a);
    document.dispatch("click", b);
    var tray = null, kids = (document.body && document.body.children) || [];
    for (i = 0; i < kids.length; i++) if (String(kids[i].className).indexOf("cmp-tray") >= 0) tray = kids[i];
    need(tray && String(tray.className).indexOf("show") >= 0, "v49 compare tray not shown");
    var html = String(tray.innerHTML);
    need(html.indexOf("2/2") >= 0, "v49 compare count wrong");
    need(html.indexOf("data-cmpopen") >= 0 && html.indexOf("disabled") < 0, "v49 compare open disabled");
    need(html.indexOf("참깨라면") >= 0, "v49 compare chip name missing");
    /* 다시 눌러 빼면 선반이 닫힌다 */
    document.dispatch("click", q('[data-cmp="ottogi-sesame-christmas-bowl"]'));
    document.dispatch("click", q('[data-cmp="ottogi-sesame-christmas-cup"]'));
    var tray2 = null;
    kids = (document.body && document.body.children) || [];
    for (i = 0; i < kids.length; i++) if (String(kids[i].className).indexOf("cmp-tray") >= 0) tray2 = kids[i];
    need(tray2 && String(tray2.className).indexOf("show") < 0, "v49 compare tray not cleared");
  });


  step("v50Items", function () {
    /* v50: 신규 12종(국내 2 + 일본 5 + 해외 5) · 총 663종(+승인 1=664) · 분포 배지 650종 돌파 · 신규 제조사 1곳(대만주×구아이) */
    var ids = ["ottogi-cupnoodle-tomyum-rice-noodle", "cu-heyroo-ramyeon-deuktem",
      "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", "myojo-wakashachiya-koku-uma-curry-udon",
      "acecook-konshin-ippin-tokusei-wantan-miso-oomori", "maruchan-qtta-kankoku-rose-cream",
      "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka",
      "nongshim-kpdh-shin-ramyun-zoey-us", "nongshim-kpdh-zoey-burger-hero-us",
      "cj-ohya-mi-goreng-creamy-pedas-id", "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id",
      "taiwan-ttl-guai-five-spice-teppan-dry-noodle"];
    var i;
    document.dispatch("click", q('[data-lang="ko"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v50 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v50 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v50 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v50 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 2종 — 오뚜기 컵누들 똠얌꿍 쌀국수, CU 헤이루 라면득템 */
    var krChecks = [
      ["ottogi-cupnoodle-tomyum-rice-noodle", ["1,580", "145", "750", "44g"], ["330", "1,705"]],
      ["cu-heyroo-ramyeon-deuktem", ["480", "465", "1,850", "110g", "2021.04.22"], ["423", "1,682"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v50 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("편의점 기준가") >= 0, "v50 KR price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v50 KR per100 missing " + krChecks[i][0]);
      need(hk.indexOf("398") >= 0 && hk.indexOf("1,613") >= 0 && hk.indexOf("607종") >= 0, "v50 KR per100 avg missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 (2027-01 신제품) */
    var jpChecks = [
      ["nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", ["348엔", "735", "2,397", "166g", "2027.01.04"], ["443", "1,444"]],
      ["myojo-wakashachiya-koku-uma-curry-udon", ["358엔", "117g", "2027.01.11"], null],
      ["acecook-konshin-ippin-tokusei-wantan-miso-oomori", ["308엔", "2027.01.18"], null],
      ["maruchan-qtta-kankoku-rose-cream", ["236엔", "77g", "2027.01.11"], null],
      ["maruchan-shinjun-ya-honjo-kinjiki-tori-chuka", ["298엔", "109g", "2027.01.04"], null]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v50 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v50 JP badge/local price missing " + jpChecks[i][0]);
      if (jpChecks[i][2]) need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v50 JP per100 missing " + jpChecks[i][0]);
      else need(hj.indexOf('id="per100"') < 0, "v50 JP per100 should be absent " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["nongshim-kpdh-shin-ramyun-zoey-us", "🇺🇸 미국", ["$1.68", "300", "1,200", "75g"], ["400", "1,600"]],
      ["nongshim-kpdh-zoey-burger-hero-us", "🇺🇸 미국", ["$3.49", "1,530", "95g"], null],
      ["cj-ohya-mi-goreng-creamy-pedas-id", "🇮🇩 인도네시아", ["Rp 5,700", "75g", "2026.12"], null],
      ["cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id", "🇮🇩 인도네시아", ["Rp 4,800", "67g"], null],
      ["taiwan-ttl-guai-five-spice-teppan-dry-noodle", "🇹🇼 대만", ["NT$49", "2026.11"], null]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v50 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v50 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v50 overseas local price missing " + ovChecks[i][0]);
      if (ovChecks[i][3]) need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v50 overseas per100 missing " + ovChecks[i][0]);
      else need(ho.indexOf('id="per100"') < 0, "v50 overseas per100 should be absent " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v50 UI 4키 · 신규 이름 12종 · 신규 제조사 1곳 · distBadge 650, 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["pkP100KcalLow", "pkP100NaLow", "pkP100Tip", "pkP100NaTip"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v50 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v50 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v50 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    need(br["대만주×구아이"], "v50 brand missing: 대만주×구아이");
    for (i = 0; i < langs.length; i++) {
      need(br["대만주×구아이"][langs[i]] && !/[\uac00-\ud7a3]/.test(br["대만주×구아이"][langs[i]]), "v50 brand lang missing/leak: " + langs[i]);
    }
    var db = ui.distBadge;
    for (i = 0; i < langs.length; i++) {
      need((db[langs[i]] || "").indexOf("800") >= 0 && !/[\uac00-\ud7a3]/.test(db[langs[i]]), "v50 distBadge 800 missing: " + langs[i]);
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v50 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v50 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v50 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 신규 상세 이름·설명 한글 누출 0 */
    var descIds = ["ottogi-cupnoodle-tomyum-rice-noodle", "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu",
      "nongshim-kpdh-shin-ramyun-zoey-us", "cj-ohya-mi-goreng-creamy-pedas-id", "taiwan-ttl-guai-five-spice-teppan-dry-noodle"];
    for (var di = 0; di < langs.length; di++) {
      var code = langs[di];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v50 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v50 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v50 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v50Picker", function () {
    /* v50: '오늘 뭐 먹지?' 100g당 저칼로리(350kcal 이하)·저나트륨(1,200mg 이하) 토글 */
    document.dispatch("click", q('[data-lang="ko"]'));
    function poolTxt() {
      var h = String(q("#picker").innerHTML);
      var m = /class="pk-pool">([^<]*)</.exec(h);
      return m ? m[1] : "";
    }
    var base = poolTxt();
    need(base.length > 0, "v50 picker pool missing");
    var kt = q('[data-pktoggle="p100kcal"]');
    var nt = q('[data-pktoggle="p100na"]');
    need(kt && nt, "v50 picker p100 toggles missing");
    need(String(q("#picker").innerHTML).indexOf("100g당 저칼로리") >= 0 && String(q("#picker").innerHTML).indexOf("100g당 저나트륨") >= 0, "v50 picker toggle labels missing");
    document.dispatch("click", kt);
    var kPool = poolTxt();
    need(kPool.indexOf("111") >= 0, "v50 p100kcal pool " + kPool);
    need(q('[data-pktoggle="p100kcal"]').getAttribute("aria-pressed") === "true", "v50 p100kcal not pressed");
    document.dispatch("click", nt);
    var bothPool = poolTxt();
    need(bothPool.indexOf("57") >= 0, "v50 p100 both pool " + bothPool);
    need(q('[data-pktoggle="p100na"]').getAttribute("aria-pressed") === "true", "v50 p100na not pressed");
    /* 뽑기: 100g당 토글이 켜져 있으면 결과 카드에 100g당 수치가 붙는다 */
    document.dispatch("click", q("#pkRoll"));
    var res = String(q("#picker").innerHTML);
    need(res.indexOf("kcal / 100 g") >= 0, "v50 pick result p100 tag missing: " + res.slice(0, 200));
    need(res.indexOf("mg / 100 g") >= 0, "v50 pick result p100 na tag missing");
    document.dispatch("click", q('[data-pktoggle="p100kcal"]'));
    var onlyNa = poolTxt();
    need(onlyNa.indexOf("156") >= 0, "v50 p100na pool " + onlyNa);
    document.dispatch("click", q('[data-pktoggle="p100na"]'));
    need(poolTxt() === base, "v50 picker toggles did not restore pool: " + poolTxt() + " vs " + base);
    need(String(q("#picker").innerHTML).indexOf("kcal / 100 g") < 0, "v50 pick result p100 tag left after toggle off");
  });


  step("v51Items", function () {
    /* v51: 신규 13종(국내 3 + 일본 5 + 해외 5) · 총 676종(+승인 1=677) · 신규 800x800 로컬 포스터 (v52 갱신: 689종·+승인=690) */
    var ids = ["ottogi-deep-carbonara-jin-jjamppong", "samyang-maepteng-cool-spicy-bibim-kimchi",
      "ottogi-jin-ramen-slightly-spicy-big-cup",
      "acecook-otoriyose-nippon-hanasaki-crab-shoyu", "acecook-otoriyose-nippon-ise-ebi-miso",
      "acecook-otoriyose-nippon-oma-tuna-shio", "acecook-supercup-1-5-shibire-tantanmen",
      "myojo-ippei-chan-omori-kohaku-mayo",
      "nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "nissin-cup-noodles-wings-garlic-parmesan-us",
      "mie-sedaap-cup-goreng-pedas-dinamit-id", "cj-ohya-mi-kuah-ayam-bawang-id",
      "haohao-premium-mi-tron-sa-te-tom-tac-vn"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v51 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v51 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v51 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 663, "v51 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["VN", 9]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v51 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["ottogi-deep-carbonara-jin-jjamppong", ["2,000", "505", "1,460", "110g", "2026.10.14"], ["459", "1,327"]],
      ["samyang-maepteng-cool-spicy-bibim-kimchi", ["1,400", "545", "1,220", "134g", "2025.03.27"], ["407", "910"]],
      ["ottogi-jin-ramen-slightly-spicy-big-cup", ["1,600", "495", "110g"], ["450"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v51 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("편의점 기준가") >= 0, "v51 KR price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0, "v51 KR per100 missing " + krChecks[i][0]);
      if (krChecks[i][2][1]) need(hk.indexOf(krChecks[i][2][1]) >= 0, "v51 KR per100 na missing " + krChecks[i][0]);
      else need(hk.indexOf('data-p100="na"') < 0, "v51 KR per100 na should be absent " + krChecks[i][0]);
      need(hk.indexOf("398") >= 0 && hk.indexOf("607종") >= 0 && (!krChecks[i][2][1] || hk.indexOf("1,613") >= 0), "v51 KR per100 avg missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["acecook-otoriyose-nippon-hanasaki-crab-shoyu", ["255엔", "268", "1,572", "63g", "2027.01.04"], ["425", "2,495"]],
      ["acecook-otoriyose-nippon-ise-ebi-miso", ["255엔", "268", "1,572", "63g", "2027.01.04"], ["425", "2,495"]],
      ["acecook-otoriyose-nippon-oma-tuna-shio", ["255엔", "250", "2027.01.04"], null],
      ["acecook-supercup-1-5-shibire-tantanmen", ["298엔", "2027.01.11"], null],
      ["myojo-ippei-chan-omori-kohaku-mayo", ["368엔", "179g", "2026.12.28"], null]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v51 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v51 JP badge/local price missing " + jpChecks[i][0]);
      if (jpChecks[i][2]) need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v51 JP per100 missing " + jpChecks[i][0]);
      else need(hj.indexOf('id="per100"') < 0, "v51 JP per100 should be absent " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["nissin-cup-noodles-wings-spicy-buffalo-ranch-us", "🇺🇸 미국", ["$1.18", "380", "1,180", "85g", "2026.01.21"], ["447", "1,388"]],
      ["nissin-cup-noodles-wings-garlic-parmesan-us", "🇺🇸 미국", ["$1.18", "380", "1,130", "85g"], ["447", "1,329"]],
      ["mie-sedaap-cup-goreng-pedas-dinamit-id", "🇮🇩 인도네시아", ["Rp 5,700", "83g", "2026.11"], null],
      ["cj-ohya-mi-kuah-ayam-bawang-id", "🇮🇩 인도네시아", ["Rp 4,800", "68g", "2026.12"], null],
      ["haohao-premium-mi-tron-sa-te-tom-tac-vn", "🇻🇳 베트남", ["7,000₫", "87g"], null]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v51 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v51 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v51 overseas local price missing " + ovChecks[i][0]);
      if (ovChecks[i][3]) need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v51 overseas per100 missing " + ovChecks[i][0]);
      else need(ho.indexOf('id="per100"') < 0, "v51 overseas per100 should be absent " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v51 UI 4키 · 신규 이름 13종 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["statsP100Title", "statsP100Need", "statsP100Line", "statsP100Count"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v51 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v51 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v51 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v51 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v51 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v51 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 신규 상세 이름·설명 한글 누출 0 */
    var descIds = ["ottogi-deep-carbonara-jin-jjamppong", "acecook-otoriyose-nippon-hanasaki-crab-shoyu",
      "myojo-ippei-chan-omori-kohaku-mayo", "nissin-cup-noodles-wings-spicy-buffalo-ranch-us",
      "mie-sedaap-cup-goreng-pedas-dinamit-id", "haohao-premium-mi-tron-sa-te-tom-tac-vn"];
    for (var di = 0; di < langs.length; di++) {
      var code = langs[di];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v51 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v51 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v51 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v51Stats", function () {
    /* v51: 내 수집 통계 요약 모달의 100g당 평균 지표 — 도감 평균(PER100_AVG) 대비 증감, 복사 텍스트, 7개국어 */
    function stModal() {
      var kids = (document.body && document.body.children) || [];
      for (var i = 0; i < kids.length; i++) if (kids[i].id === "statsModal") return kids[i];
      return null;
    }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    /* 100g당 지표가 있는 K1을 먹어봄으로 표시 (이미 먹어봄이면 그대로) */
    document.dispatch("click", q('[data-open="ottogi-deep-carbonara-jin-jjamppong"]'));
    var eatBtn = q("#sheetInner").querySelector('[data-eat="ottogi-deep-carbonara-jin-jjamppong"]');
    need(eatBtn, "v51 eat button missing");
    var pressed = eatBtn.getAttribute("aria-pressed");
    if (pressed !== "true") document.dispatch("click", eatBtn);
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q("#collect").querySelector('[data-stats="1"]'));
    var modal = stModal();
    need(modal && modal.classList.contains("open"), "v51 stats modal not open");
    var card = String(modal.querySelector(".stats-card").innerHTML);
    need(card.indexOf('id="statsP100"') >= 0, "v51 stats p100 block missing");
    need(card.indexOf("먹어본 100g당 평균") >= 0, "v51 stats p100 title missing");
    need(card.indexOf("칼로리 / 100g") >= 0 && card.indexOf("나트륨 / 100g") >= 0, "v51 stats p100 labels missing");
    need(card.indexOf("398 kcal") >= 0 && card.indexOf("1,613 mg") >= 0, "v51 stats p100 dex average missing");
    need(card.indexOf("평균보다") >= 0 || card.indexOf("도감 평균과 같음") >= 0, "v51 stats p100 delta missing");
    need(card.indexOf("607종") >= 0 && card.indexOf("종 기준") >= 0, "v51 stats p100 count missing");
    var ta = modal.querySelector("#statsShare");
    var share = String((ta && ta.value) || "");
    need(share.indexOf("먹어본 100g당 평균") >= 0 && share.indexOf("종 기준") >= 0, "v51 stats share p100 line missing: " + share.slice(0, 260));
    need(share.indexOf("칼로리 / 100g") >= 0, "v51 stats share p100 kcal label missing");
    /* 6개 외언어: 100g당 평균 블록 한글 누출 0 · 라벨 번역 */
    var sLang = {zh: "吃过的每100克平均", ja: "食べた100gあたり平均", th: "ค่าเฉลี่ยต่อ 100 กรัมที่เคยกิน", vi: "Trung bình mỗi 100 g đã ăn", es: "Media por 100 g de lo probado"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q("#collect").querySelector('[data-stats="1"]'));
      var ms = stModal();
      var sc = String(ms.querySelector(".stats-card").innerHTML);
      need(sc.indexOf(sLang[code]) >= 0, code + " v51 stats p100 title missing");
      need(!/[\uac00-\ud7a3]/.test(sc), code + " v51 stats Korean leak");
      var sta = ms.querySelector("#statsShare");
      need(!/[\uac00-\ud7a3]/.test(String((sta && sta.value) || "")), code + " v51 stats share Korean leak");
      document.dispatch("click", ms.querySelector("[data-statsclose]"));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  step("v52Items", function () {
    /* v52: 신규 13종(국내 3 + 일본 5 + 해외 5) · 총 689종(+승인 1=690) · 신규 800x800 로컬 포스터 */
    var ids = ["hanil-gangneung-soondubu-udon", "hanil-paju-chicken-kalguksu", "ottogi-jin-ramen-slightly-spicy-small-cup",
      "yamadai-sugomen-kyoto-fushimi-sakekasu-miso", "yamadai-sugomen-chiba-takeoka-shoyu",
      "maruchan-zubaan-ninniku-uma-buta-shoyu", "maruka-peyoung-paella-yakisoba",
      "sugakiya-shioramen-shinka-ao-togarashi-shio",
      "maruchan-saucy-noods-sweet-cheese-us", "maruchan-saucy-noods-spicy-chicken-us",
      "indomie-hype-abis-nyemek-jogja-rendang-id", "mama-spicy-chicken-korean-sauce-th",
      "unipresident-ramendo-tokunou-tonkotsu-tw"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v52 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v52 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v52 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v52 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["hanil-gangneung-soondubu-udon", ["4,800", "2026.12.23", "순두부"], null],
      ["hanil-paju-chicken-kalguksu", ["4,800", "2026.12.23", "닭칼국수"], null],
      ["ottogi-jin-ramen-slightly-spicy-small-cup", ["1,300", "280", "1,220", "65g", "2026.06.03"], ["431", "1,877"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v52 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v52 KR badge/price label missing " + krChecks[i][0]);
      if (krChecks[i][2]) need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v52 KR per100 missing " + krChecks[i][0]);
      else need(hk.indexOf('id="per100"') < 0, "v52 KR per100 should be absent " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["yamadai-sugomen-kyoto-fushimi-sakekasu-miso", ["278엔", "372", "118g", "2027.01.18"], ["315", null]],
      ["yamadai-sugomen-chiba-takeoka-shoyu", ["278엔", "308", "111g", "2027.01.25"], ["277", null]],
      ["maruchan-zubaan-ninniku-uma-buta-shoyu", ["432엔", "466", "2,672", "129g", "2027.01.11"], ["361", "2,071"]],
      ["maruka-peyoung-paella-yakisoba", ["250엔", "505", "1,297", "108g", "2026.11.02"], ["468", "1,201"]],
      ["sugakiya-shioramen-shinka-ao-togarashi-shio", ["336엔", "382", "2,515", "109g", "2026.12.07"], ["350", "2,307"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v52 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v52 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0, "v52 JP per100 missing " + jpChecks[i][0]);
      if (jpChecks[i][2][1]) need(hj.indexOf(jpChecks[i][2][1]) >= 0, "v52 JP per100 na missing " + jpChecks[i][0]);
      else need(hj.indexOf('data-p100="na"') < 0, "v52 JP per100 na should be absent " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["maruchan-saucy-noods-sweet-cheese-us", "🇺🇸 미국", ["$1.99", "410", "1,000", "91.6g"], ["448", "1,092"]],
      ["maruchan-saucy-noods-spicy-chicken-us", "🇺🇸 미국", ["$1.99", "410", "1,100", "93.6g", "2026.01.15"], ["438", "1,175"]],
      ["indomie-hype-abis-nyemek-jogja-rendang-id", "🇮🇩 인도네시아", ["Rp 3,500", "390", "1,030", "84g", "2025.12.15"], ["464", "1,226"]],
      ["mama-spicy-chicken-korean-sauce-th", "🇹🇭 태국", ["฿7", "60g", "2026.06"], null],
      ["unipresident-ramendo-tokunou-tonkotsu-tw", "🇹🇼 대만", ["NT$49", "355", "1,737", "81g", "2026.02.04"], ["438", "2,144"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v52 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v52 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v52 overseas local price missing " + ovChecks[i][0]);
      if (ovChecks[i][3]) need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v52 overseas per100 missing " + ovChecks[i][0]);
      else need(ho.indexOf('id="per100"') < 0, "v52 overseas per100 should be absent " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v52 UI 7키 · 신규 이름 13종 · 새 제조사 스가키야 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = ["distP100Title", "distP100Note", "distP100All", "distP100Count", "distP100KcalLbl", "distP100NaLbl", "distP100NoNa"];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i]], "v52 ui key missing: " + keys[i]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v52 ui translation empty: " + keys[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v52 ui Korean leak: " + keys[i] + "." + langs[l]);
      }
    }
    need(br["스가키야"], "v52 brand translation missing: 스가키야");
    for (var l5 = 0; l5 < langs.length; l5++) {
      need(br["스가키야"][langs[l5]], "v52 brand lang missing: " + langs[l5]);
      need(!/[\uac00-\ud7a3]/.test(br["스가키야"][langs[l5]]), "v52 brand Korean leak: " + langs[l5]);
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v52 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v52 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v52 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 신규 상세 이름·설명 한글 누출 0 */
    var descIds = ["ottogi-jin-ramen-slightly-spicy-small-cup", "yamadai-sugomen-kyoto-fushimi-sakekasu-miso",
      "maruka-peyoung-paella-yakisoba", "sugakiya-shioramen-shinka-ao-togarashi-shio",
      "maruchan-saucy-noods-sweet-cheese-us", "indomie-hype-abis-nyemek-jogja-rendang-id",
      "unipresident-ramendo-tokunou-tonkotsu-tw"];
    for (var di = 0; di < langs.length; di++) {
      var code = langs[di];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v52 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v52 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v52 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v52DistP100", function () {
    /* v52: 도감 분포 카드 ‘국가별 100g당 평균 지표’ 토글 패널 — 국가별 집계·도감 평균 대비 ±%·국가 필터 연동·7개국어 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    /* 처음엔 닫힌 패널 */
    if (q("#distP100")) { document.dispatch("click", q('[data-distp100="1"]')); }
    var tgl = q('[data-distp100="1"]');
    need(tgl, "v52 dist p100 toggle missing");
    need(String(q("#distBody").innerHTML).indexOf("국가별 100g당 평균") >= 0, "v52 dist p100 title missing");
    need(!q("#distP100"), "v52 dist p100 should start closed");
    document.dispatch("click", q('[data-distp100="1"]'));
    var pb = String(q("#distBody").innerHTML);
    need(q("#distP100"), "v52 dist p100 panel missing");
    need(q('[data-distp100="1"]').getAttribute("aria-expanded") === "true", "v52 dist p100 toggle not expanded");
    var rows = pb.split('data-dp100row="').length - 1;
    need(rows === 13, "v52 dist p100 rows " + rows);
    need(pb.indexOf("607종") >= 0 && pb.indexOf("398") >= 0 && pb.indexOf("1,613") >= 0, "v52 dist p100 dex overall average missing");
    function rowHtml(code) {
      var re = new RegExp('<button class="dp100-row[^"]*" type="button" data-country="' + code + '"[\\s\\S]*?</button>');
      var m = re.exec(pb);
      return m ? m[0] : "";
    }
    var krRow = rowHtml("KR"), jpRow = rowHtml("JP"), idRow = rowHtml("ID"), phRow = rowHtml("PH");
    need(krRow.indexOf("371종") >= 0 && krRow.indexOf("383") >= 0 && krRow.indexOf("1,351") >= 0, "v52 KR row values missing: " + krRow.slice(0, 220));
    need(krRow.indexOf("-4%") >= 0 && krRow.indexOf("-16%") >= 0, "v52 KR row delta missing: " + krRow.slice(0, 220));
    need(jpRow.indexOf("131종") >= 0 && jpRow.indexOf("420") >= 0 && jpRow.indexOf("2,252") >= 0, "v52 JP row values missing: " + jpRow.slice(0, 220));
    need(jpRow.indexOf("+6%") >= 0 && jpRow.indexOf("+40%") >= 0, "v52 JP row delta missing");
    need(idRow.indexOf("14종") >= 0 && idRow.indexOf("448") >= 0 && idRow.indexOf("1,183") >= 0 && idRow.indexOf("+13%") >= 0 && idRow.indexOf("-27%") >= 0, "v52 ID row values/delta missing: " + idRow.slice(0, 220));
    need(phRow.indexOf("3종") >= 0 && phRow.indexOf("1,317") >= 0 && phRow.indexOf("-18%") >= 0, "v52 PH row values/delta missing: " + phRow.slice(0, 220));
    need(pb.indexOf("dp100-d up") >= 0 && pb.indexOf("dp100-d down") >= 0, "v52 delta color classes missing");
    /* 국가 행 클릭 → 그 나라 필터 적용, 패널은 열린 채 유지 */
    document.dispatch("click", q('[data-dp100row="KR"]'));
    var krRows = String(q("#grid").innerHTML).split("data-open=").length - 1;
    need(krRows === 568, "v52 dist p100 KR click rows " + krRows);
    need(q("#countryChips").querySelector('[data-country="KR"]').className.indexOf("on") >= 0, "v52 country chip not synced from p100 row");
    need(q('[data-dp100row="KR"]').getAttribute("aria-pressed") === "true" && q('[data-dp100row="KR"]').className.indexOf("on") >= 0, "v52 p100 KR row not pressed");
    need(q("#distP100") !== null, "v52 panel closed after row click");
    document.dispatch("click", q("#filterReset"));
    need(String(q("#grid").innerHTML).split("data-open=").length - 1 === 848, "v52 dist p100 reset rows");
    /* 다시 누르면 닫힘 */
    document.dispatch("click", q('[data-distp100="1"]'));
    need(!q("#distP100") && q('[data-distp100="1"]').getAttribute("aria-expanded") === "false", "v52 dist p100 toggle not closing");
    /* 7개국어: 제목·설명 번역, 한글 누출 0 (패널을 연 채로 확인) */
    var dLang = {zh: "各国每100克平均", ja: "国別100gあたり平均", th: "ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", vi: "Trung bình mỗi 100 g theo quốc gia", es: "Media por 100 g por país"};
    for (var code in dLang) {
      if (!dLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      if (!q("#distP100")) document.dispatch("click", q('[data-distp100="1"]'));
      var body = String(q("#distBody").innerHTML);
      need(body.indexOf(dLang[code]) >= 0, code + " v52 dist p100 title missing");
      need(body.split('data-dp100row="').length - 1 === 13, code + " v52 dist p100 rows " + (body.split('data-dp100row="').length - 1));
      var txt = String(q("#distBody").textContent || "");
      need(!/[\uac00-\ud7a3]/.test(txt), code + " v52 dist p100 Korean leak: " + (txt.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });


  step("v53Items", function () {
    /* v53: 신규 13종(국내 3 + 일본 5 + 해외 5) · 총 702종(+승인 1=703) · 신규 800x800 로컬 포스터 · 분포 배지 700종 돌파 */
    var ids = ["ottogi-light-cupnoodle-rose", "ottogi-light-cupnoodle-jjimdak", "hanil-jinhan-sagol-tteokkalguksu",
      "maruchan-ganbare-jukensei-iriko-udon", "maruchan-ganbare-jukensei-iriko-shoyu",
      "acecook-tatelong-wakame-bancho-ninniku-shoyu", "sanyo-hotate-biyori-hotate-chowder-noodle",
      "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio",
      "nissin-cup-noodles-texas-bbq-us", "nissin-cup-noodles-lemon-pepper-wings-us",
      "maruchan-gold-spicy-creamy-chicken-us", "unipresident-dabutie-bianjiang-mayouji-tw",
      "indomie-hype-abis-nyemek-banglahdese-kari-id"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v53 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v53 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v53 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v53 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["ottogi-light-cupnoodle-rose", ["1,680", "155", "790", "51g", "2026.05.18"], ["304", "1,549"]],
      ["ottogi-light-cupnoodle-jjimdak", ["1,680", "135", "500", "45g", "2026.05.18"], ["300", "1,111"]],
      ["hanil-jinhan-sagol-tteokkalguksu", ["4,700", "2026.12.20", "2인 500g"], null]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v53 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v53 KR badge/price label missing " + krChecks[i][0]);
      if (krChecks[i][2]) need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v53 KR per100 missing " + krChecks[i][0]);
      else need(hk.indexOf('id="per100"') < 0, "v53 KR per100 should be absent " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["maruchan-ganbare-jukensei-iriko-udon", ["248엔", "335", "1,769", "76g", "2027.01.01"], ["441", "2,328"]],
      ["maruchan-ganbare-jukensei-iriko-shoyu", ["248엔", "291", "2,004", "92g", "2027.01.01"], ["316", "2,178"]],
      ["acecook-tatelong-wakame-bancho-ninniku-shoyu", ["298엔", "373", "2,751", "97g", "2026.12.21"], ["385", "2,836"]],
      ["sanyo-hotate-biyori-hotate-chowder-noodle", ["288엔", "432", "2,201", "99g", "2026.12.01"], ["436", "2,223"]],
      ["sanyo-sapporo-ichiban-ramen-hisui-jidori-shio", ["288엔", "427", "2,240", "92g", "2026.11.03"], ["464", "2,435"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v53 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v53 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v53 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["nissin-cup-noodles-texas-bbq-us", "🇺🇸 미국", ["$1.18", "380", "1,320", "85g", "2026.06.09"], ["447", "1,553"]],
      ["nissin-cup-noodles-lemon-pepper-wings-us", "🇺🇸 미국", ["$1.18", "380", "1,230", "85g", "2026.01.21"], ["447", "1,447"]],
      ["maruchan-gold-spicy-creamy-chicken-us", "🇺🇸 미국", ["$2.40", "360", "1,720", "94.6g"], ["381", "1,818"]],
      ["unipresident-dabutie-bianjiang-mayouji-tw", "🇹🇼 대만", ["NT$89", "573", "2,077", "204g"], ["281", "1,018"]],
      ["indomie-hype-abis-nyemek-banglahdese-kari-id", "🇮🇩 인도네시아", ["Rp 3,200", "380", "1,010", "80g", "2025.06.01"], ["475", "1,263"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v53 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v53 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v53 overseas local price missing " + ovChecks[i][0]);
      need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v53 overseas per100 missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v53 UI 1키 · 신규 이름 13종 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    need(ui.p100CtryLabel, "v53 ui key missing: p100CtryLabel");
    for (var l = 0; l < langs.length; l++) {
      var tv = ui.p100CtryLabel[langs[l]];
      need(typeof tv === "string" && tv.length > 0 && tv.indexOf("{c}") >= 0, "v53 ui p100CtryLabel empty/placeholder missing: " + langs[l]);
      need(!/[\uac00-\ud7a3]/.test(tv), "v53 ui Korean leak: " + langs[l]);
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v53 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v53 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v53 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 6개 언어: 신규 상세 이름·설명 한글 누출 0 */
    var descIds = ["ottogi-light-cupnoodle-rose", "hanil-jinhan-sagol-tteokkalguksu",
      "maruchan-ganbare-jukensei-iriko-udon", "acecook-tatelong-wakame-bancho-ninniku-shoyu",
      "sanyo-hotate-biyori-hotate-chowder-noodle", "nissin-cup-noodles-texas-bbq-us",
      "unipresident-dabutie-bianjiang-mayouji-tw", "indomie-hype-abis-nyemek-banglahdese-kari-id"];
    for (var di = 0; di < langs.length; di++) {
      var code = langs[di];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v53 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v53 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v53 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v53CountryP100", function () {
    /* v53: 상세 시트 100g당 비교에 ‘같은 국가 평균 대비’ 줄 — v52 distP100List() 재사용, 나트륨 없으면 칼로리만, 도감 평균 비교는 유지 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    /* 한국: 로제 304kcal·1,549mg vs 한국 평균 386·1,351 → -21% / +15% */
    document.dispatch("click", q('[data-open="ottogi-light-cupnoodle-rose"]'));
    var hk = String(q("#sheetInner").innerHTML);
    need(hk.indexOf('id="per100"') >= 0 && hk.indexOf('id="p100Ctry"') >= 0 && hk.indexOf('data-p100ctry="KR"') >= 0, "v53 KR country row missing");
    var cbox = /<div class="d-p100-ctry"[\s\S]*?<\/div><\/div>/.exec(hk);
    var seg = cbox ? cbox[0] : "";
    need(seg.indexOf("🇰🇷 한국 평균 대비") >= 0 && seg.indexOf("383") >= 0 && seg.indexOf("kcal") >= 0 && seg.indexOf("1,351") >= 0 && seg.indexOf("mg") >= 0, "v53 KR country averages missing: " + seg.slice(0, 260));
    need(seg.indexOf('data-cp100="kcal"') >= 0 && seg.indexOf('data-cp100="na"') >= 0, "v53 KR country chips missing");
    need(seg.indexOf("-21%") >= 0 && seg.indexOf("+15%") >= 0, "v53 KR country deltas missing: " + seg.slice(0, 260));
    need(hk.indexOf("도감 평균 398") >= 0 && hk.indexOf("607종") >= 0, "v53 dex overall comparison missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 일본: 441kcal·2,328mg vs 일본 평균 425·2,219 → +4% / +5% */
    document.dispatch("click", q('[data-open="maruchan-ganbare-jukensei-iriko-udon"]'));
    var hj = String(q("#sheetInner").innerHTML);
    var jbox = /<div class="d-p100-ctry"[\s\S]*?<\/div><\/div>/.exec(hj);
    var jseg = jbox ? jbox[0] : "";
    need(jseg.indexOf("🇯🇵 일본 평균 대비") >= 0 && jseg.indexOf("420") >= 0 && jseg.indexOf("2,252") >= 0 && jseg.indexOf("+5%") >= 0 && jseg.indexOf("+3%") >= 0, "v53 JP country row values missing: " + jseg.slice(0, 260));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 미국: 447kcal·1,553mg vs 미국 평균 438·1,591 → +2% / -2% */
    document.dispatch("click", q('[data-open="nissin-cup-noodles-texas-bbq-us"]'));
    var hu = String(q("#sheetInner").innerHTML);
    var ubox = /<div class="d-p100-ctry"[\s\S]*?<\/div><\/div>/.exec(hu);
    var useg = ubox ? ubox[0] : "";
    need(useg.indexOf("🇺🇸 미국 평균 대비") >= 0 && useg.indexOf("423") >= 0 && useg.indexOf("1,549") >= 0 && useg.indexOf("+6%") >= 0 && useg.indexOf("±0%") >= 0, "v53 US country row values missing: " + useg.slice(0, 260));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 나트륨 값이 없는 제품은 칼로리만 비교 */
    document.dispatch("click", q('[data-open="yamadai-sugomen-kyoto-fushimi-sakekasu-miso"]'));
    var hn = String(q("#sheetInner").innerHTML);
    var nbox = /<div class="d-p100-ctry"[\s\S]*?<\/div><\/div>/.exec(hn);
    var nseg = nbox ? nbox[0] : "";
    need(nseg.indexOf('data-cp100="kcal"') >= 0 && nseg.indexOf("420") >= 0 && nseg.indexOf('data-cp100="na"') < 0, "v53 no-sodium country row should be kcal only: " + nseg.slice(0, 240));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 100g당 지표가 없는 제품은 국가 비교 줄도 없음 */
    document.dispatch("click", q('[data-open="hanil-jinhan-sagol-tteokkalguksu"]'));
    var hx = String(q("#sheetInner").innerHTML);
    need(hx.indexOf('id="per100"') < 0 && hx.indexOf('id="p100Ctry"') < 0, "v53 hanil should have no per100/country row");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 6개 언어: 국가 평균 줄 라벨 번역, 한글 누출 0 */
    var cLang = {zh: "平均值相比", ja: "の平均と比較", th: "เทียบค่าเฉลี่ย", vi: "So với trung bình", es: "Frente a la media de"};
    for (var code in cLang) {
      if (!cLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="ottogi-light-cupnoodle-rose"]'));
      var hb = String(q("#sheetInner").innerHTML);
      var bbox = /<div class="d-p100-ctry"[\s\S]*?<\/div><\/div>/.exec(hb);
      var bseg = bbox ? bbox[0].replace(/<[^>]+>/g, " ") : "";
      need(bseg.indexOf(cLang[code]) >= 0, code + " v53 country label missing: " + bseg.slice(0, 120));
      var pseg = /<div class="d-p100" id="per100">[\s\S]*?d-p100-note">[\s\S]*?<\/span><\/div>/.exec(hb);
      var ptxt = pseg ? pseg[0].replace(/<[^>]+>/g, " ") : "";
      need(ptxt.length > 20 && !/[\uac00-\ud7a3]/.test(ptxt), code + " v53 per100 Korean leak: " + (ptxt.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });


  step("v54Items", function () {
    /* v54: 신규 13종(국내 3 + 일본 5 + 해외 5) · 총 715종(+승인 1=729) · 신규 800x800 로컬 포스터 */
    var ids = ["mijungdang-cream-curry-napjak-dangmyeon", "ottogi-garak-saeng-udon-2p", "ottogi-kkalkkal-jjamppong-kaljebi-2p",
      "sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon", "nissin-cupnoodle-shiromiso", "nissin-donbei-benishoga-tenso",
      "maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba", "myojo-ippei-chan-kansai-okonomiyaki-yakisoba",
      "samyang-buldak-taco-us", "jif-peanut-butter-ramen-us", "jif-pad-thai-ramen-us",
      "yumyum-sooded-scramble-egg-shrimp-dry-th", "yumyum-sooded-pork-ribs-bbq-dry-th"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v54 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v54 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v54 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v54 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["mijungdang-cream-curry-napjak-dangmyeon", ["4,900", "635", "1,661", "270g", "2026.09.09"], ["235", "615"]],
      ["ottogi-garak-saeng-udon-2p", ["8,480", "440", "2,690", "341g", "2025.10.16"], ["258", "1,578"]],
      ["ottogi-kkalkkal-jjamppong-kaljebi-2p", ["9,480", "600", "2,480", "433g", "2025.12.15"], ["277", "1,145"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v54 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v54 KR badge/price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v54 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon", ["248엔", "281", "1,651", "64g", "2026.12.14"], ["439", "2,580"]],
      ["nissin-cupnoodle-shiromiso", ["248엔", "405", "2,004", "83g", "2027.01.11"], ["488", "2,414"]],
      ["nissin-donbei-benishoga-tenso", ["248엔", "87g", "2027.01.18"], null],
      ["maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba", ["248엔", "105g", "2027.01.01"], null],
      ["myojo-ippei-chan-kansai-okonomiyaki-yakisoba", ["252엔", "546", "1,690", "122g"], ["448", "1,385"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v54 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v54 JP badge/local price missing " + jpChecks[i][0]);
      if (jpChecks[i][2]) need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v54 JP per100 missing " + jpChecks[i][0]);
      else need(hj.indexOf('id="per100"') < 0, "v54 JP per100 should be absent " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["samyang-buldak-taco-us", "🇺🇸 미국", ["$1.60", "520", "1,650", "135g", "2025.09.08"], ["385", "1,222"]],
      ["jif-peanut-butter-ramen-us", "🇺🇸 미국", ["$1.97", "330", "960", "75g", "2026.03"], ["440", "1,280"]],
      ["jif-pad-thai-ramen-us", "🇺🇸 미국", ["$2.19", "330", "1,040", "75g", "2026.09"], ["440", "1,387"]],
      ["yumyum-sooded-scramble-egg-shrimp-dry-th", "🇹🇭 태국", ["฿11", "75g", "2026.12"], null],
      ["yumyum-sooded-pork-ribs-bbq-dry-th", "🇹🇭 태국", ["฿11", "75g"], null]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v54 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v54 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v54 overseas local price missing " + ovChecks[i][0]);
      if (ovChecks[i][3]) need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v54 overseas per100 missing " + ovChecks[i][0]);
      else need(ho.indexOf('id="per100"') < 0, "v54 overseas per100 should be absent " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v54 UI 3키 · 신규 이름 13종 · 새 제조사 2곳 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, bd = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    var keys = [["listSumCount", "{n}"], ["listSumAvg", null], ["listSumBase", "{n}"]];
    for (i = 0; i < keys.length; i++) {
      need(ui[keys[i][0]], "v54 ui key missing: " + keys[i][0]);
      for (var l = 0; l < langs.length; l++) {
        var tv = ui[keys[i][0]][langs[l]];
        need(typeof tv === "string" && tv.length > 0, "v54 ui " + keys[i][0] + " empty: " + langs[l]);
        if (keys[i][1]) need(tv.indexOf(keys[i][1]) >= 0, "v54 ui " + keys[i][0] + " placeholder missing: " + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(tv), "v54 ui Korean leak: " + keys[i][0] + "." + langs[l]);
      }
    }
    need(bd && bd["Jif"] && bd["윰윰"], "v54 brand translations missing");
    for (i = 0; i < langs.length; i++) {
      need(bd["Jif"][langs[i]] && bd["윰윰"][langs[i]], "v54 brand lang missing: " + langs[i]);
      need(!/[\uac00-\ud7a3]/.test(bd["Jif"][langs[i]]) && !/[\uac00-\ud7a3]/.test(bd["윰윰"][langs[i]]), "v54 brand Korean leak: " + langs[i]);
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v54 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v54 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v54 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    /* 5개 언어: 신규 13종 상세 이름·설명 한글 누출 0 */
    for (var di = 0; di < langs.length; di++) {
      var code = langs[di];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < ids.length; i++) {
        document.dispatch("click", q('[data-open="' + ids[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[ids[i]][code].replace(/&/g, "&amp;")) >= 0, code + " v54 translated name missing " + ids[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v54 desc block missing " + ids[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v54 desc Korean leak " + ids[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v54ListSummary", function () {
    /* v54: 도감 필터 결과 ‘현재 N종 · 100g당 평균 kcal/mg + 도감 평균 대비 칩 + 지표 종수’ 요약 줄 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var ls = q("#listSum");
    need(ls, "v54 listSum element missing");
    need(ls.hidden === true && String(ls.innerHTML) === "", "v54 listSum should be hidden on full list: " + String(ls.innerHTML).slice(0, 120));
    /* 국가 필터: 한국 529종(승인 1 포함) · 100g당 지표 336종 평균 384kcal·1,348mg → -4% / -13% */
    document.dispatch("click", q('[data-country="KR"]'));
    var html = String(q("#listSum").innerHTML);
    need(q("#listSum").hidden === false, "v54 listSum hidden on KR filter");
    need(html.indexOf("현재 568종") >= 0, "v54 KR listSum count: " + html.slice(0, 160));
    need(html.indexOf('data-lsum="count"') >= 0 && html.indexOf('data-lsum="kcal"') >= 0 && html.indexOf('data-lsum="na"') >= 0 && html.indexOf('data-lsum="base"') >= 0, "v54 KR listSum data attrs missing: " + html.slice(0, 220));
    need(html.indexOf("100g당 평균") >= 0 && html.indexOf("383") >= 0 && html.indexOf("kcal") >= 0 && html.indexOf("1,351") >= 0 && html.indexOf("mg") >= 0, "v54 KR listSum averages: " + html.slice(0, 280));
    need(html.indexOf("100g당 지표 371종 기준") >= 0, "v54 KR listSum base count: " + html.slice(0, 280));
    need(html.indexOf("dp100-d down") >= 0 && html.indexOf("-4%") >= 0 && html.indexOf("-16%") >= 0, "v54 KR listSum deltas: " + html.slice(0, 320));
    document.dispatch("click", q("#filterReset"));
    need(q("#listSum").hidden === true && String(q("#listSum").innerHTML) === "", "v54 listSum not hidden after reset");
    /* 맵기 필터: 아주 매움 32종(승인 1 포함) · 지표 15종 430kcal·1,469mg → +8% / -5% */
    document.dispatch("click", q('[data-heat="5"]'));
    html = String(q("#listSum").innerHTML);
    need(q("#listSum").hidden === false && html.indexOf("현재 38종") >= 0, "v54 heat5 listSum count: " + html.slice(0, 160));
    need(html.indexOf("425") >= 0 && html.indexOf("1,486") >= 0 && html.indexOf("100g당 지표 20종 기준") >= 0 && html.indexOf("+7%") >= 0 && html.indexOf("-8%") >= 0, "v54 heat5 listSum values: " + html.slice(0, 300));
    document.dispatch("click", q("#filterReset"));
    /* 검색: Jif 2종 → 440kcal·1,334mg (+11% / -14%) */
    sb = q("#q"); sb.value = "Jif"; document.dispatch("input", sb);
    html = String(q("#listSum").innerHTML);
    need(q("#listSum").hidden === false && html.indexOf("현재 3종") >= 0, "v54 Jif listSum count: " + html.slice(0, 160));
    need(html.indexOf("440") >= 0 && html.indexOf("1,334") >= 0 && html.indexOf("100g당 지표 2종 기준") >= 0 && html.indexOf("+11%") >= 0 && html.indexOf("-17%") >= 0, "v54 Jif listSum values: " + html.slice(0, 300));
    /* 100g당 데이터가 없는 검색 결과: 개수만, 수치·라벨 숨김 */
    sb.value = "한일 진한 사골 떡칼국수"; document.dispatch("input", sb);
    html = String(q("#listSum").innerHTML);
    need(q("#listSum").hidden === false && html.indexOf("현재 1종") >= 0, "v54 hanil listSum count: " + html.slice(0, 160));
    need(html.indexOf('data-lsum="kcal"') < 0 && html.indexOf('data-lsum="na"') < 0 && html.indexOf('data-lsum="base"') < 0, "v54 0 per100 listSum should hide numbers: " + html.slice(0, 220));
    need(html.indexOf("100g당 평균") < 0 && html.indexOf("kcal") < 0 && html.indexOf("mg") < 0, "v54 0 per100 listSum should hide avg label: " + html.slice(0, 220));
    sb.value = ""; document.dispatch("input", sb);
    need(q("#listSum").hidden === true && String(q("#listSum").innerHTML) === "", "v54 listSum not reset after search cleared");
    /* 5개 언어: 요약 줄 라벨 번역·한글 누출 0 */
    var sumLang = {zh: "每100克平均", ja: "100gあたり平均", th: "เฉลี่ยต่อ 100 กรัม", vi: "Trung bình mỗi 100 g", es: "Media por 100 g"};
    for (var code in sumLang) {
      if (!sumLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-country="KR"]'));
      var lh = String(q("#listSum").innerHTML);
      need(lh.indexOf(sumLang[code]) >= 0, code + " v54 listSum avg label missing: " + lh.slice(0, 220));
      need(lh.indexOf("371") >= 0 && lh.indexOf("383") >= 0 && lh.indexOf("1,351") >= 0, code + " v54 listSum numbers missing: " + lh.slice(0, 220));
      need(!/[\uac00-\ud7a3]/.test(lh), code + " v54 listSum Korean leak: " + (lh.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", q("#filterReset"));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    document.dispatch("click", q('[data-lang="ko"]'));
  });

  step("v55Items", function () {
    /* v55: 신규 13종(국내 3 + 일본 5 + 해외 5) · 총 728종(+승인 1=729) · 신규 800x800 로컬 포스터 */
    var ids = ["ottogi-jinhan-jang-kaljebi-2p", "mishi-mapssa-cup", "ottogi-cupnoodle-jjasullang",
      "famima-yasai-tantanmen", "seven-premium-rayu-niku-soba", "ikemori-kuro-kakumei-soba",
      "famima-junren-kaori-shoyu-ramen", "lawson-kitsune-udon-150",
      "kingcar-kavalan-whisky-beef-noodle-tw", "vedan-shuangxiangpao-scallion-beef-noodle-tw",
      "popmie-goreng-cabe-ijo-cup-id", "cj-ohya-mi-goreng-ayam-pedas-id",
      "weilih-supiaoxiang-coriander-radish-noodle-tw"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v55 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v55 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v55 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 676, "v55 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v55 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["ottogi-jinhan-jang-kaljebi-2p", ["8,980", "600", "2,246", "467g", "오뚜기몰"], ["257", "962"]],
      ["mishi-mapssa-cup", ["2,800", "495", "1,570", "126g", "2024.11.06"], ["393", "1,246"]],
      ["ottogi-cupnoodle-jjasullang", ["1,680", "165", "370", "41g", "2026.05.12"], ["402", "902"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v55 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v55 KR badge/price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v55 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["famima-yasai-tantanmen", ["221엔", "332", "2,319", "91g", "2026.12.08"], ["365", "2,548"]],
      ["seven-premium-rayu-niku-soba", ["168엔", "315", "1,533", "67g", "2026.12.08"], ["470", "2,288"]],
      ["ikemori-kuro-kakumei-soba", ["330엔", "312", "2,122", "107g", "2026.11.20"], ["292", "1,983"]],
      ["famima-junren-kaori-shoyu-ramen", ["267엔", "454", "2,555", "104g", "2026.11.24"], ["437", "2,457"]],
      ["lawson-kitsune-udon-150", ["179엔", "440", "1,808", "101g", "2026.11.24"], ["436", "1,790"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v55 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v55 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v55 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["kingcar-kavalan-whisky-beef-noodle-tw", "🇹🇼 대만", ["NT$99", "535", "2,298", "203g", "2026.12.10"], ["264", "1,132"]],
      ["vedan-shuangxiangpao-scallion-beef-noodle-tw", "🇹🇼 대만", ["NT$35", "2026.10.28"], null],
      ["popmie-goreng-cabe-ijo-cup-id", "🇮🇩 인도네시아", ["Rp 6,500", "75g", "2026.12"], null],
      ["cj-ohya-mi-goreng-ayam-pedas-id", "🇮🇩 인도네시아", ["Rp 5,700", "75g", "2026.12"], null],
      ["weilih-supiaoxiang-coriander-radish-noodle-tw", "🇹🇼 대만", ["80g", "2026.11.17"], null]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v55 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v55 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      if (ovChecks[i][3]) need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v55 overseas per100 missing " + ovChecks[i][0]);
      else need(ho.indexOf('id="per100"') < 0, "v55 overseas per100 should be absent " + ovChecks[i][0]);
      if (ovChecks[i][0] !== "weilih-supiaoxiang-coriander-radish-noodle-tw") need(ho.indexOf("현지 통화 기준") >= 0, "v55 overseas local price missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v55 UI 1키 · 신규 이름 13종 · 새 제조사 3곳 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, bd = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    need(ui["pkP100Badge"], "v55 ui key missing: pkP100Badge");
    for (i = 0; i < langs.length; i++) {
      var tv = ui["pkP100Badge"][langs[i]];
      need(typeof tv === "string" && tv.length > 0 && !/[\uac00-\ud7a3]/.test(tv), "v55 ui pkP100Badge bad: " + langs[i]);
    }
    var nb = ["킹카 한바오", "웨이단", "로손"];
    for (i = 0; i < nb.length; i++) {
      need(bd && bd[nb[i]], "v55 brand translation missing: " + nb[i]);
      for (var l = 0; l < langs.length; l++) {
        need(bd[nb[i]][langs[l]] && !/[\uac00-\ud7a3]/.test(bd[nb[i]][langs[l]]), "v55 brand lang bad: " + nb[i] + "." + langs[l]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v55 name translation missing: " + ids[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(nm[ids[i]][langs[l2]], "v55 name lang missing: " + ids[i] + "." + langs[l2]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l2]]), "v55 name Korean leak: " + ids[i] + "." + langs[l2]);
      }
    }
    var descIds = [ids[0], ids[1], ids[2], ids[3], ids[8], ids[9], ids[10], ids[12]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v55 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v55 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v55 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v55PickP100", function () {
    /* v55: ‘오늘 뭐 먹지?’ 뽑기 결과 카드 100g당 지표 배지 — 도감 평균(PER100_AVG 398kcal·1,581mg) 대비 ±% 칩,
       나트륨 없으면 칼로리만, PER100 없으면 배지 줄 자체를 숨김, v50 토글과 연결(강조·표시) */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="price"]'));
    var segs = document.querySelectorAll('[data-pk]');
    for (var si = 0; si < segs.length; si++) {
      if (segs[si].getAttribute("data-pkv") === "any") document.dispatch("click", segs[si]);
    }
    var tgs = ["unseen", "recent", "micro", "lowNa", "value", "light", "p100kcal", "p100na"];
    for (var ti = 0; ti < tgs.length; ti++) {
      var tb = q('[data-pktoggle="' + tgs[ti] + '"]');
      if (tb && tb.getAttribute("aria-pressed") === "true") document.dispatch("click", tb);
    }
    function pkHtml() { return String(q("#picker").innerHTML); }
    function badgeOf(h) {
      var pi = h.indexOf('id="pkP100"');
      if (pi < 0) return null;
      var st = h.lastIndexOf('<span class="pk-p100', pi);
      var en = h.indexOf('<span class="pk-desc">', pi);
      return h.slice(st, en < 0 ? h.length : en);
    }
    need(!badgeOf(pkHtml()), "v55 pick badge shown before any roll");
    var KT = 398, NT = 1613;
    function chipOf(bh, key) {
      var re = new RegExp('data-pk100="' + key + '"[^>]*><b>([\\d,]+)</b> (kcal|mg)<span class="dp100-d (up|down|same)"[^>]*>([^<]+)<');
      var m = re.exec(bh);
      if (!m) return null;
      return {v: Number(m[1].replace(/,/g, "")), unit: m[2], cls: m[3], txt: m[4]};
    }
    function deltas(v, avg) {
      var d = Math.round((v - avg) / avg * 100);
      if (d === 0) return {cls: "same", txt: "±0%"};
      return {cls: d > 0 ? "up" : "down", txt: (d > 0 ? "+" : "") + d + "%"};
    }
    var seenBoth = false, seenOnlyK = false, seenNone = false, sampleBoth = "", sampleOnly = "", sampleNone = "";
    for (var r = 0; r < 90 && !(seenBoth && seenOnlyK && seenNone); r++) {
      document.dispatch("click", q("#pkRoll"));
      var card = q("[data-pkopen]");
      need(card, "v55 picker produced no result on roll " + r);
      var pid = card.getAttribute("data-pkopen");
      var bh = badgeOf(pkHtml());
      if (!bh) {
        if (!seenNone) { seenNone = true; sampleNone = pid; }
        continue;
      }
      var kc = chipOf(bh, "kcal"), na = chipOf(bh, "na");
      need(kc && kc.unit === "kcal", "v55 kcal chip missing on " + pid + ": " + bh.slice(0, 160));
      need(bh.indexOf("100g당") >= 0, "v55 badge label missing: " + bh.slice(0, 80));
      var kd = deltas(kc.v, KT);
      need(kc.cls === kd.cls && kc.txt === kd.txt, "v55 kcal delta mismatch on " + pid + ": " + kc.txt + " vs " + kd.txt);
      need(bh.indexOf('<span class="pk-p100"') === 0, "v55 badge should not be highlighted without toggles: " + bh.slice(0, 60));
      if (na) {
        var nd = deltas(na.v, NT);
        need(na.unit === "mg" && na.cls === nd.cls && na.txt === nd.txt, "v55 na delta mismatch on " + pid + ": " + na.txt + " vs " + nd.txt);
        if (!seenBoth) { seenBoth = true; sampleBoth = pid; }
      } else {
        need(/data-pk100="na"/.test(bh) === false, "v55 na chip markup broken on " + pid);
        if (!seenOnlyK) { seenOnlyK = true; sampleOnly = pid; }
      }
    }
    need(seenBoth, "v55 no pick with kcal+na badge in 90 rolls");
    need(seenOnlyK, "v55 no pick with kcal-only badge in 90 rolls");
    need(seenNone, "v55 no pick without PER100 badge in 90 rolls");
    need(sampleBoth !== sampleNone, "v55 samples invalid");
    /* PER100 없는 항목은 상세 시트에도 per100 블록이 없다 */
    document.dispatch("click", q('[data-open="' + sampleNone + '"]'));
    need(String(q("#sheetInner").innerHTML).indexOf('id="per100"') < 0, "v55 no-badge pick unexpectedly has per100: " + sampleNone);
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* v50 토글 연결: 저칼로리 토글을 켜면 뽑기 결과 배지가 강조(hi)되고 kcal 칩에 data-pk100on */
    document.dispatch("click", q('[data-pktoggle="p100kcal"]'));
    document.dispatch("click", q("#pkRoll"));
    if (!badgeOf(pkHtml()) && q('[data-pktoggle="p100kcal"]')) document.dispatch("click", q("#pkRoll"));
    var b2 = badgeOf(pkHtml());
    need(b2, "v55 badge missing after p100kcal roll");
    need(b2.indexOf('<span class="pk-p100 hi"') === 0, "v55 badge not highlighted with p100kcal on: " + b2.slice(0, 80));
    need(/data-pk100="kcal"[^>]*data-pk100on="1"/.test(b2), "v55 kcal chip not marked with p100kcal on: " + b2.slice(0, 160));
    document.dispatch("click", q('[data-pktoggle="p100kcal"]'));
    var b3 = badgeOf(pkHtml());
    if (b3) need(b3.indexOf('<span class="pk-p100 hi"') !== 0, "v55 badge still highlighted after toggle off");
    /* 5개 언어: 배지 라벨 번역·한글 누출 0 */
    var pLang = {zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in pLang) {
      if (!pLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var lh = null;
      for (var lr = 0; lr < 30 && !lh; lr++) { document.dispatch("click", q("#pkRoll")); lh = badgeOf(pkHtml()); }
      need(lh, code + " v55 badge missing");
      need(lh.indexOf(pLang[code]) >= 0, code + " v55 badge label missing: " + lh.slice(0, 120));
      need(!/[\uac00-\ud7a3]/.test(lh), code + " v55 badge Korean leak: " + (lh.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      need(lh.indexOf('<span class="pk-p100"') === 0, code + " v55 badge highlighted without toggles");
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    document.dispatch("click", q('[data-tab="dex"]'));
  });


  step("v56Items", function () {
    /* v56: 신규 12종(국내 3 + 일본 4 + 해외 5) · 총 740종(+승인 1=741) · 신규 800x800 로컬 포스터 */
    var ids = ["cu-cheatkey-myeolchi-kalguksu", "seven-select-squid-alive-bokkeum-myeon", "gs25-teumsae-bigim-myeon",
      "seven-premium-tomita-buta-mazesoba", "seven-premium-sumire-allstars-miso",
      "seven-premium-ninniku-shoyu-mazesoba", "maruchan-tanakashoten-karaoni-tonkotsu",
      "nongshim-bowl-noodle-chipotle-shrimp-us", "nongshim-bowl-noodle-spicy-cheese-us",
      "weilih-cup-noodle-stewed-beef-tw", "vedan-suiyuan-mala-milk-hotpot-noodle-tw",
      "weilih-cup-noodle-hot-sour-shrimp-tw"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v56 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v56 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v56 poster not local: " + ids[i]);
    }
    need(grid.split('src="images/').length - 1 >= 690, "v56 local poster count too small: " + (grid.split('src="images/').length - 1));
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["ID", 20], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v56 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 3종 */
    var krChecks = [
      ["cu-cheatkey-myeolchi-kalguksu", ["2,100", "멸치", "2027.01.06", "미확인"], null],
      ["seven-select-squid-alive-bokkeum-myeon", ["1,900", "430", "1,220", "107g", "2025.10"], ["402", "1,140"]],
      ["gs25-teumsae-bigim-myeon", ["16,800", "4,085", "12,920", "942g", "2024.04.18"], ["434", "1,372"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v56 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v56 KR badge/price label missing " + krChecks[i][0]);
      if (krChecks[i][2]) need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v56 KR per100 missing " + krChecks[i][0]);
      else need(hk.indexOf('id="per100"') < 0, "v56 KR should have no per100: " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 4종 */
    var jpChecks = [
      ["seven-premium-tomita-buta-mazesoba", ["268엔", "750", "2,633", "130g", "2026.12.08"], null],
      ["seven-premium-sumire-allstars-miso", ["600엔", "523", "3,616", "163g", "2026.08.02"], ["321", "2,218"]],
      ["seven-premium-ninniku-shoyu-mazesoba", ["248엔", "750", "2,515", "163g", "2027.01.06"], ["460", "1,543"]],
      ["maruchan-tanakashoten-karaoni-tonkotsu", ["248엔", "494", "2,358", "108g", "2027.01.11"], ["457", "2,183"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v56 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v56 JP badge/local price missing " + jpChecks[i][0]);
      if (jpChecks[i][2]) need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v56 JP per100 missing " + jpChecks[i][0]);
      else need(hj.indexOf('id="per100"') < 0, "v56 JP should have no per100: " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 */
    var ovChecks = [
      ["nongshim-bowl-noodle-chipotle-shrimp-us", "🇺🇸 미국", ["$1.99", "390", "1,820", "86g", "2026.09"], ["453", "2,116"]],
      ["nongshim-bowl-noodle-spicy-cheese-us", "🇺🇸 미국", ["$1.99", "380", "1,830", "86g", "2026.09"], ["442", "2,128"]],
      ["weilih-cup-noodle-stewed-beef-tw", "🇹🇼 대만", ["NT$20", "258", "1,462", "56g"], ["461", "2,611"]],
      ["vedan-suiyuan-mala-milk-hotpot-noodle-tw", "🇹🇼 대만", ["NT$39", "517", "2,205", "108g"], ["479", "2,042"]],
      ["weilih-cup-noodle-hot-sour-shrimp-tw", "🇹🇼 대만", ["NT$20", "267", "1,579", "58g"], ["460", "2,723"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v56 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v56 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v56 overseas per100 missing " + ovChecks[i][0]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v56 overseas local price missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v56 UI 2키 · 신규 이름 12종 · 5개 언어 한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    var ukeys = ["t5P100Avg", "t5P100Base"];
    for (i = 0; i < ukeys.length; i++) {
      need(ui[ukeys[i]], "v56 ui key missing: " + ukeys[i]);
      for (var li = 0; li < langs.length; li++) {
        var tv = ui[ukeys[i]][langs[li]];
        need(typeof tv === "string" && tv.length > 0 && !/[\uac00-\ud7a3]/.test(tv), "v56 ui " + ukeys[i] + " bad: " + langs[li]);
      }
    }
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v56 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v56 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v56 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var descIds = [ids[0], ids[1], ids[2], ids[7], ids[11]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v56 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v56 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v56 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v56Top5P100", function () {
    /* v56: ‘나만의 TOP 5’ 100g당 평균 지표 요약 줄(#t5P100) —
       PER100 보유 종만 집계, PER100_AVG(398kcal·1,581mg) 대비 ±% 칩(dp100Delta),
       빈 TOP5·0종 숨김, 나트륨 없으면 칼로리만, 5개 언어 한글 누출 0 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="top5"]'));
    function p100el() { return q("#t5P100"); }
    function p100html() { return String(p100el().innerHTML); }
    function clearTop5() {
      if (q("#t5Clear") && q("#t5Clear").disabled !== true && (window.localStorage.getItem("ramenDex:v3") || "").indexOf("\"top5\":[") >= 0) document.dispatch("click", q("#t5Clear"));
      var st = JSON.parse(window.localStorage.getItem("ramenDex:v3") || "{}");
      if (st.top5 && st.top5.length) document.dispatch("click", q("#t5Clear"));
    }
    function addPick(id) {
      if (!q('[data-t5pick="' + id + '"]')) document.dispatch("click", q("#t5Add"));
      var b = q('[data-t5pick="' + id + '"]');
      need(b, "v56 t5 pick missing " + id);
      document.dispatch("click", b);
    }
    function closePicker() { if (q("#t5PickClose") && q("#t5PickClose").offsetParent !== null) document.dispatch("click", q("#t5PickClose")); }
    clearTop5();
    need(p100el(), "v56 #t5P100 element missing");
    need(p100el().hidden === true && p100html() === "", "v56 t5P100 should be hidden when TOP5 empty: " + p100html().slice(0, 120));
    /* 복합(칼로리+나트륨): 402/1,140 + 434/1,372 → 418kcal(+5%) · 1,256mg(-21%) · 2종 */
    addPick("seven-select-squid-alive-bokkeum-myeon");
    addPick("gs25-teumsae-bigim-myeon");
    closePicker();
    var h1 = p100html();
    need(p100el().hidden === false, "v56 t5P100 not shown with 2 PER100 items");
    need(h1.indexOf("TOP 5 100g당 평균") >= 0, "v56 t5P100 label missing: " + h1.slice(0, 120));
    need(/data-t5p100="kcal"><b>418<\/b>kcal<span class="dp100-d up"[^>]*>\+5%</.test(h1), "v56 t5P100 kcal chip wrong: " + h1.slice(0, 220));
    need(/data-t5p100="na"><b>1,256<\/b>mg<span class="dp100-d down"[^>]*>-22%</.test(h1), "v56 t5P100 na chip wrong: " + h1.slice(0, 260));
    need(h1.indexOf("TOP 5 중 100g당 지표 2종 기준") >= 0, "v56 t5P100 base count missing: " + h1.slice(0, 260));
    need(h1.indexOf("·") >= 0 && h1.indexOf("data-t5p100=\"sep\"") < 0, "v56 t5P100 separator missing");
    /* 칼로리만(나트륨 지표 없음): 338 + 331 → 335kcal(-16%) · 나트륨 칩·구분점 없음 */
    clearTop5();
    addPick("mishi-eolkeun-cup");
    addPick("mishi-dambak-cup");
    closePicker();
    var h2 = p100html();
    need(p100el().hidden === false, "v56 t5P100 kcal-only not shown");
    need(/data-t5p100="kcal"><b>335<\/b>kcal<span class="dp100-d down"[^>]*>-16%</.test(h2), "v56 t5P100 kcal-only chip wrong: " + h2.slice(0, 220));
    need(h2.indexOf('data-t5p100="na"') < 0, "v56 t5P100 na chip should be absent: " + h2.slice(0, 220));
    need(h2.indexOf("·") < 0, "v56 t5P100 separator should be absent: " + h2.slice(0, 220));
    need(h2.indexOf("TOP 5 중 100g당 지표 2종 기준") >= 0, "v56 t5P100 kcal-only base missing: " + h2.slice(0, 220));
    /* 0종(PER100 없음만): 숨김 */
    clearTop5();
    addPick("cu-cheatkey-myeolchi-kalguksu");
    addPick("seven-premium-tomita-buta-mazesoba");
    closePicker();
    need(p100el().hidden === true && p100html() === "", "v56 t5P100 should hide with 0 PER100 items: " + p100html().slice(0, 160));
    /* Δ=0 칩(±0%) 확인: 398kcal·1,581mg 평균과 같아지는 조합은 없으니 같은 값 항목 1종(398kcal)은 없는지 확인만 하고,
       5개 언어: 라벨 번역 + 한글 누출 0 */
    clearTop5();
    addPick("seven-select-squid-alive-bokkeum-myeon");
    addPick("gs25-teumsae-bigim-myeon");
    closePicker();
    var pLang = {zh: "TOP 5 每100克平均", ja: "TOP 5 100gあたり平均", th: "เฉลี่ยต่อ 100 กรัมของ TOP 5", vi: "Trung bình trên 100 g của TOP 5", es: "Promedio por 100 g de tu TOP 5"};
    for (var code in pLang) {
      if (!pLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var lh = p100html();
      need(p100el().hidden === false, code + " v56 t5P100 hidden after lang switch");
      need(lh.indexOf(pLang[code]) >= 0, code + " v56 t5P100 label missing: " + lh.slice(0, 120));
      need(!/[\uac00-\ud7a3]/.test(lh), code + " v56 t5P100 Korean leak: " + (lh.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      need(lh.indexOf("+5%") >= 0 && lh.indexOf("-22%") >= 0, code + " v56 t5P100 delta chips missing: " + lh.slice(0, 220));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    /* 정리: 비우고 도감 탭으로 */
    clearTop5();
    need(p100el().hidden === true, "v56 t5P100 not hidden after clear");
    document.dispatch("click", q('[data-tab="dex"]'));
  });


  step("v57Items", function () {
    /* v57: 신규 15종(국내 5 + 일본 5 + 해외 5) · 총 755종(+승인 1=770) · 800종 돌파 배지 · 신규 800×800 로컬 포스터 */
    var ids = ["harim-matnamyeon", "themishi-bibimmyeon-maepssak", "ottogi-old-rice-noodle-anchovy",
      "ottogi-old-rice-noodle-kimchi", "gs25-paldo-jumbo-dosirak",
      "sanpo-yakibuta-ramen-kotteri-tonkotsu", "myojo-chukazanmai-jukei-hanten-maratanmen",
      "sugakiya-karame-no-karame-karakara-uo", "lawson-kaisen-chige-ramen",
      "nissin-wagyumafia-ultra-raoh-seafood",
      "laoxiezhen-ginseng-chicken-noodle-tw", "masterspicy-green-pepper-clam-soup-noodle-tw",
      "jif-hot-honey-peanut-butter-noodles-us", "kraft-cheesy-ramen-spicy-us", "mama-ok-rose-high-fiber-th"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v57 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v57 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v57 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v57 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 5종 */
    var krChecks = [
      ["harim-matnamyeon", ["1,200", "480", "1,600", "112g", "2025.06"], ["429", "1,429"]],
      ["themishi-bibimmyeon-maepssak", ["2,300", "560", "1,390", "140g", "2024.07.01"], ["400", "993"]],
      ["ottogi-old-rice-noodle-anchovy", ["1,780", "315", "1,630", "92g", "2024.12"], ["342", "1,772"]],
      ["ottogi-old-rice-noodle-kimchi", ["1,780", "310", "2,050", "92g", "2024.12"], ["337", "2,228"]],
      ["gs25-paldo-jumbo-dosirak", ["8,500", "3,160", "16,270", "729g", "2023.05.31"], ["433", "2,232"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v57 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v57 KR badge/price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v57 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["sanpo-yakibuta-ramen-kotteri-tonkotsu", ["252엔", "401", "1,886", "82g", "2026.12.07"], ["489", "2,300"]],
      ["myojo-chukazanmai-jukei-hanten-maratanmen", ["328엔", "352", "2,672", "91g", "2026.10.26"], ["387", "2,936"]],
      ["sugakiya-karame-no-karame-karakara-uo", ["358엔", "495", "2,633", "138g", "2026.10.19"], ["359", "1,908"]],
      ["lawson-kaisen-chige-ramen", ["179엔", "296", "1,729", "64g", "2026.11.03"], ["463", "2,702"]],
      ["nissin-wagyumafia-ultra-raoh-seafood", ["368엔", "405", "2,162", "101g", "2026.10.19"], ["401", "2,141"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v57 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v57 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v57 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 — 열량·나트륨 미확인이라 per100 블록 없음 */
    var ovChecks = [
      ["laoxiezhen-ginseng-chicken-noodle-tw", "🇹🇼 대만", ["NT$75", "2026.12.02", "미확인"]],
      ["masterspicy-green-pepper-clam-soup-noodle-tw", "🇹🇼 대만", ["107.5g", "NT$268", "2026.12", "미확인"]],
      ["jif-hot-honey-peanut-butter-noodles-us", "🇺🇸 미국", ["$1.97", "75g", "2026.11", "미확인"]],
      ["kraft-cheesy-ramen-spicy-us", "🇺🇸 미국", ["$2.99", "90g", "2027.04", "미확인"]],
      ["mama-ok-rose-high-fiber-th", "🇹🇭 태국", ["฿25", "90g", "2026.11.06", "미확인"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v57 country badge missing " + ovChecks[i][0]);
      for (var k3 = 0; k3 < ovChecks[i][2].length; k3++) need(ho.indexOf(ovChecks[i][2][k3]) >= 0, "v57 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][k3]);
      need(ho.indexOf('id="per100"') < 0, "v57 overseas should have no per100: " + ovChecks[i][0]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v57 overseas local price missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v57 신규 이름 15종·새 제조사 4곳·distBadge 5개 언어·한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v57 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v57 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v57 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var nbrands = ["산포식품", "웨이리×노협진", "대사형 소혼면포", "크래프트"];
    for (i = 0; i < nbrands.length; i++) {
      need(br[nbrands[i]], "v57 brand translation missing: " + nbrands[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(br[nbrands[i]][langs[l2]] && !/[\uac00-\ud7a3]/.test(br[nbrands[i]][langs[l2]]), "v57 brand lang missing/leak: " + nbrands[i] + "." + langs[l2]);
      }
    }
    var db = ui.distBadge;
    var expBadge = {zh: "突破800种", ja: "800種突破", th: "เกิน 800 ชนิด", vi: "Vượt 800 loại", es: "Más de 800"};
    for (var code0 in expBadge) {
      if (!expBadge.hasOwnProperty(code0)) continue;
      need(db[code0] === expBadge[code0], "v57 distBadge " + code0 + ": " + db[code0]);
    }
    var descIds = [ids[0], ids[5], ids[10], ids[13]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v57 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v57 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v57 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v57SimP100", function () {
    /* v57: 상세 시트 ‘이 라면이 좋다면’ 추천 카드 100g당 지표 칩 —
       PER100 보유 추천 카드만 100g당 kcal·나트륨 + 도감 평균(398kcal·1,581mg) 대비 ±% 칩,
       PER100 없는 카드는 생략, 나트륨 없는 종은 칼로리만, 5개 언어 라벨·한글 누출 0 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    function simsBlock(html) {
      var i = html.indexOf('<div class="sims">');
      if (i < 0) return "";
      var j = html.indexOf("</div>", i);
      return j < 0 ? html.slice(i) : html.slice(i, j + 6);
    }
    function simCount(html) { var b = simsBlock(html); return b ? b.split('data-sim="').length - 1 : 0; }
    function simBtnHtml(html, id) {
      var b = simsBlock(html);
      if (!b) return null;
      var re = new RegExp('<button class="sim" type="button" data-sim="' + id + '">[\\s\\S]*?<\\/button>');
      var m = re.exec(b);
      return m ? m[0] : null;
    }
    /* 1) 하림 맛나면 추천: 골드 스파이시 크리미 치킨(381kcal·1,818mg) + PER100 없는 2종 */
    document.dispatch("click", q('[data-open="harim-matnamyeon"]'));
    var sheet = q("#sheetInner");
    var sh = String(sheet.innerHTML);
    need(simCount(sh) === 3, "v57 harim sims count " + simCount(sh));
    var h1 = simBtnHtml(sh, "maruchan-gold-spicy-creamy-chicken-us");
    need(h1, "v57 harim sim gold missing");
    need(/data-simp100="1"/.test(h1) && h1.indexOf("100g당") >= 0, "v57 sim chip missing: " + h1.slice(0, 220));
    need(/data-simp100="kcal"><b>381<\/b>kcal<span class="dp100-d down"[^>]*>-4%<\/span>/.test(h1), "v57 sim kcal chip wrong: " + h1.slice(0, 360));
    need(/data-simp100="na"><b>1,818<\/b>mg<span class="dp100-d up"[^>]*>\+13%<\/span>/.test(h1), "v57 sim na chip wrong: " + h1.slice(0, 420));
    need(h1.indexOf("sim-p100-sep") >= 0, "v57 sim separator missing");
    var h2 = simBtnHtml(sh, "ojingeo");
    need(h2 && h2.indexOf("sim-p100") < 0, "v57 sim chip should be omitted for no-PER100 item: " + (h2 ? h2.slice(0, 200) : "null"));
    var h2b = simBtnHtml(sh, "hangang");
    need(h2b && h2b.indexOf("sim-p100") < 0, "v57 sim chip should be omitted for no-PER100 item 2: " + (h2b ? h2b.slice(0, 200) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 2) 일도잔×노협진 인삼치킨면 추천: 다케오카(277kcal, 나트륨 없음) → 칼로리만, 간이다시 433/3,089 */
    document.dispatch("click", q('[data-open="laoxiezhen-ginseng-chicken-noodle-tw"]'));
    sheet = q("#sheetInner");
    sh = String(sheet.innerHTML);
    need(simCount(sh) === 3, "v57 ginseng sims count " + simCount(sh));
    var h3 = simBtnHtml(sh, "yamadai-sugomen-chiba-takeoka-shoyu");
    need(h3, "v57 ginseng sim takeoka missing");
    need(/data-simp100="kcal"><b>277<\/b>kcal<span class="dp100-d down"[^>]*>-30%<\/span>/.test(h3), "v57 sim kcal-only chip wrong: " + h3.slice(0, 340));
    need(h3.indexOf('data-simp100="na"') < 0 && h3.indexOf("sim-p100-sep") < 0, "v57 sim kcal-only should have no na/sep: " + h3.slice(0, 340));
    var h4 = simBtnHtml(sh, "acecook-daikichi-kanidashi-shio");
    need(h4 && /data-simp100="kcal"><b>433<\/b>kcal<span class="dp100-d up"[^>]*>\+9%<\/span>/.test(h4) && /data-simp100="na"><b>3,089<\/b>mg<span class="dp100-d up"[^>]*>\+92%<\/span>/.test(h4), "v57 sim 433/3089 chip wrong: " + (h4 ? h4.slice(0, 400) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 3) 크래프트 스파이시 추천: 첫 카드(no PER100)는 생략, 신동마 431/1,015 */
    document.dispatch("click", q('[data-open="kraft-cheesy-ramen-spicy-us"]'));
    sheet = q("#sheetInner");
    sh = String(sheet.innerHTML);
    need(simCount(sh) === 3, "v57 kraft sims count " + simCount(sh));
    var h5 = simBtnHtml(sh, "shin-toomba");
    need(h5 && h5.indexOf("sim-p100") < 0, "v57 kraft sim chip should be omitted: " + (h5 ? h5.slice(0, 200) : "null"));
    var h6 = simBtnHtml(sh, "nongshim-shin-toomba-bag");
    need(h6 && /data-simp100="kcal"><b>431<\/b>kcal<span class="dp100-d up"[^>]*>\+9%<\/span>/.test(h6) && /data-simp100="na"><b>1,015<\/b>mg<span class="dp100-d down"[^>]*>-37%<\/span>/.test(h6), "v57 sim 431/1015 chip wrong: " + (h6 ? h6.slice(0, 400) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 4) 5개 언어: 라벨 번역·수치 유지·한글 누출 0 (하림 맛나면 추천 카드) */
    var pLang = {zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in pLang) {
      if (!pLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="harim-matnamyeon"]'));
      var lsheet = q("#sheetInner");
      var lh = simsBlock(String(lsheet.innerHTML));
      need(lh.indexOf(pLang[code]) >= 0, code + " v57 sim chip label missing: " + lh.slice(0, 220));
      need(lh.indexOf('data-simp100="kcal"') >= 0 && lh.indexOf('data-simp100="na"') >= 0, code + " v57 sim chips missing after lang switch");
      need(lh.indexOf("381") >= 0 && lh.indexOf("1,818") >= 0 && lh.indexOf("-4%") >= 0 && lh.indexOf("+13%") >= 0, code + " v57 sim chip numbers missing: " + lh.slice(0, 320));
      need(!/[\uac00-\ud7a3]/.test(lh), code + " v57 sim chip Korean leak: " + (lh.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", lsheet.querySelector(".d-close"));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });


  step("v58Items", function () {
    /* v58: 신규 14종(국내 4 + 일본 5 + 해외 5) · 총 769종(+승인 1=770) · 800종 돌파 배지 · 신규 800×800 로컬 포스터 */
    var ids = ["ottogi-oramyeon", "ottogi-jjajangmyeon", "ottogi-odongtongmyeon-cup", "ottogi-snackmyeon-cup",
      "seven-premium-iidashoten-wantan-shoyu", "seven-premium-moukotanmen-nakamoto-karashibi-miso",
      "seven-premium-santoka-asahikawa-tonkotsu-shio", "seven-premium-ippudo-akamaru-shinmi",
      "seven-premium-sumire-sapporo-nokomiso",
      "arih-modern-noodle-doenjang-butter-us", "sun-noodle-jiro-style-garlic-shoyu-us",
      "nissin-thai-signature-spicy-basil-dry-th", "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw",
      "mama-cup-tom-saep-th"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v58 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v58 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v58 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["TH", 24], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v58 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 4종 */
    var krChecks = [
      ["ottogi-oramyeon", ["531", "515", "1,720", "120g", "2019.09.09"], ["429", "1,433"]],
      ["ottogi-jjajangmyeon", ["845", "585", "1,050", "135g", "2019.05"], ["433", "778"]],
      ["ottogi-odongtongmyeon-cup", ["1,230", "415", "1,550", "100g"], ["415", "1,550"]],
      ["ottogi-snackmyeon-cup", ["1,080", "260", "1,360", "62g"], ["419", "2,194"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v58 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v58 KR badge/price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v58 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 5종 */
    var jpChecks = [
      ["seven-premium-iidashoten-wantan-shoyu", ["328엔", "509", "2,987", "151g", "2025.02.11"], ["337", "1,978"]],
      ["seven-premium-moukotanmen-nakamoto-karashibi-miso", ["240엔", "542", "2,437", "122g", "2019.10.29"], ["444", "1,998"]],
      ["seven-premium-santoka-asahikawa-tonkotsu-shio", ["328엔", "513", "2,751", "133g", "2024.09.16"], ["386", "2,068"]],
      ["seven-premium-ippudo-akamaru-shinmi", ["328엔", "493", "3,144", "129g", "2024.08.12"], ["382", "2,437"]],
      ["seven-premium-sumire-sapporo-nokomiso", ["328엔", "579", "3,183", "145g", "2024.08.12"], ["399", "2,195"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v58 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v58 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v58 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 5종 — ARIH·MAMA(열량 미확인), 乖乖(중량·열량·나트륨 미확인)은 per100 없음 */
    var ovNo = [
      ["arih-modern-noodle-doenjang-butter-us", "🇺🇸 미국", ["$2.19", "130g", "1,420", "2026.10.28", "미확인"]],
      ["kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", "🇹🇼 대만", ["NT$49", "2026.11.25", "미확인"]],
      ["mama-cup-tom-saep-th", "🇹🇭 태국", ["฿12.5", "60g", "1,460", "미확인"]]
    ];
    for (i = 0; i < ovNo.length; i++) {
      document.dispatch("click", q('[data-open="' + ovNo[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovNo[i][1]) >= 0, "v58 country badge missing " + ovNo[i][0]);
      for (var k3 = 0; k3 < ovNo[i][2].length; k3++) need(ho.indexOf(ovNo[i][2][k3]) >= 0, "v58 overseas detail missing " + ovNo[i][0] + " " + ovNo[i][2][k3]);
      need(ho.indexOf('id="per100"') < 0, "v58 overseas should have no per100: " + ovNo[i][0]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v58 overseas local price missing " + ovNo[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var ovP = [
      ["sun-noodle-jiro-style-garlic-shoyu-us", "🇺🇸 미국", ["$6.59", "530", "1,880", "258g", "미확인"], ["205", "729"]],
      ["nissin-thai-signature-spicy-basil-dry-th", "🇹🇭 태국", ["฿10", "300", "1,360", "66g", "2026.11"], ["455", "2,061"]]
    ];
    for (i = 0; i < ovP.length; i++) {
      document.dispatch("click", q('[data-open="' + ovP[i][0] + '"]'));
      var hp = String(q("#sheetInner").innerHTML);
      need(hp.indexOf(ovP[i][1]) >= 0, "v58 country badge missing " + ovP[i][0]);
      for (var k4 = 0; k4 < ovP[i][2].length; k4++) need(hp.indexOf(ovP[i][2][k4]) >= 0, "v58 overseas detail missing " + ovP[i][0] + " " + ovP[i][2][k4]);
      need(hp.indexOf('id="per100"') >= 0 && hp.indexOf(ovP[i][3][0]) >= 0 && hp.indexOf(ovP[i][3][1]) >= 0, "v58 overseas per100 missing " + ovP[i][0]);
      need(hp.indexOf("현지 통화 기준") >= 0, "v58 overseas local price missing " + ovP[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v58 신규 이름 14종·새 제조사 2곳·한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v58 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v58 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v58 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var nbrands = ["선 누들", "콰이콰이×타이완주"];
    for (i = 0; i < nbrands.length; i++) {
      need(br[nbrands[i]], "v58 brand translation missing: " + nbrands[i]);
      for (var l2 = 0; l2 < langs.length; l2++) {
        need(br[nbrands[i]][langs[l2]] && !/[\uac00-\ud7a3]/.test(br[nbrands[i]][langs[l2]]), "v58 brand lang missing/leak: " + nbrands[i] + "." + langs[l2]);
      }
    }
    var descIds = [ids[0], ids[4], ids[9], ids[12]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v58 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v58 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v58 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v58LighterP100", function () {
    /* v58: 상세 시트 ‘같은 맛, 더 가벼운 선택’ 추천 카드 100g당 지표 칩 —
       v57 simP100HTML 재사용, PER100 보유 카드만 kcal·나트륨 + 도감 평균(398kcal·1,581mg) 대비 ±%,
       나트륨 없는 카드는 칼로리만, PER100 없는 카드는 생략, 6개 외언어 라벨·한글 누출 0 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    function lighterBlock(html) {
      var i = html.lastIndexOf('<div class="sims">');
      if (i < 0) return "";
      var j = html.indexOf("</div>", i);
      return j < 0 ? html.slice(i) : html.slice(i, j + 6);
    }
    function lBtn(block, id) {
      var re = new RegExp('<button class="sim" type="button" data-sim="' + id + '">[\\s\\S]*?</button>');
      var m = re.exec(block);
      return m ? m[0] : null;
    }
    /* 1) v58 신규 오뚜기 오라면: 팔도 꼬꼬면 왕컵(433/1,533) + 미역국컵(392/1,717) */
    document.dispatch("click", q('[data-open="ottogi-oramyeon"]'));
    var sheet = q("#sheetInner");
    var sh = String(sheet.innerHTML);
    var lb = lighterBlock(sh);
    need(lb.indexOf('data-sim="paldo-kkokomyeon-wangcup"') >= 0, "v58 lighter section missing paldo: " + lb.slice(0, 200));
    var c1 = lBtn(lb, "paldo-kkokomyeon-wangcup");
    need(c1 && /data-simp100="1"/.test(c1) && c1.indexOf("100g당") >= 0, "v58 lighter chip missing: " + (c1 ? c1.slice(0, 220) : "null"));
    need(/data-simp100="kcal"><b>433<\/b>kcal<span class="dp100-d up"[^>]*>\+9%<\/span>/.test(c1), "v58 lighter kcal chip wrong: " + c1.slice(0, 360));
    need(/data-simp100="na"><b>1,533<\/b>mg<span class="dp100-d down"[^>]*>-5%<\/span>/.test(c1), "v58 lighter na chip wrong: " + c1.slice(0, 420));
    need(c1.indexOf("sim-p100-sep") >= 0, "v58 lighter separator missing");
    var c2 = lBtn(lb, "miyeokguk-cup");
    need(c2 && /data-simp100="kcal"><b>392<\/b>kcal<span class="dp100-d down"[^>]*>-1%<\/span>/.test(c2) && /data-simp100="na"><b>1,717<\/b>mg<span class="dp100-d up"[^>]*>\+7%<\/span>/.test(c2), "v58 lighter 392/1717 chip wrong: " + (c2 ? c2.slice(0, 400) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 2) 순대국(수타면): 칼로리만(362kcal -9%) + 복합(431kcal +8% · 1,800mg +14%) */
    document.dispatch("click", q('[data-open="suttae"]'));
    sheet = q("#sheetInner");
    lb = lighterBlock(String(sheet.innerHTML));
    var c3 = lBtn(lb, "nobrand-geonmyeon-original");
    need(c3 && /data-simp100="kcal"><b>362<\/b>kcal<span class="dp100-d down"[^>]*>-9%<\/span>/.test(c3), "v58 lighter kcal-only chip wrong: " + (c3 ? c3.slice(0, 340) : "null"));
    need(c3.indexOf('data-simp100="na"') < 0 && c3.indexOf("sim-p100-sep") < 0, "v58 lighter kcal-only should have no na/sep: " + c3.slice(0, 340));
    var c4 = lBtn(lb, "ottogi-jin-sunhan-cup");
    need(c4 && /data-simp100="kcal"><b>431<\/b>kcal<span class="dp100-d up"[^>]*>\+9%<\/span>/.test(c4) && /data-simp100="na"><b>1,800<\/b>mg<span class="dp100-d up"[^>]*>\+12%<\/span>/.test(c4), "v58 lighter 431/1800 chip wrong: " + (c4 ? c4.slice(0, 400) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 3) 담백한맛 미시컵: PER100 없는 추천(곤약 냉면)은 생략, 유부우동(160/737)은 복합 */
    document.dispatch("click", q('[data-open="mishi-dambak-cup"]'));
    sheet = q("#sheetInner");
    lb = lighterBlock(String(sheet.innerHTML));
    var c5 = lBtn(lb, "fromtoday-konjac-naengmyeon");
    need(c5 && c5.indexOf("sim-p100") < 0, "v58 lighter chip should be omitted for no-PER100 item: " + (c5 ? c5.slice(0, 220) : "null"));
    var c6 = lBtn(lb, "ottogi-mensarang-yubu-udon-2p");
    need(c6 && /data-simp100="kcal"><b>160<\/b>kcal<span class="dp100-d down"[^>]*>-60%<\/span>/.test(c6) && /data-simp100="na"><b>737<\/b>mg<span class="dp100-d down"[^>]*>-54%<\/span>/.test(c6), "v58 lighter 160/737 chip wrong: " + (c6 ? c6.slice(0, 400) : "null"));
    document.dispatch("click", sheet.querySelector(".d-close"));
    /* 4) 6개 외언어: 라벨 번역·수치 유지·한글 누출 0 (오뚜기 오라면 하단 카드) */
    var pLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in pLang) {
      if (!pLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      document.dispatch("click", q('[data-open="ottogi-oramyeon"]'));
      var lsheet = q("#sheetInner");
      var lh = lighterBlock(String(lsheet.innerHTML));
      need(lh.indexOf(pLang[code]) >= 0, code + " v58 lighter chip label missing: " + lh.slice(0, 220));
      need(lh.indexOf('data-simp100="kcal"') >= 0 && lh.indexOf('data-simp100="na"') >= 0, code + " v58 lighter chips missing after lang switch");
      need(lh.indexOf("433") >= 0 && lh.indexOf("1,533") >= 0 && lh.indexOf("+9%") >= 0 && lh.indexOf("-5%") >= 0, code + " v58 lighter chip numbers missing: " + lh.slice(0, 320));
      need(!/[\uac00-\ud7a3]/.test(lh), code + " v58 lighter chip Korean leak: " + (lh.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
      document.dispatch("click", lsheet.querySelector(".d-close"));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v59Items", function () {
    /* v59: 신규 12종(국내 4 + 일본 4 + 해외 4) · 총 781종(+승인 1=782) · 800종 돌파 배지 · 신규 800×800 로컬 포스터 */
    var ids = ["nongshim-tteokgukmyeon", "paldo-handon-ramen", "cu-hanil-kakiage-tempura-udon", "ottogi-myeonsarang-yeol-kimchi-udon",
      "yamadai-sugomen-negimiso-udon-hen", "sanyo-tenkaippin-kyoto-toripaitan-tatebig",
      "acecook-jut-wonton-wasabi-shio", "maruchan-aka-tanuki-ten-udon",
      "yumyum-jumbo-pork-nam-tok-dry-th", "yumyum-cup-tom-saep-isan-th",
      "popmie-pokemon-chicken-yuzu-id", "popmie-pokemon-spicy-torimen-id"];
    var i;
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v59 catalog total " + total);
    for (i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v59 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v59 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    var cc = [["KR", 568], ["JP", 143], ["US", 36], ["TH", 24], ["ID", 20], ["TW", 23]];
    for (i = 0; i < cc.length; i++) {
      document.dispatch("click", q('[data-country="' + cc[i][0] + '"]'));
      need(String(q("#grid").innerHTML).split("data-open=").length - 1 === cc[i][1], "v59 " + cc[i][0] + " rows");
      document.dispatch("click", q("#filterReset"));
    }
    /* 국내 4종 */
    var krChecks = [
      ["nongshim-tteokgukmyeon", ["2,000", "410", "1,710", "113g", "2013.10.28"], ["363", "1,513"]],
      ["paldo-handon-ramen", ["870", "435", "1,760", "105g", "2025.01.01"], ["414", "1,676"]],
      ["cu-hanil-kakiage-tempura-udon", ["3,900", "420", "1,890", "214.5g", "2025.03"], ["196", "881"]],
      ["ottogi-myeonsarang-yeol-kimchi-udon", ["9,980", "771", "3,839", "448g"], ["172", "857"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v59 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0 && hk.indexOf("편의점 기준가") >= 0, "v59 KR badge/price label missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v59 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 일본 4종 */
    var jpChecks = [
      ["yamadai-sugomen-negimiso-udon-hen", ["278엔", "431", "2,751", "133g", "2026.11.30"], ["324", "2,068"]],
      ["sanyo-tenkaippin-kyoto-toripaitan-tatebig", ["298엔", "443", "2,712", "100g", "2026.10.05"], ["443", "2,712"]],
      ["acecook-jut-wonton-wasabi-shio", ["255엔", "264", "1,415", "60g", "2026.11.16"], ["440", "2,358"]],
      ["maruchan-aka-tanuki-ten-udon", ["248엔", "414", "2,122", "90g", "2026.12.01"], ["460", "2,358"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var k2 = 0; k2 < jpChecks[i][1].length; k2++) need(hj.indexOf(jpChecks[i][1][k2]) >= 0, "v59 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][k2]);
      need(hj.indexOf("🇯🇵 일본") >= 0 && hj.indexOf("현지 통화 기준") >= 0, "v59 JP badge/local price missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v59 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 해외 4종 — 윰윰 2종(열량·나트륨 미확인)은 per100 없음, 팝미 2종은 칼로리만(나트륨 미확인) */
    var ovNo = [
      ["yumyum-jumbo-pork-nam-tok-dry-th", "🇹🇭 태국", ["฿7", "63g", "2026.12", "미확인"]],
      ["yumyum-cup-tom-saep-isan-th", "🇹🇭 태국", ["฿16", "60g", "2026.12", "미확인"]]
    ];
    for (i = 0; i < ovNo.length; i++) {
      document.dispatch("click", q('[data-open="' + ovNo[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovNo[i][1]) >= 0, "v59 country badge missing " + ovNo[i][0]);
      for (var k3 = 0; k3 < ovNo[i][2].length; k3++) need(ho.indexOf(ovNo[i][2][k3]) >= 0, "v59 overseas detail missing " + ovNo[i][0] + " " + ovNo[i][2][k3]);
      need(ho.indexOf('id="per100"') < 0, "v59 overseas should have no per100: " + ovNo[i][0]);
      need(ho.indexOf("현지 통화 기준") >= 0, "v59 overseas local price missing " + ovNo[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var ovK = [
      ["popmie-pokemon-chicken-yuzu-id", "🇮🇩 인도네시아", ["Rp 7,900", "350", "75g", "2026.09.24", "미확인"], "467"],
      ["popmie-pokemon-spicy-torimen-id", "🇮🇩 인도네시아", ["Rp 7,900", "350", "79g", "2026.09.24", "미확인"], "443"]
    ];
    for (i = 0; i < ovK.length; i++) {
      document.dispatch("click", q('[data-open="' + ovK[i][0] + '"]'));
      var hp = String(q("#sheetInner").innerHTML);
      need(hp.indexOf(ovK[i][1]) >= 0, "v59 country badge missing " + ovK[i][0]);
      for (var k4 = 0; k4 < ovK[i][2].length; k4++) need(hp.indexOf(ovK[i][2][k4]) >= 0, "v59 overseas detail missing " + ovK[i][0] + " " + ovK[i][2][k4]);
      need(hp.indexOf('id="per100"') >= 0 && hp.indexOf('data-p100="kcal"') >= 0 && hp.indexOf(ovK[i][3]) >= 0, "v59 popmie kcal-only per100 missing " + ovK[i][0]);
      need(hp.indexOf('data-p100="na"') < 0, "v59 popmie should have no sodium row: " + ovK[i][0]);
      need(hp.indexOf("현지 통화 기준") >= 0, "v59 overseas local price missing " + ovK[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 사전: v59 신규 이름 12종·한글 누출 0 */
    var ui = window.RAMEN_I18N.ui, nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v59 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v59 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v59 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var descIds = [ids[0], ids[4], ids[8], ids[10]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v59 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v59 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v59 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v59SortChip", function () {
    /* v59: 도감 100g당 정렬(p100kcal·p100na) 카드 칩 — 100g당 라벨(pkP100Badge) + 수치 + 도감 평균(398kcal·1,584mg) 대비 ±%,
       PER100 없는 항목 생략, p100na 정렬에서 나트륨 null 항목 생략, 7개국어 라벨·360px 넘침 없음 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var vb = q("#q"); if (vb) { vb.value = ""; document.dispatch("input", vb); }
    var sel = q("#sortSel");
    function seg(h, id) { var i = h.indexOf('data-open="' + id + '"'); if (i < 0) return ""; var j = h.indexOf('data-open="', i + 10); return h.slice(i, j < 0 ? h.length : j); }
    sel.value = "p100kcal";
    document.dispatch("change", sel);
    var g1 = String(q("#grid").innerHTML);
    need(g1.split('data-p100sort="kcal"').length - 1 === 607, "v59 p100kcal chip count " + (g1.split('data-p100sort="kcal"').length - 1));
    need(g1.indexOf('<span class="p100-chip-t">100g당</span>') >= 0, "v59 p100kcal chip label missing");
    var c1 = seg(g1, "ottogi-chik-naengmyeon");
    need(c1.indexOf('data-p100sort="kcal"') >= 0 && c1.indexOf("<b>106</b>kcal") >= 0 && c1.indexOf("-73%") >= 0 && c1.indexOf("dp100-d down") >= 0, "v59 p100kcal first card chip: " + c1.slice(0, 260));
    var py = seg(g1, "popmie-pokemon-chicken-yuzu-id");
    need(py.indexOf('data-p100sort="kcal"') >= 0 && py.indexOf("<b>467</b>kcal") >= 0 && py.indexOf("+18%") >= 0 && py.indexOf("dp100-d up") >= 0, "v59 p100kcal popmie chip: " + py.slice(0, 260));
    var none1 = seg(g1, "mama-ok-rose-high-protein-th");
    need(none1 && none1.indexOf("p100-chip") < 0, "v59 p100kcal no-PER100 item should have no chip");
    sel.value = "p100na";
    document.dispatch("change", sel);
    var g2 = String(q("#grid").innerHTML);
    need(g2.split('data-p100sort="na"').length - 1 === 559, "v59 p100na chip count " + (g2.split('data-p100sort="na"').length - 1));
    var c2 = seg(g2, "koko-curry-udon");
    need(c2.indexOf('data-p100sort="na"') >= 0 && c2.indexOf("<b>412</b>mg") >= 0 && c2.indexOf("-74%") >= 0 && c2.indexOf("dp100-d down") >= 0, "v59 p100na first card chip: " + c2.slice(0, 260));
    var py2 = seg(g2, "popmie-pokemon-chicken-yuzu-id");
    need(py2 && py2.indexOf("p100-chip") < 0, "v59 p100na should omit sodium-null popmie chip");
    var none2 = seg(g2, "mama-ok-rose-high-protein-th");
    need(none2 && none2.indexOf("p100-chip") < 0, "v59 p100na no-PER100 item should have no chip");
    /* 6개 외언어: 라벨 번역·한글 누출 0 (p100na 정렬 유지) */
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var gl = String(q("#grid").innerHTML);
      need(gl.indexOf('<span class="p100-chip-t">' + sLang[code] + '</span>') >= 0, code + " v59 sort chip label missing");
      var ci2 = gl.indexOf('data-p100sort="na"');
      var chipS = ci2 < 0 ? "" : gl.slice(Math.max(0, ci2 - 120), ci2 + 260);
      need(chipS.length > 50 && !/[\uac00-\ud7a3]/.test(chipS), code + " v59 sort chip Korean leak: " + (chipS.match(/[\uac00-\ud7a3]+/g) || []).join(","));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    sel.value = "default";
    document.dispatch("change", sel);
    var g3 = String(q("#grid").innerHTML);
    need(g3.indexOf("p100-chip") < 0 && g3.indexOf("p100-flag") < 0, "v59 sort chip left after default sort");
  });

  step("v60Items", function () {
    /* v60: 신규 12종(국내 4 + 일본 4 + 해외 4) · 총 793종 · 800x800 로컬 포스터
       국내: GS25 공화춘 불짜장 · 오뚜기 육개장 소컵 · 청정원 콩담백면 플러스/골드
       일본: 7프리미엄 에다마메 연어 크림 우동 · 7프리미엄 새우 비스크 누들 · 마루짱 정면 컵 한국풍 해물 짬뽕 · 7프리미엄 토로로곤부 우메 우동
       해외: 닛신 컵누들 프로틴 비프/치킨(US) · 하오하오 사떼 행텀(VN) · 수이수이자오카 교마 나이샹 뉴러우몐(TW, 영양 미확인) */
    var ids = ["gs25-ghwahchun-bul-jjajang", "ottogi-yukgaejang-smallcup", "chungjungone-kongdambaek-plus", "chungjungone-kongdambaek-gold",
      "seven-premium-edamame-salmon-cream-udon", "seven-premium-ebi-bisque-noodle", "maruchan-seimen-cup-korean-seafood-chanpon", "seven-premium-tororo-konbu-ume-udon",
      "nissin-cup-noodles-protein-rich-savory-beef-us", "nissin-cup-noodles-protein-rich-savory-chicken-us", "haohao-sa-te-hanh-tim-vn", "shuishui-zaoka-numbing-milky-beef-noodle-tw"];
    var i;
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v60 catalog total " + total);
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    for (i = 0; i < ids.length; i++) {
      need(grid.indexOf('data-open="' + ids[i] + '"') >= 0, "missing v60 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v60 poster not local: " + ids[i]);
    }
    var krChecks = [
      ["gs25-ghwahchun-bul-jjajang", ["1,950", "475", "1,250", "160g"], ["297", "781"]],
      ["ottogi-yukgaejang-smallcup", ["1,200", "485", "1,650", "104g"], ["466", "1,587"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v60 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0, "v60 KR badge missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v60 KR per100 missing " + krChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var tofuChecks = [
      ["chungjungone-kongdambaek-plus", ["2,980", "85", "75", "150g", "2026.09.02"]],
      ["chungjungone-kongdambaek-gold", ["2,980", "30", "85", "150g", "2025.07.23"]]
    ];
    for (i = 0; i < tofuChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + tofuChecks[i][0] + '"]'));
      var ht = String(q("#sheetInner").innerHTML);
      for (var kt = 0; kt < tofuChecks[i][1].length; kt++) need(ht.indexOf(tofuChecks[i][1][kt]) >= 0, "v60 tofu detail missing " + tofuChecks[i][0] + " " + tofuChecks[i][1][kt]);
      need(ht.indexOf("🇰🇷 한국") >= 0, "v60 tofu KR badge missing " + tofuChecks[i][0]);
      need(ht.indexOf('id="per100"') < 0, "v60 tofu (100g당 80kcal 미만) should have no per100: " + tofuChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var jpChecks = [
      ["seven-premium-edamame-salmon-cream-udon", ["171엔", "238", "1,690", "66g", "2026.11.17"], ["361", "2,561"]],
      ["seven-premium-ebi-bisque-noodle", ["171엔", "296", "1,572", "68g", "2026.11.24"], ["435", "2,312"]],
      ["maruchan-seimen-cup-korean-seafood-chanpon", ["314엔", "375", "2,633", "110g", "2026.11.23"], ["341", "2,394"]],
      ["seven-premium-tororo-konbu-ume-udon", ["171엔", "218", "1,808", "62g", "2026.06.09"], ["352", "2,916"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var kj = 0; kj < jpChecks[i][1].length; kj++) need(hj.indexOf(jpChecks[i][1][kj]) >= 0, "v60 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][kj]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v60 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v60 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var ovChecks = [
      ["nissin-cup-noodles-protein-rich-savory-beef-us", "🇺🇸 미국", ["$1.57", "320", "1,390", "72g"], ["444", "1,931"]],
      ["nissin-cup-noodles-protein-rich-savory-chicken-us", "🇺🇸 미국", ["$1.33", "320", "1,480", "72g"], ["444", "2,056"]],
      ["haohao-sa-te-hanh-tim-vn", "🇻🇳 베트남", ["4,600₫", "344", "1,568", "75g"], ["459", "2,091"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v60 overseas badge missing " + ovChecks[i][0]);
      for (var ko2 = 0; ko2 < ovChecks[i][2].length; ko2++) need(ho.indexOf(ovChecks[i][2][ko2]) >= 0, "v60 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][ko2]);
      need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v60 overseas per100 missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 대만 수이수이자오카: 영양 미확인 → per100 없음 */
    document.dispatch("click", q('[data-open="shuishui-zaoka-numbing-milky-beef-noodle-tw"]'));
    var hw = String(q("#sheetInner").innerHTML);
    need(hw.indexOf("🇹🇼 대만") >= 0 && hw.indexOf("NT$79") >= 0 && hw.indexOf("79") >= 0 && hw.indexOf("미확인") >= 0, "v60 TW detail missing");
    need(hw.indexOf('id="per100"') < 0, "v60 TW unconfirmed nutrition should have no per100");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 사전: v60 신규 이름 12종 × 5언어 · 한글 누출 0 */
    var nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v60 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v60 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v60 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var descIds = [ids[0], ids[4], ids[8], ids[10], ids[11]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v60 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v60 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v60 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v60OlympicP100", function () {
    /* v60: 라면 올림픽 대결 카드(A vs B) 100g당 지표 비교 칩 —
       per100Of·dp100Delta·PER100_AVG·pkP100Badge 재사용, 낮은 쪽 .win 강조,
       나트륨 null → 칼로리만, PER100 없음 → 칩 생략, 7개국어 한글 누출 0.
       v61에서 도감이 806종이 되며 셔플 결과가 바뀌어, 고정 시드 대신 조건에 맞는 대진을 찾는 방식으로 갱신했다. */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="olympics"]'));
    var KT = 398, NT = 1613;
    function lcg(seed) {
      var st = seed >>> 0;
      return function () { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
    }
    function startMatch(seed) {
      var qb0 = q("[data-olyquit]");
      if (qb0) document.dispatch("click", qb0);
      document.dispatch("click", q('[data-tab="olympics"]'));
      var cat = q('[data-olycat="all"]'); if (cat) document.dispatch("click", cat);
      var s8 = q('[data-olysize="8"]'); if (s8) document.dispatch("click", s8);
      var orig = Math.random;
      Math.random = lcg(seed);
      try { document.dispatch("click", q("#olyStart")); } finally { Math.random = orig; }
      return String(q("#olyPlay").innerHTML);
    }
    function cardOf(h, id) {
      var i = h.indexOf('data-oly="' + id + '"');
      if (i < 0) return "";
      var st = h.lastIndexOf("<button", i);
      var en = h.indexOf("</button>", i);
      return h.slice(st < 0 ? i : st, en < 0 ? h.length : en + 9);
    }
    function idsOf(h) {
      var out = [], re = /data-oly="([^"]+)"/g, m;
      while ((m = re.exec(h))) out.push(m[1]);
      return out;
    }
    function deltaOf(v, avg) {
      var d = Math.round((v - avg) / avg * 100);
      return { d: d, txt: d === 0 ? "±0%" : (d > 0 ? "+" : "") + d + "%", cls: d === 0 ? "same" : (d > 0 ? "up" : "down") };
    }
    function chipSeg(h, key) {
      if (!h) return "";
      var i = h.indexOf('data-olyp100="' + key + '"');
      if (i < 0) return "";
      var st = h.lastIndexOf("<span", i);
      var en = h.indexOf("</span>", i);
      return h.slice(st, en + 7);
    }
    function chipCls(h, key) {
      var i = h.indexOf('data-olyp100="' + key + '"');
      if (i < 0) return "";
      var st = h.lastIndexOf('class="', i);
      return h.slice(st + 7, h.indexOf('"', st + 7));
    }
    /* 칩 안의 수치(단위 kcal/mg)와 dp100-d 문구·클래스 */
    function chipVal(seg, unit) {
      var a = seg.indexOf("<b>");
      var b = seg.indexOf("</b>" + unit, a);
      return (a >= 0 && b >= 0) ? Number(seg.slice(a + 3, b).replace(/,/g, "")) : null;
    }
    function chipD(seg) {
      var di = seg.indexOf('class="dp100-d');
      if (di < 0) return null;
      var st = di + 14;
      var ce = seg.indexOf('"', st);
      var gt = seg.indexOf(">", ce);
      var lt = seg.indexOf("<", gt);
      return { cls: seg.slice(st, ce).replace(/^\s+/, ""), txt: seg.slice(gt + 1, lt) };
    }
    /* 1) 두 카드 모두 kcal·나트륨 칩: 값·도감 평균 대비 ±%·낮은 쪽 .win */
    var seedBoth = 0, ca = "", cb = "", ia = "", ib = "";
    for (var sd = 1; sd <= 300; sd++) {
      var m1 = startMatch(sd);
      var id1 = idsOf(m1);
      if (id1.length < 2) continue;
      var x1 = cardOf(m1, id1[0]), y1 = cardOf(m1, id1[1]);
      if (x1.indexOf('data-olyp100="kcal"') >= 0 && x1.indexOf('data-olyp100="na"') >= 0 &&
          y1.indexOf('data-olyp100="kcal"') >= 0 && y1.indexOf('data-olyp100="na"') >= 0) {
        seedBoth = sd; ca = x1; cb = y1; ia = id1[0]; ib = id1[1]; break;
      }
    }
    need(!!seedBoth, "v60 oly: no pair with kcal+na chips found in 300 seeds");
    need(ca.indexOf('data-olyp100="1"') >= 0 && ca.indexOf('<span class="oly-p100-t">100g당</span>') >= 0, "v60 oly chip missing on A: " + ca.slice(0, 300));
    need(cb.indexOf('data-olyp100="1"') >= 0 && cb.indexOf('<span class="oly-p100-t">100g당</span>') >= 0, "v60 oly chip missing on B: " + cb.slice(0, 300));
    var ak = chipSeg(ca, "kcal"), an = chipSeg(ca, "na"), bk = chipSeg(cb, "kcal"), bn = chipSeg(cb, "na");
    need(ak.indexOf("oly-p100-sep") < 0 && an.length > 0 && ca.indexOf("oly-p100-sep") >= 0, "v60 oly separator missing");
    var akv = chipVal(ak, "kcal"), anv = chipVal(an, "mg"), bkv = chipVal(bk, "kcal"), bnv = chipVal(bn, "mg");
    need(akv > 0 && anv > 0 && bkv > 0 && bnv > 0, "v60 oly chip values missing: " + [akv, anv, bkv, bnv].join(","));
    var akd = chipD(ak), and2 = chipD(an), bkd = chipD(bk), bnd = chipD(bn);
    var ek = deltaOf(akv, KT), en2 = deltaOf(anv, NT), fk = deltaOf(bkv, KT), fn = deltaOf(bnv, NT);
    need(akd && akd.txt === ek.txt && akd.cls === ek.cls, "v60 oly A kcal delta wrong: " + (akd && akd.txt) + " vs " + ek.txt);
    need(and2 && and2.txt === en2.txt && and2.cls === en2.cls, "v60 oly A na delta wrong: " + (and2 && and2.txt) + " vs " + en2.txt);
    need(bkd && bkd.txt === fk.txt && bkd.cls === fk.cls, "v60 oly B kcal delta wrong: " + (bkd && bkd.txt) + " vs " + fk.txt);
    need(bnd && bnd.txt === fn.txt && bnd.cls === fn.cls, "v60 oly B na delta wrong: " + (bnd && bnd.txt) + " vs " + fn.txt);
    /* 낮은 쪽만 .win */
    var aw = chipCls(ca, "kcal").indexOf("win") >= 0, bw = chipCls(cb, "kcal").indexOf("win") >= 0;
    need((akv < bkv) ? (aw && !bw) : (bkv < akv ? (bw && !aw) : (!aw && !bw)), "v60 oly kcal win wrong: " + akv + "/" + bkv + " [" + chipCls(ca, "kcal") + "|" + chipCls(cb, "kcal") + "]");
    var awn = chipCls(ca, "na").indexOf("win") >= 0, bwn = chipCls(cb, "na").indexOf("win") >= 0;
    need((anv < bnv) ? (awn && !bwn) : (bnv < anv ? (bwn && !awn) : (!awn && !bwn)), "v60 oly na win wrong: " + anv + "/" + bnv);
    /* 2) 나트륨 null 카드 → 칼로리만, 구분점 없음 */
    var ck = "";
    for (var s2 = 1; s2 <= 400 && !ck; s2++) {
      var m2 = startMatch(s2);
      var id2 = idsOf(m2);
      if (id2.length < 2) continue;
      var x2 = cardOf(m2, id2[0]), y2 = cardOf(m2, id2[1]);
      if (x2.indexOf('data-olyp100="kcal"') >= 0 && x2.indexOf('data-olyp100="na"') < 0) ck = x2;
      else if (y2.indexOf('data-olyp100="kcal"') >= 0 && y2.indexOf('data-olyp100="na"') < 0) ck = y2;
    }
    need(!!ck, "v60 oly: sodium-null card not found in 400 seeds");
    var cks = chipSeg(ck, "kcal");
    need(ck.indexOf('data-olyp100="kcal"') >= 0 && chipVal(cks, "kcal") > 0, "v60 oly sodium-null kcal chip missing: " + ck.slice(0, 360));
    need(ck.indexOf('data-olyp100="na"') < 0 && ck.indexOf("oly-p100-sep") < 0, "v60 oly sodium-null should show kcal only: " + ck.slice(0, 360));
    var cdd = chipD(cks), ce2 = deltaOf(chipVal(cks, "kcal"), KT);
    need(cdd && cdd.txt === ce2.txt, "v60 oly sodium-null kcal delta wrong");
    /* 3) PER100 없는 카드와의 대결 → 없는 쪽은 칩 생략, 있는 쪽은 .win 없음 */
    var cn = "", cs = "";
    for (var s3 = 1; s3 <= 400 && !cn; s3++) {
      var m3 = startMatch(s3);
      var id3 = idsOf(m3);
      if (id3.length < 2) continue;
      var x3 = cardOf(m3, id3[0]), y3 = cardOf(m3, id3[1]);
      if (x3.indexOf("oly-p100") < 0 && y3.indexOf('data-olyp100="kcal"') >= 0) { cn = x3; cs = y3; }
      else if (y3.indexOf("oly-p100") < 0 && x3.indexOf('data-olyp100="kcal"') >= 0) { cn = y3; cs = x3; }
    }
    need(!!cn && !!cs, "v60 oly: no-PER100 pair not found in 400 seeds");
    need(cn.indexOf("oly-p100") < 0 && cn.indexOf("oly-pick") >= 0, "v60 oly no-PER100 card should omit chip: " + cn.slice(0, 240));
    need(cs.indexOf('data-olyp100="1"') >= 0 && cs.indexOf('data-olyp100="kcal"') >= 0, "v60 oly rival chip missing");
    need(chipCls(cs, "kcal").indexOf("win") < 0 && chipCls(cs, "na").indexOf("win") < 0, "v60 oly rival should have no win against no-PER100 card: [" + chipCls(cs, "kcal") + "|" + chipCls(cs, "na") + "]");
    /* 4) 7개국어 라벨 · 한글 누출 0 (위 두 카드 모두 칩이 있던 시드 대진 다시) */
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var ml = startMatch(seedBoth);
      var cl = cardOf(ml, ia);
      need(cl && cl.indexOf('<span class="oly-p100-t">' + sLang[code] + '</span>') >= 0, code + " v60 oly chip label missing: " + (cl || "").slice(0, 240));
      var pi = cl.indexOf('class="oly-p100"');
      var ps = pi < 0 ? "" : cl.slice(pi, pi + 480);
      need(ps.length > 40 && !/[\uac00-\ud7a3]/.test(ps), code + " v60 oly chip Korean leak: " + (ps.match(/[\uac00-\ud7a3]+/g) || []).join(","));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    var qb = q("[data-olyquit]"); if (qb) document.dispatch("click", qb);
  });

  step("v61Items", function () {
    /* v61: 신규 13종(국내 4 + 일본 4 + 해외 5) · 총 806종(+승인 1=807) · 800종 돌파 배지 · 800x800 로컬 포스터
       국내: 농심 신라면컵 2027 새해 에디션 · GS25 본고장 불닭우동 · 삼양 바질크림불닭우동 · GS25 본고장 즉석매운우동 한그릇
       일본: 에이스콕 일본의 오모테나시 구로시치미 중화소바/우동 · 산요식품 컵스타 가라구치 오노미치 중화소바 · 산요식품 뉴탄탄멘혼포 감수 미소탄 타테빅
       해외: 와이와이 와우 3종(커민·돼지갈비 흑후추·바삭 닭고기 매운소스, TH) · 하오하오 미싸오 똠 싸오 쭈어 응옷(VN) · 웨이리 이두잔 고수 우육면(TW) */
    var ids = ["nongshim-shin-cup-newyear-2027", "gs25-bonjang-buldak-udon", "samyang-basil-cream-buldak-udon", "gs25-bonjang-instant-spicy-udon",
      "acecook-omotenashi-kuroshichimi-chukasoba", "acecook-omotenashi-kuroshichimi-udon", "sanyo-cupstar-karaguchi-onomichi-chukasoba", "sanyo-newtantan-misotan-tatebig",
      "waiwai-wow-moopad-cumin-th", "waiwai-wow-pork-ribs-black-pepper-th", "waiwai-wow-spicy-crispy-chicken-th", "haohao-mixao-tom-xao-chua-ngot-vn", "weilih-yiduzan-cilantro-beef-noodle-tw"];
    var i;
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="dex"]'));
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v61 catalog total " + total);
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "v61 distBadge not 800종 돌파: " + String(q("#distBadge").textContent || ""));
    for (i = 0; i < ids.length; i++) {
      need(grid.indexOf('data-open="' + ids[i] + '"') >= 0, "missing v61 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v61 poster not local: " + ids[i]);
    }
    var krChecks = [
      ["nongshim-shin-cup-newyear-2027", ["1,375", "300", "1,290", "65g", "2027.01.04"], ["462", "1,985"]],
      ["gs25-bonjang-buldak-udon", ["2,900", "400", "2,000", "239g"], ["167", "837"]],
      ["samyang-basil-cream-buldak-udon", ["3,600", "385", "1,150", "213.5g"], ["180", "539"]],
      ["gs25-bonjang-instant-spicy-udon", ["2,900", "250", "1,731", "164.5g"], ["152", "1,052"]]
    ];
    for (i = 0; i < krChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + krChecks[i][0] + '"]'));
      var hk = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < krChecks[i][1].length; k++) need(hk.indexOf(krChecks[i][1][k]) >= 0, "v61 KR detail missing " + krChecks[i][0] + " " + krChecks[i][1][k]);
      need(hk.indexOf("🇰🇷 한국") >= 0, "v61 KR badge missing " + krChecks[i][0]);
      need(hk.indexOf('id="per100"') >= 0 && hk.indexOf(krChecks[i][2][0]) >= 0 && hk.indexOf(krChecks[i][2][1]) >= 0, "v61 KR per100 missing " + krChecks[i][0]);
      if (krChecks[i][0] === "samyang-basil-cream-buldak-udon") need(hk.indexOf("전자레인지") >= 0, "v61 basil microwave badge missing");
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var jpChecks = [
      ["acecook-omotenashi-kuroshichimi-chukasoba", ["255엔", "246", "1,140", "57g", "2026.11.02"], ["432", "2,000"]],
      ["acecook-omotenashi-kuroshichimi-udon", ["255엔", "254", "1,454", "57g", "2026.11.02"], ["446", "2,551"]],
      ["sanyo-cupstar-karaguchi-onomichi-chukasoba", ["236엔", "286", "1,886", "64g", "2026.11.02"], ["447", "2,947"]],
      ["sanyo-newtantan-misotan-tatebig", ["271엔", "392", "2,672", "96g", "2026.11.02"], ["408", "2,783"]]
    ];
    for (i = 0; i < jpChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + jpChecks[i][0] + '"]'));
      var hj = String(q("#sheetInner").innerHTML);
      for (var kj = 0; kj < jpChecks[i][1].length; kj++) need(hj.indexOf(jpChecks[i][1][kj]) >= 0, "v61 JP detail missing " + jpChecks[i][0] + " " + jpChecks[i][1][kj]);
      need(hj.indexOf("🇯🇵 일본") >= 0, "v61 JP badge missing " + jpChecks[i][0]);
      need(hj.indexOf('id="per100"') >= 0 && hj.indexOf(jpChecks[i][2][0]) >= 0 && hj.indexOf(jpChecks[i][2][1]) >= 0, "v61 JP per100 missing " + jpChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    var ovChecks = [
      ["waiwai-wow-moopad-cumin-th", "🇹🇭 태국", ["฿10", "340", "1,150", "72g"], ["472", "1,597"]],
      ["waiwai-wow-pork-ribs-black-pepper-th", "🇹🇭 태국", ["฿10", "330", "1,270", "72g"], ["458", "1,764"]],
      ["haohao-mixao-tom-xao-chua-ngot-vn", "🇻🇳 베트남", ["4,600₫", "361", "968", "75g"], ["481", "1,291"]],
      ["weilih-yiduzan-cilantro-beef-noodle-tw", "🇹🇼 대만", ["NT$44", "544", "2,242", "185g", "2026.04.20"], ["294", "1,212"]]
    ];
    for (i = 0; i < ovChecks.length; i++) {
      document.dispatch("click", q('[data-open="' + ovChecks[i][0] + '"]'));
      var ho = String(q("#sheetInner").innerHTML);
      need(ho.indexOf(ovChecks[i][1]) >= 0, "v61 overseas badge missing " + ovChecks[i][0]);
      for (var ko2 = 0; ko2 < ovChecks[i][2].length; ko2++) need(ho.indexOf(ovChecks[i][2][ko2]) >= 0, "v61 overseas detail missing " + ovChecks[i][0] + " " + ovChecks[i][2][ko2]);
      need(ho.indexOf('id="per100"') >= 0 && ho.indexOf(ovChecks[i][3][0]) >= 0 && ho.indexOf(ovChecks[i][3][1]) >= 0, "v61 overseas per100 missing " + ovChecks[i][0]);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    /* 와이와이 와우 바삭 닭고기: 열량·나트륨 미확인 → per100 없음 */
    document.dispatch("click", q('[data-open="waiwai-wow-spicy-crispy-chicken-th"]'));
    var hc = String(q("#sheetInner").innerHTML);
    need(hc.indexOf("🇹🇭 태국") >= 0 && hc.indexOf("฿11") >= 0 && hc.indexOf("72g") >= 0 && hc.indexOf("미확인") >= 0, "v61 TH chicken detail missing");
    need(hc.indexOf('id="per100"') < 0, "v61 TH chicken unconfirmed nutrition should have no per100");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 사전: v61 신규 이름 13종 × 5언어 · 한글 누출 0 */
    var nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    for (i = 0; i < ids.length; i++) {
      need(nm[ids[i]], "v61 name translation missing: " + ids[i]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i]][langs[l]], "v61 name lang missing: " + ids[i] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i]][langs[l]]), "v61 name Korean leak: " + ids[i] + "." + langs[l]);
      }
    }
    var descIds = [ids[0], ids[4], ids[8], ids[11], ids[12]];
    var codes = ["zh", "ja", "th", "vi", "es"];
    for (var ci = 0; ci < codes.length; ci++) {
      var code = codes[ci];
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      for (i = 0; i < descIds.length; i++) {
        document.dispatch("click", q('[data-open="' + descIds[i] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        need(box.indexOf(nm[descIds[i]][code].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, code + " v61 translated name missing " + descIds[i]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, code + " v61 desc block missing " + descIds[i]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), code + " v61 desc Korean leak " + descIds[i] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 5).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v61OlyWinP100", function () {
    /* v61: 라면 올림픽 우승 결과 카드·최근 우승 기록 100g당 지표 칩 —
       v60 olyP100HTML(it, null) 재사용(대결 상대 없음 → .win 없음), 나트륨 null → 칼로리만,
       PER100 없음 → 칩 생략, 도감 평균(398kcal·1,613mg) 대비 ±%, 7개국어 한글 누출 0.
       Math.random 을 고정 LCG 로 바꿔 대진을 결정적으로 만든다. */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="olympics"]'));
    var AVG_K = 398, AVG_N = 1613;
    function lcg(seed) {
      var st = seed >>> 0;
      return function () { st = (Math.imul(st, 1664525) + 1013904223) >>> 0; return st / 4294967296; };
    }
    function startMatch(seed) {
      var qb0 = q("[data-olyquit]");
      if (qb0) document.dispatch("click", qb0);
      document.dispatch("click", q('[data-tab="olympics"]'));
      var cat = q('[data-olycat="all"]'); if (cat) document.dispatch("click", cat);
      var s8 = q('[data-olysize="8"]'); if (s8) document.dispatch("click", s8);
      var orig = Math.random;
      Math.random = lcg(seed);
      try { document.dispatch("click", q("#olyStart")); } finally { Math.random = orig; }
      return String(q("#olyPlay").innerHTML);
    }
    function cardOf(h, id) {
      var i = h.indexOf('data-oly="' + id + '"');
      if (i < 0) return "";
      var st = h.lastIndexOf("<button", i);
      var en = h.indexOf("</button>", i);
      return h.slice(st < 0 ? i : st, en < 0 ? h.length : en + 9);
    }
    function toNum(t) { return Number(String(t).replace(/,/g, "")); }
    function deltaOf(v, avg) {
      var d = Math.round((v - avg) / avg * 100);
      return { d: d, txt: d === 0 ? "±0%" : (d > 0 ? "+" : "") + d + "%", cls: d === 0 ? "same" : (d > 0 ? "up" : "down") };
    }
    /* 한 판을 끝까지 진행: pickFn(cs, playHtml) 이 고를 카드를 돌려준다 */
    function playOut(pickFn) {
      for (var g = 0; g < 40; g++) {
        var playHtml = String(q("#olyPlay").innerHTML);
        var cs = all("[data-oly]", q("#olyPlay"));
        if (!cs.length) break;
        var pick = pickFn ? pickFn(cs, playHtml) : null;
        document.dispatch("click", pick || cs[0]);
      }
      return String(q("#olyWin").innerHTML);
    }
    /* 1) 우승 카드 칩: 8강 대진의 왼쪽 카드를 계속 고른다 → 결정적 우승자 */
    var seed = 0, win = "";
    for (var sd = 1; sd <= 80; sd++) {
      startMatch(sd);
      var w1 = playOut(null);
      if (w1.indexOf('class="oly-winp100"') >= 0 && w1.indexOf('data-olyp100="kcal"') >= 0) { seed = sd; win = w1; break; }
    }
    need(!!win, "v61 oly win: no win card with 100g chip found in 80 seeds");
    need(win.indexOf("oly-winbrand") < win.indexOf("oly-winp100") && win.indexOf("oly-winp100") < win.indexOf("oly-winmeta"), "v61 oly win card: chip not between brand and meta");
    need(win.indexOf('<span class="oly-p100-t">100g당</span>') >= 0, "v61 oly win card: 100g label missing: " + win.slice(0, 900));
    need(win.indexOf("oly-p100-i win") < 0, "v61 oly win card: winner chip should not carry .win");
    var km = /data-olyp100="kcal"><b>([\d,]+)<\/b>kcal<span class="dp100-d (up|down|same)"[^>]*>([^<]+)</.exec(win);
    need(!!km, "v61 oly win card: kcal chip markup: " + win.slice(0, 1200));
    var nmM = /<h3 class="oly-winname">([\s\S]*?)<\/h3>/.exec(win);
    var winName = nmM ? nmM[1].replace(/<[^>]+>/g, "") : "";
    /* 우승 카드 '더 보기' → 상세 시트의 100g당 지표와 같은 값인지 교차 확인 */
    document.dispatch("click", q("#olyWin").querySelector("[data-olydetail]"));
    var dh = String(q("#sheetInner").innerHTML);
    var dtitle = (dh.match(/id="dTitle">([^<]*)</) || [])[1] || "";
    need(winName && dtitle === winName, "v61 oly win: detail title " + dtitle + " != win name " + winName);
    var dkm = /data-p100="kcal"[\s\S]{0,200}?<b>([\d,]+)<\/b>/.exec(dh);
    need(dkm && dkm[1] === km[1], "v61 oly win: kcal chip " + km[1] + " != detail per100 " + (dkm && dkm[1]));
    var dk = deltaOf(toNum(km[1]), AVG_K);
    need(km[3] === dk.txt && km[2] === dk.cls, "v61 oly win: kcal delta " + km[3] + "/" + km[2] + " != " + dk.txt + "/" + dk.cls);
    var dnm = /data-p100="na"[\s\S]{0,200}?<b>([\d,]+)<\/b>/.exec(dh);
    if (dnm) {
      var nm2 = /data-olyp100="na"><b>([\d,]+)<\/b>mg<span class="dp100-d (up|down|same)"[^>]*>([^<]+)</.exec(win);
      need(nm2 && nm2[1] === dnm[1], "v61 oly win: na chip " + (nm2 && nm2[1]) + " != detail per100 " + dnm[1]);
      var dn = deltaOf(toNum(nm2[1]), AVG_N);
      need(nm2[3] === dn.txt && nm2[2] === dn.cls, "v61 oly win: na delta " + nm2[3] + "/" + nm2[2] + " != " + dn.txt + "/" + dn.cls);
      need(win.indexOf("oly-p100-sep") >= 0, "v61 oly win: separator missing between kcal and na");
    } else {
      need(win.indexOf('data-olyp100="na"') < 0 && win.indexOf("oly-p100-sep") < 0, "v61 oly win: sodium null should show kcal only");
    }
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    /* 최근 우승 기록 줄에도 같은 칩 */
    document.dispatch("click", q("#olyWin").querySelector("[data-olyother]"));
    var hist = String(q("#olyHist").innerHTML);
    need(hist.indexOf("oly-row") >= 0, "v61 oly hist: rows missing");
    var rows = hist.split('<div class="oly-row">');
    need(rows.length > 1 && rows[1].indexOf('data-olyp100="1"') >= 0, "v61 oly hist: newest row chip missing: " + (rows[1] || "").slice(0, 500));
    need(rows[1].indexOf('data-olyp100="kcal"><b>' + km[1] + '</b>kcal') >= 0, "v61 oly hist: newest row kcal chip wrong: " + (rows[1] || "").slice(0, 500));
    if (dnm) need(rows[1].indexOf('data-olyp100="na"><b>' + dnm[1] + '</b>mg') >= 0, "v61 oly hist: newest row na chip wrong: " + (rows[1] || "").slice(0, 500));
    need(rows[1].indexOf("oly-p100-i win") < 0, "v61 oly hist: history chip should not carry .win");
    need(rows[1].indexOf('<span class="oly-p100-t">100g당</span>') >= 0, "v61 oly hist: 100g label missing");
    /* 2) 나트륨 null 우승자 → 칼로리만 */
    var koWin = "";
    for (var s2 = seed + 1; s2 <= 500 && !koWin; s2++) {
      startMatch(s2);
      var w2 = playOut(function (cs, ph) {
        for (var i = 0; i < cs.length; i++) {
          var c = cardOf(ph, cs[i].getAttribute("data-oly"));
          if (c.indexOf('data-olyp100="kcal"') >= 0 && c.indexOf('data-olyp100="na"') < 0) return cs[i];
        }
        return cs[0];
      });
      if (w2.indexOf('data-olyp100="kcal"') >= 0 && w2.indexOf('data-olyp100="na"') < 0) koWin = w2;
    }
    need(!!koWin, "v61 oly win: sodium-null winner not found");
    need(koWin.indexOf('class="oly-winp100"') >= 0 && koWin.indexOf('data-olyp100="1"') >= 0, "v61 oly win sodium-null: kcal chip missing");
    need(koWin.indexOf("oly-p100-sep") < 0, "v61 oly win sodium-null: separator should be absent");
    /* 3) PER100 없는 우승자 → 칩 생략(빈 래퍼 없음) */
    var noWin = "";
    for (var s3 = 501; s3 <= 1200 && !noWin; s3++) {
      startMatch(s3);
      var w3 = playOut(function (cs, ph) {
        for (var i = 0; i < cs.length; i++) {
          var c = cardOf(ph, cs[i].getAttribute("data-oly"));
          if (c.indexOf("oly-p100") < 0) return cs[i];
        }
        return cs[0];
      });
      if (w3.indexOf("oly-p100") < 0) noWin = w3;
    }
    need(!!noWin, "v61 oly win: no-PER100 winner not found");
    need(noWin.indexOf("oly-winp100") < 0 && noWin.indexOf("oly-winname") >= 0, "v61 oly win no-PER100: chip should be omitted");
    /* 4) 7개국어 라벨 · 한글 누출 0 */
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      startMatch(seed);
      var wl = playOut(null);
      need(wl.indexOf('<span class="oly-p100-t">' + sLang[code] + '</span>') >= 0, code + " v61 oly win chip label missing: " + wl.slice(0, 600));
      var pi = wl.indexOf('class="oly-p100"');
      var ps = pi < 0 ? "" : wl.slice(pi, pi + 420);
      need(ps.length > 40 && !/[\uac00-\ud7a3]/.test(ps), code + " v61 oly win chip Korean leak: " + (ps.match(/[\uac00-\ud7a3]+/g) || []).join(","));
      document.dispatch("click", q("[data-olyother]"));
      var hl = String(q("#olyHist").innerHTML);
      var hi = hl.indexOf('class="oly-p100"');
      var hs = hi < 0 ? "" : hl.slice(hi, hi + 420);
      need(hs.length > 40, code + " v61 oly hist chip missing");
      need(!/[\uac00-\ud7a3]/.test(hs) && hl.indexOf('<span class="oly-p100-t">' + sLang[code] + '</span>') >= 0, code + " v61 oly hist chip label/leak: " + (hs.match(/[\uac00-\ud7a3]+/g) || []).join(","));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    var qb = q("[data-olyquit]"); if (qb) document.dispatch("click", qb);
  });


  step("v62Items", function () {
    /* v62: 신규 14종(국내 4 + 일본 5 + 해외 5) · 총 820종(+승인 1=821) · 순위 행 100g당 칩 */
    document.dispatch("click", q('[data-lang="ko"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-tab="dex"]'));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v62 catalog total " + total);
    var ids = ["homeplus-chunsam-jjajang-nonfried", "homeplus-leebong-jjamppong-nonfried", "nobrand-ramyeon-han-geureut", "cu-ganjjamppong-bokkeum-noodle", "samyang-swicy-buldak-big-cup-jp", "seicomart-toridashi-shio-soba", "seven-premium-kuro-mayu-tonkotsu", "seven-premium-gold-tomita-tonkotsu-gyokai", "seven-premium-wakame-asari-shio", "nomi-umami-beef-us", "nomi-golden-chicken-us", "nomi-tokyo-curry-us", "nomi-black-garlic-us", "nissin-th-korean-hot-chili-carbonara-cup"];
    for (var i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v62 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v62 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    document.dispatch("click", q('[data-open="homeplus-chunsam-jjajang-nonfried"]'));
    var h1 = String(q("#sheetInner").innerHTML);
    need(h1.indexOf("370") >= 0 && h1.indexOf("1,800") >= 0 && h1.indexOf("748") >= 0 && h1.indexOf("333") >= 0 && h1.indexOf("1,622") >= 0, "v62 chunsam detail missing");
    need(h1.indexOf('data-p100="kcal"') >= 0 && h1.indexOf('data-p100="na"') >= 0, "v62 chunsam per100 missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="seicomart-toridashi-shio-soba"]'));
    var h2 = String(q("#sheetInner").innerHTML);
    need(h2.indexOf("252") >= 0 && h2.indexOf("1,729") >= 0 && h2.indexOf("158엔") >= 0 && h2.indexOf("420") >= 0 && h2.indexOf("2,882") >= 0, "v62 seicomart detail missing");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nomi-black-garlic-us"]'));
    var h3 = String(q("#sheetInner").innerHTML);
    need(h3.indexOf("$5.00") >= 0 && h3.indexOf("260") >= 0 && h3.indexOf("1,180") >= 0 && h3.indexOf("419") >= 0 && h3.indexOf("1,903") >= 0, "v62 nomi detail missing: " + h3.slice(0, 500));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="cu-ganjjamppong-bokkeum-noodle"]'));
    var h4 = String(q("#sheetInner").innerHTML);
    need(h4.indexOf("5,500") >= 0 && h4.indexOf("미확인") >= 0 && h4.indexOf('data-p100="kcal"') < 0, "v62 CU item detail missing or per100 present");
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    document.dispatch("click", q('[data-open="nissin-th-korean-hot-chili-carbonara-cup"]'));
    var h5 = String(q("#sheetInner").innerHTML);
    need(h5.indexOf("฿20") >= 0 && h5.indexOf("320") >= 0 && h5.indexOf("1,180") >= 0 && h5.indexOf("457") >= 0 && h5.indexOf("1,686") >= 0, "v62 TH nissin detail missing: " + h5.slice(0, 500));
    document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
  });

  step("v62RankP100", function () {
    /* v62: 순위 탭(일간·주간·월간·국가별·맵기) 행 100g당 지표 칩 — 정상/나트륨 null/PER100 없음/7개국어 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="rank"]'));
    var KT = 398, NT = 1613;
    function dTxt(v, avg) { var d = Math.round((v - avg) / avg * 100); return d === 0 ? "±0%" : (d > 0 ? "+" : "") + d + "%"; }
    function rowOf(html, id) {
      var i = html.indexOf('data-open="' + id + '"');
      if (i < 0) return null;
      var st = html.lastIndexOf("<button", i);
      var en = html.indexOf("</button>", i);
      return html.slice(st, en);
    }
    var rl = String(q("#rankList").innerHTML);
    need(rl.indexOf('class="rank-row') >= 0, "v62 rank rows missing");
    need(rl.indexOf('class="rank-p100"') >= 0, "v62 rank p100 chip missing");
    need(rl.indexOf('data-rankp100="kcal"') >= 0 && rl.indexOf('data-rankp100="na"') >= 0, "v62 rank kcal/na chip missing");
    var r1 = rowOf(rl, "homeplus-chunsam-jjajang-nonfried");
    need(!!r1 && r1.indexOf('data-rankp100="kcal"><b>333</b>kcal') >= 0 && r1.indexOf(dTxt(333, KT)) >= 0, "v62 rank chunsam kcal chip: " + (r1 || "").slice(0, 500));
    need(r1.indexOf('data-rankp100="na"><b>1,622</b>mg') >= 0 && r1.indexOf(dTxt(1622, NT)) >= 0 && r1.indexOf("rank-p100-sep") >= 0, "v62 rank chunsam na chip: " + (r1 || "").slice(0, 500));
    need(r1.indexOf('<span class="rank-p100-t">100g당</span>') >= 0, "v62 rank 100g label missing");
    var r2 = rowOf(rl, "mishi-eolkeun-cup");
    need(!!r2 && r2.indexOf('data-rankp100="kcal"><b>338</b>kcal') >= 0 && r2.indexOf('data-rankp100="na"') < 0 && r2.indexOf("rank-p100-sep") < 0, "v62 rank na-null chip should be kcal only: " + (r2 || "").slice(0, 500));
    var r3 = rowOf(rl, "cu-ganjjamppong-bokkeum-noodle");
    need(!!r3 && r3.indexOf("rank-p100") < 0, "v62 rank no-PER100 chip should be omitted: " + (r3 || "").slice(0, 400));
    document.dispatch("click", q('[data-period="week"]'));
    var rw = String(q("#rankList").innerHTML);
    var rw1 = rowOf(rw, "homeplus-chunsam-jjajang-nonfried");
    need(rw.indexOf('class="rank-p100"') >= 0 && !!rw1 && rw1.indexOf('data-rankp100="kcal"><b>333</b>kcal') >= 0, "v62 rank week chip missing");
    document.dispatch("click", q('[data-period="month"]'));
    need(String(q("#rankList").innerHTML).indexOf('class="rank-p100"') >= 0, "v62 rank month chip missing");
    document.dispatch("click", q('[data-period="day"]'));
    document.dispatch("click", q('[data-ctry="JP"]'));
    var rj = String(q("#rankList").innerHTML);
    need(rj.indexOf('class="rank-p100"') >= 0 && rj.indexOf('data-rankp100="kcal"') >= 0, "v62 rank country chip missing");
    document.dispatch("click", q('[data-ctry="ALL"]'));
    document.dispatch("click", q('[data-rankcat="spicy"]'));
    var rs = String(q("#rankList").innerHTML);
    need(rs.indexOf("heat-row") >= 0 && rs.indexOf('class="rank-p100"') >= 0, "v62 rank spicy chip missing");
    document.dispatch("click", q('[data-rankcat="all"]'));
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var g = String(q("#rankList").innerHTML);
      need(g.indexOf('<span class="rank-p100-t">' + sLang[code] + '</span>') >= 0, code + " v62 rank chip label missing");
      var pi = g.indexOf('class="rank-p100"');
      var ps = pi < 0 ? "" : g.slice(pi, pi + 420);
      need(ps.length > 40 && !/[\uac00-\ud7a3]/.test(ps), code + " v62 rank chip Korean leak: " + (ps.match(/[\uac00-\ud7a3]+/g) || []).join(","));
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    document.dispatch("click", q('[data-tab="dex"]'));
  });


  step("v63Items", function () {
    /* v63: 신규 14종(국내 4 + 일본 5 + 해외 5) · 총 834종(+승인 1=835) · 거래 통화·미확인 항목 */
    document.dispatch("click", q('[data-lang="ko"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-tab="dex"]'));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v63 catalog total " + total);
    var ids = ["nongshim-shin-ramyun-haemul-eomuk", "gs25-ghwahchun-aju-maeun-jjamppong", "gs25-hong-ramyeon-maeun-cheese-bokkeum", "gs25-ghwahchun-jjajang-gopbaei-cup", "seven-premium-okura-mekabu-katsuokombu-udon", "lawson-yoshimuraya-tonkotsu-shoyu", "lawson-wakamusha-tokunou-umakara-tori-taiwan", "lawson-sapporo-ebisoba-ichigen-ebimiso", "famima-niboshimania-kake-niboshi-soba", "tw-ttl-huadiao-chicken-noodle-bowl", "tw-unipresident-shiaoguang-spicy-mushroom-bag", "tw-unipresident-rouzao-flavor-bag", "mama-thai-connext-pad-thai-90g", "nissin-us-cup-noodles-stir-fry-sweet-chili"];
    for (var i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v63 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v63 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    function openCheck(id, parts, per100) {
      document.dispatch("click", q('[data-open="' + id + '"]'));
      var h = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < parts.length; k++) need(h.indexOf(parts[k]) >= 0, "v63 detail missing " + id + " " + parts[k]);
      if (per100) need(h.indexOf('data-p100="kcal"') >= 0 && h.indexOf(per100[0]) >= 0 && h.indexOf(per100[1]) >= 0, "v63 per100 missing " + id);
      else need(h.indexOf('id="per100"') < 0, "v63 unconfirmed item should have no per100 " + id);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    openCheck("nongshim-shin-ramyun-haemul-eomuk", ["550", "1,780", "1,538", "2026.11.30", "에드워드 리"], ["426", "1,380"]);
    openCheck("gs25-ghwahchun-aju-maeun-jjamppong", ["501", "1,730", "1,850", "2012.10"], ["455", "1,573"]);
    openCheck("gs25-hong-ramyeon-maeun-cheese-bokkeum", ["495", "1,160", "1,800", "2014.09.26"], ["416", "975"]);
    openCheck("gs25-ghwahchun-jjajang-gopbaei-cup", ["745", "1,230", "1,800"], ["324", "535"]);
    openCheck("seven-premium-okura-mekabu-katsuokombu-udon", ["222", "1,572", "158엔", "2027.01.08"], ["352", "2,495"]);
    openCheck("lawson-yoshimuraya-tonkotsu-shoyu", ["393", "3,655", "348엔", "2025.03.18"], ["348", "3,235"]);
    openCheck("lawson-wakamusha-tokunou-umakara-tori-taiwan", ["551", "2,712", "319엔", "2018.07.24"], ["483", "2,379"]);
    openCheck("lawson-sapporo-ebisoba-ichigen-ebimiso", ["521", "2,672", "319엔", "2025.09.02"], ["465", "2,386"]);
    openCheck("famima-niboshimania-kake-niboshi-soba", ["378", "2,712", "298엔"], ["329", "2,358"]);
    openCheck("tw-ttl-huadiao-chicken-noodle-bowl", ["537", "2,536", "NT$49", "2013"], ["269", "1,268"]);
    openCheck("tw-unipresident-shiaoguang-spicy-mushroom-bag", ["92g", "NT$49", "미확인"], null);
    openCheck("tw-unipresident-rouzao-flavor-bag", ["417", "1,632", "NT$16", "미확인"], ["491", "1,920"]);
    openCheck("mama-thai-connext-pad-thai-90g", ["90g", "HK$12", "미확인"], null);
    openCheck("nissin-us-cup-noodles-stir-fry-sweet-chili", ["$1.49", "370", "1,130"], ["451", "1,378"]);
    /* 사전: v63 신규 이름 14종 × 5언어 · 새 브랜드 패밀리마트 · 한글 누출 0 */
    var nm = window.RAMEN_I18N.names, br = window.RAMEN_I18N.brands, langs = ["zh", "ja", "th", "vi", "es"];
    for (var i2 = 0; i2 < ids.length; i2++) {
      need(nm[ids[i2]], "v63 name translation missing: " + ids[i2]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i2]][langs[l]], "v63 name lang missing: " + ids[i2] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i2]][langs[l]]), "v63 name Korean leak: " + ids[i2] + "." + langs[l]);
      }
    }
    need(br["패밀리마트"], "v63 brand translation missing: 패밀리마트");
    for (var l2 = 0; l2 < langs.length; l2++) {
      need(br["패밀리마트"][langs[l2]] && !/[\uac00-\ud7a3]/.test(br["패밀리마트"][langs[l2]]), "v63 brand lang bad: " + langs[l2]);
    }
    /* 외국어 상세 이름·설명 한글 누출 0 (신규 4종 표본, 6개 언어) */
    var dIds = ["nongshim-shin-ramyun-haemul-eomuk", "seven-premium-okura-mekabu-katsuokombu-udon", "tw-ttl-huadiao-chicken-noodle-bowl", "nissin-us-cup-noodles-stir-fry-sweet-chili"];
    var dLangs = ["en", "zh", "ja", "th", "vi", "es"];
    for (var di = 0; di < dLangs.length; di++) {
      document.dispatch("click", q('[data-lang="' + dLangs[di] + '"]'));
      for (var dj = 0; dj < dIds.length; dj++) {
        document.dispatch("click", q('[data-open="' + dIds[dj] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        if (dLangs[di] !== "en") need(box.indexOf(nm[dIds[dj]][dLangs[di]].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, dLangs[di] + " v63 translated name missing " + dIds[dj]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, dLangs[di] + " v63 desc block missing " + dIds[dj]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), dLangs[di] + " v63 desc Korean leak " + dIds[dj] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 4).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v63Top5RowP100", function () {
    /* v63: ‘나만의 TOP 5’ 각 행 100g당 지표 칩 — 정상/나트륨 null 칼로리만/PER100 없음 생략/7개국어 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="top5"]'));
    function clearTop5() {
      if (q("#t5Clear") && q("#t5Clear").disabled !== true && (window.localStorage.getItem("ramenDex:v3") || "").indexOf("\"top5\":[") >= 0) document.dispatch("click", q("#t5Clear"));
      var st = JSON.parse(window.localStorage.getItem("ramenDex:v3") || "{}");
      if (st.top5 && st.top5.length) document.dispatch("click", q("#t5Clear"));
    }
    function addPick(id) {
      if (!q('[data-t5pick="' + id + '"]')) document.dispatch("click", q("#t5Add"));
      var b = q('[data-t5pick="' + id + '"]');
      need(b, "v63 t5 pick missing " + id);
      document.dispatch("click", b);
    }
    function closePicker() { if (q("#t5PickClose") && q("#t5PickClose").offsetParent !== null) document.dispatch("click", q("#t5PickClose")); }
    function rowOf(html, id) {
      var i = html.indexOf('data-t5row="' + id + '"');
      if (i < 0) return "";
      var st = html.lastIndexOf('<div class="t5-row', i);
      var en = html.indexOf('<div class="t5-row', i + 10);
      return html.slice(st, en < 0 ? html.length : en);
    }
    var KT = 398, NT = 1613;
    function dTxt(v, avg) { var d = Math.round((v - avg) / avg * 100); return d === 0 ? "±0%" : (d > 0 ? "+" : "") + d + "%"; }
    clearTop5();
    addPick("seven-select-squid-alive-bokkeum-myeon");
    addPick("mishi-eolkeun-cup");
    addPick("cu-ganjjamppong-bokkeum-noodle");
    closePicker();
    var tl = String(q("#t5List").innerHTML);
    var r1 = rowOf(tl, "seven-select-squid-alive-bokkeum-myeon");
    need(!!r1 && r1.indexOf('data-t5rowp100="1"') >= 0, "v63 t5 row1 chip missing: " + r1.slice(0, 500));
    need(r1.indexOf('<span class="t5-row-p100-t">100g당</span>') >= 0, "v63 t5 row1 100g label missing");
    need(r1.indexOf('data-t5rowp100="kcal"><b>402</b>kcal') >= 0 && r1.indexOf(dTxt(402, KT)) >= 0, "v63 t5 row1 kcal chip wrong: " + r1.slice(0, 700));
    need(r1.indexOf('data-t5rowp100="na"><b>1,140</b>mg') >= 0 && r1.indexOf(dTxt(1140, NT)) >= 0 && r1.indexOf("t5-row-p100-sep") >= 0, "v63 t5 row1 na chip wrong: " + r1.slice(0, 800));
    need(r1.indexOf('class="t5-sub"') >= 0 && r1.indexOf('class="t5-sub"') < r1.indexOf("t5-row-p100") && r1.indexOf("t5-row-p100") < r1.indexOf('class="t5-btns"'), "v63 t5 chip not inside t5-main after sub: " + r1.slice(0, 500));
    var r2 = rowOf(tl, "mishi-eolkeun-cup");
    need(!!r2 && r2.indexOf('data-t5rowp100="kcal"><b>338</b>kcal') >= 0 && r2.indexOf(dTxt(338, KT)) >= 0, "v63 t5 row2 kcal chip wrong: " + r2.slice(0, 700));
    need(r2.indexOf('data-t5rowp100="na"') < 0 && r2.indexOf("t5-row-p100-sep") < 0, "v63 t5 row2 sodium-null should be kcal only: " + r2.slice(0, 700));
    var r3 = rowOf(tl, "cu-ganjjamppong-bokkeum-noodle");
    need(!!r3 && r3.indexOf("t5-row-p100") < 0, "v63 t5 row3 no-PER100 chip should be omitted: " + r3.slice(0, 500));
    need(q("#t5P100") && String(q("#t5P100").innerHTML).indexOf('data-t5p100="kcal"') >= 0, "v63 t5 summary row broken");
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      var lr = rowOf(String(q("#t5List").innerHTML), "seven-select-squid-alive-bokkeum-myeon");
      need(lr.indexOf('<span class="t5-row-p100-t">' + sLang[code] + "</span>") >= 0, code + " v63 t5 row chip label missing: " + lr.slice(0, 500));
      var ci = lr.indexOf("t5-row-p100");
      var cs = ci < 0 ? "" : lr.slice(ci - 30, ci + 380);
      need(cs.length > 40 && !/[\uac00-\ud7a3]/.test(cs), code + " v63 t5 row chip Korean leak: " + (cs.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 4).join(","));
      need(cs.indexOf("402") >= 0 && cs.indexOf("1,140") >= 0, code + " v63 t5 row chip numbers missing");
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    clearTop5();
    document.dispatch("click", q('[data-tab="dex"]'));
  });


  step("v64Items", function () {
    /* v64: 신규 13종(국내 4 + 일본 4 + 해외 5) · 총 847종(+승인 1=848) · 거래 통화·미확인 항목 */
    document.dispatch("click", q('[data-lang="ko"]'));
    var sb = q("#q"); if (sb) { sb.value = ""; document.dispatch("input", sb); }
    document.dispatch("click", q('[data-filter="all"]'));
    if (q("#filterReset") && q("#filterReset").hidden === false) document.dispatch("click", q("#filterReset"));
    document.dispatch("click", q('[data-tab="dex"]'));
    var grid = String(q("#grid").innerHTML);
    var total = grid.split("data-open=").length - 1;
    need(total === 848, "v64 catalog total " + total);
    var ids = ["gs25-imat-iya-ramyeon", "gs25-real-price-beef-ramyeon", "nongshim-corn-cheese-myeon", "nongshim-mini-cup-katsuo-udon", "myojo-ippeichan-tarutaru-ebifry", "myojo-bekkaku-megami-nagoya-taiwan", "myojo-hanryu-gekikara-carbo", "myojo-ippeichan-kogashi-garlic-tamari", "vedan-weiweimian-malatang", "weilih-zhenshuang-garlic-shrimp", "mama-oriental-kitchen-chilli-carbonara", "nissin-hk-cup-noodle-tom-yum-goong", "haohao-premium-tom-chua-cay-vn"];
    for (var i = 0; i < ids.length; i++) {
      need(q('[data-open="' + ids[i] + '"]'), "missing v64 item " + ids[i]);
      need(grid.indexOf('src="images/' + ids[i] + '.jpg"') >= 0, "v64 poster not local: " + ids[i]);
    }
    need(String(q("#footNote").textContent || "").indexOf("v64") >= 0, "footNote not v64");
    need(String(q("#distBadge").textContent || "").indexOf("800종 돌파") >= 0, "distBadge not 800");
    function openCheck(id, parts, per100) {
      document.dispatch("click", q('[data-open="' + id + '"]'));
      var h = String(q("#sheetInner").innerHTML);
      for (var k = 0; k < parts.length; k++) need(h.indexOf(parts[k]) >= 0, "v64 detail missing " + id + " " + parts[k]);
      if (per100) need(h.indexOf('data-p100="kcal"') >= 0 && h.indexOf(per100[0]) >= 0 && h.indexOf(per100[1]) >= 0, "v64 per100 missing " + id);
      else need(h.indexOf('id="per100"') < 0, "v64 unconfirmed item should have no per100 " + id);
      document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
    }
    openCheck("gs25-imat-iya-ramyeon", ["495", "1,810", "1,800", "2025.05"], ["450", "1,645"]);
    openCheck("gs25-real-price-beef-ramyeon", ["445", "1,680", "550", "2024.10.19"], ["424", "1,600"]);
    openCheck("nongshim-corn-cheese-myeon", ["480", "1,030", "1,600", "2019.05.27"], ["462", "990"]);
    openCheck("nongshim-mini-cup-katsuo-udon", ["200", "1,010", "700", "2018.12.27"], ["465", "2,349"]);
    openCheck("myojo-ippeichan-tarutaru-ebifry", ["791", "2,987", "358엔", "2026.11.09"], ["439", "1,659"]);
    openCheck("myojo-bekkaku-megami-nagoya-taiwan", ["399", "2,830", "336엔", "2026.09.07"], ["384", "2,721"]);
    openCheck("myojo-hanryu-gekikara-carbo", ["418", "1,847", "261엔", "2026.09.14"], ["445", "1,965"]);
    openCheck("myojo-ippeichan-kogashi-garlic-tamari", ["493", "1,611", "252엔", "2026.09.21"], ["448", "1,465"]);
    openCheck("vedan-weiweimian-malatang", ["365", "1,789", "NT$14", "2026.07.17"], ["456", "2,236"]);
    openCheck("weilih-zhenshuang-garlic-shrimp", ["75g", "NT$15", "미확인"], null);
    openCheck("mama-oriental-kitchen-chilli-carbonara", ["390", "1,250", "฿15", "미확인"], ["459", "1,471"]);
    openCheck("nissin-hk-cup-noodle-tom-yum-goong", ["314", "2,176", "HK$8", "2014.08.18"], ["424", "2,941"]);
    openCheck("haohao-premium-tom-chua-cay-vn", ["361", "1,786", "8,200₫", "2025.11"], ["420", "2,077"]);
    /* 사전: v64 신규 이름 13종 × 5언어 · 한글 누출 0 (새 제조사 없음) */
    var nm = window.RAMEN_I18N.names, langs = ["zh", "ja", "th", "vi", "es"];
    for (var i2 = 0; i2 < ids.length; i2++) {
      need(nm[ids[i2]], "v64 name translation missing: " + ids[i2]);
      for (var l = 0; l < langs.length; l++) {
        need(nm[ids[i2]][langs[l]], "v64 name lang missing: " + ids[i2] + "." + langs[l]);
        need(!/[\uac00-\ud7a3]/.test(nm[ids[i2]][langs[l]]), "v64 name Korean leak: " + ids[i2] + "." + langs[l]);
      }
    }
    /* 외국어 상세 이름·설명 한글 누출 0 (신규 4종 표본, 6개 언어) */
    var dIds = ["gs25-imat-iya-ramyeon", "myojo-ippeichan-tarutaru-ebifry", "vedan-weiweimian-malatang", "nissin-hk-cup-noodle-tom-yum-goong"];
    var dLangs = ["en", "zh", "ja", "th", "vi", "es"];
    for (var di = 0; di < dLangs.length; di++) {
      document.dispatch("click", q('[data-lang="' + dLangs[di] + '"]'));
      for (var dj = 0; dj < dIds.length; dj++) {
        document.dispatch("click", q('[data-open="' + dIds[dj] + '"]'));
        var box = String(q("#sheetInner").innerHTML);
        if (dLangs[di] !== "en") need(box.indexOf(nm[dIds[dj]][dLangs[di]].replace(/&/g, "&amp;").replace(/'/g, "&#39;")) >= 0, dLangs[di] + " v64 translated name missing " + dIds[dj]);
        var dseg = /<p class="d-desc">([\s\S]*?)<\/p>/.exec(box);
        need(dseg && dseg[1].length > 10, dLangs[di] + " v64 desc block missing " + dIds[dj]);
        need(!/[\uac00-\ud7a3]/.test(dseg[1]), dLangs[di] + " v64 desc Korean leak " + dIds[dj] + ": " + (dseg[1].match(/[\uac00-\ud7a3]+/g) || []).slice(0, 4).join(","));
        document.dispatch("click", q("#sheetInner").querySelector(".d-close"));
      }
      document.dispatch("click", q('[data-lang="ko"]'));
    }
  });

  step("v64Top5PickerP100", function () {
    /* v64: ‘나만의 TOP 5’ 담기 선택창 후보 행 100g당 지표 칩 — 정상/나트륨 null 칼로리만/PER100 없음 생략/신규 종/7개국어 */
    document.dispatch("click", q('[data-lang="ko"]'));
    document.dispatch("click", q('[data-tab="top5"]'));
    function clearTop5() {
      if (q("#t5Clear") && q("#t5Clear").disabled !== true && (window.localStorage.getItem("ramenDex:v3") || "").indexOf("\"top5\":[") >= 0) document.dispatch("click", q("#t5Clear"));
      var st = JSON.parse(window.localStorage.getItem("ramenDex:v3") || "{}");
      if (st.top5 && st.top5.length) document.dispatch("click", q("#t5Clear"));
    }
    function openPicker() { if (q("#t5Picker") && q("#t5Picker").hidden) document.dispatch("click", q("#t5Add")); }
    function closePicker() { if (q("#t5PickClose") && q("#t5PickClose").offsetParent !== null) document.dispatch("click", q("#t5PickClose")); }
    function pkRow(html, id) {
      var i = html.indexOf('data-t5pick="' + id + '"');
      if (i < 0) return "";
      var st = html.lastIndexOf('<button class="t5-pk"', i);
      var en = html.indexOf('</button>', i);
      return html.slice(st, en < 0 ? html.length : en + 9);
    }
    var KT = 398, NT = 1613;
    function dTxt(v, avg) { var d = Math.round((v - avg) / avg * 100); return d === 0 ? "±0%" : (d > 0 ? "+" : "") + d + "%"; }
    clearTop5();
    openPicker();
    var ph = String(q("#t5PickerList").innerHTML);
    need(ph.indexOf('data-t5pick="gs25-imat-iya-ramyeon"') >= 0, "v64 picker row missing new item");
    var r1 = pkRow(ph, "seven-select-squid-alive-bokkeum-myeon");
    need(!!r1 && r1.indexOf('data-t5pkp100="1"') >= 0, "v64 picker row1 chip missing: " + r1.slice(0, 600));
    need(r1.indexOf('<span class="t5-pk-p100-t">100g당</span>') >= 0, "v64 picker row1 100g label missing");
    need(r1.indexOf('data-t5pkp100="kcal"><b>402</b>kcal') >= 0 && r1.indexOf(dTxt(402, KT)) >= 0, "v64 picker row1 kcal chip wrong: " + r1.slice(0, 800));
    need(r1.indexOf('data-t5pkp100="na"><b>1,140</b>mg') >= 0 && r1.indexOf(dTxt(1140, NT)) >= 0 && r1.indexOf("t5-pk-p100-sep") >= 0, "v64 picker row1 na chip wrong: " + r1.slice(0, 900));
    need(r1.indexOf('class="t5-pk-sub"') >= 0 && r1.indexOf('class="t5-pk-sub"') < r1.indexOf("t5-pk-p100") && r1.indexOf("t5-pk-p100") < r1.indexOf('class="t5-pk-add"'), "v64 picker chip not inside t5-pk-main after sub: " + r1.slice(0, 600));
    need(r1.indexOf('class="t5-pk-main"') >= 0 && r1.indexOf('class="t5-pk-main"') < r1.indexOf("t5-pk-p100"), "v64 picker chip outside t5-pk-main: " + r1.slice(0, 600));
    var r2 = pkRow(ph, "mishi-eolkeun-cup");
    need(!!r2 && r2.indexOf('data-t5pkp100="kcal"><b>338</b>kcal') >= 0 && r2.indexOf(dTxt(338, KT)) >= 0, "v64 picker row2 kcal chip wrong: " + r2.slice(0, 800));
    need(r2.indexOf('data-t5pkp100="na"') < 0 && r2.indexOf("t5-pk-p100-sep") < 0, "v64 picker row2 sodium-null should be kcal only: " + r2.slice(0, 800));
    var r3 = pkRow(ph, "cu-ganjjamppong-bokkeum-noodle");
    need(!!r3 && r3.indexOf("t5-pk-p100") < 0, "v64 picker row3 no-PER100 chip should be omitted: " + r3.slice(0, 600));
    var rn = pkRow(ph, "gs25-imat-iya-ramyeon");
    need(!!rn && rn.indexOf('data-t5pkp100="kcal"><b>450</b>kcal') >= 0 && rn.indexOf('data-t5pkp100="na"><b>1,645</b>mg') >= 0 && rn.indexOf(dTxt(450, KT)) >= 0 && rn.indexOf(dTxt(1645, NT)) >= 0, "v64 picker new-item chip wrong: " + rn.slice(0, 800));
    var sLang = {en: "per 100 g", zh: "每100克", ja: "100gあたり", th: "ต่อ 100 กรัม", vi: "Mỗi 100 g", es: "Por 100 g"};
    for (var code in sLang) {
      if (!sLang.hasOwnProperty(code)) continue;
      document.dispatch("click", q('[data-lang="' + code + '"]'));
      openPicker();
      var lph = String(q("#t5PickerList").innerHTML);
      var lr = pkRow(lph, "seven-select-squid-alive-bokkeum-myeon");
      need(lr.indexOf('<span class="t5-pk-p100-t">' + sLang[code] + "</span>") >= 0, code + " v64 picker chip label missing: " + lr.slice(0, 700));
      var ci = lr.indexOf("t5-pk-p100");
      var cs = ci < 0 ? "" : lr.slice(ci - 30, ci + 420);
      need(cs.length > 40 && !/[\uac00-\ud7a3]/.test(cs), code + " v64 picker chip Korean leak: " + (cs.match(/[\uac00-\ud7a3]+/g) || []).slice(0, 4).join(","));
      need(cs.indexOf("402") >= 0 && cs.indexOf("1,140") >= 0, code + " v64 picker chip numbers missing");
      closePicker();
      document.dispatch("click", q('[data-lang="ko"]'));
    }
    closePicker();
    clearTop5();
    document.dispatch("click", q('[data-tab="dex"]'));
  });

  R.info.adminVisible = !q("#openAdmin").hidden;
  R.info.pending = (store().pending || []).length;
  globalThis.__RESULT2 = JSON.stringify(R);
})();
