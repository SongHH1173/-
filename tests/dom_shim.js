/* =========================================================
   QuickJS 테스트용 최소 DOM 셰임
   - index.html의 id / data-* 버튼을 실제 요소처럼 만들고
   - innerHTML에 쓰인 마크업을 파싱해 자식 요소(dataset·closest 포함)를 만든다
   실제 브라우저가 아니므로 레이아웃·CSS는 다루지 않는다.
   ========================================================= */
(function () {
  var ID_LIST = JSON.parse(__IDS__);
  var BTN_LIST = JSON.parse(__BTNS__);
  var ALL = [];
  var BTN_LIST_ELS = [];

  function camel(s) { return s.replace(/-([a-z])/g, function (_, c) { return c.toUpperCase(); }); }

  function El(tag, attrs) {
    this.tag = String(tag || "div").toLowerCase();
    this.attrs = attrs || {};
    this.children = [];
    this.parentNode = null;
    this._html = "";
    this._text = "";
    this._hidden = false;
    this.value = "";
    this.checked = false;
    this.disabled = false;
    this.style = {};
    this.dataset = {};
    this.handlers = {};
    this._classes = {};
    var self = this;
    var cls = this.attrs["class"] || "";
    String(cls).split(/\s+/).forEach(function (c) { if (c) self._classes[c] = 1; });
    Object.keys(this.attrs).forEach(function (k) {
      if (k.indexOf("data-") === 0) self.dataset[camel(k.slice(5))] = self.attrs[k];
    });
    this.classList = {
      add: function (c) { self._classes[c] = 1; },
      remove: function (c) { delete self._classes[c]; },
      contains: function (c) { return !!self._classes[c]; },
      toggle: function (c, on) {
        if (on === undefined) on = !self._classes[c];
        if (on) self._classes[c] = 1; else delete self._classes[c];
        return !!on;
      }
    };
  }
  Object.defineProperty(El.prototype, "id", {
    get: function () { return this.attrs.id || ""; },
    set: function (v) { this.attrs.id = String(v); }
  });
  Object.defineProperty(El.prototype, "tagName", {
    get: function () { return this.tag.toUpperCase(); }
  });
  El.prototype.addEventListener = function (type, fn) {
    (this.handlers[type] = this.handlers[type] || []).push(fn);
  };
  El.prototype.removeEventListener = function () {};
  El.prototype.setAttribute = function (k, v) {
    this.attrs[k] = String(v);
    if (k.indexOf("data-") === 0) this.dataset[camel(k.slice(5))] = String(v);
    if (k === "hidden") this._hidden = true;
  };
  El.prototype.getAttribute = function (k) {
    return this.attrs[k] === undefined ? null : this.attrs[k];
  };
  El.prototype.hasAttribute = function (k) { return this.attrs[k] !== undefined; };
  El.prototype.focus = function () {};
  El.prototype.blur = function () {};
  El.prototype.click = function () {
    var ev = { target: this, preventDefault: function () {}, stopPropagation: function () {}, key: "", type: "click" };
    var list = (this.handlers.click || []).slice();
    list.forEach(function (f) { f(ev); });
  };
  El.prototype.getBoundingClientRect = function () {
    return { top: 0, left: 0, right: 0, bottom: 0, width: 0, height: 0 };
  };
  El.prototype.scrollTo = function () {};
  El.prototype.appendChild = function (child) {
    child.parentNode = this;
    this.children.push(child);
    return child;
  };
  El.prototype.removeChild = function (child) {
    var i = this.children.indexOf(child);
    if (i >= 0) this.children.splice(i, 1);
  };
  El.prototype.contains = function (node) {
    var p = node;
    while (p) { if (p === this) return true; p = p.parentNode; }
    return false;
  };
  El.prototype.querySelector = function (sel) { return queryOne(this, sel); };
  El.prototype.querySelectorAll = function (sel) { return queryAll(this, sel); };
  El.prototype.matches = function (sel) { return matches(this, sel); };
  El.prototype.closest = function (sel) {
    var p = this;
    while (p) {
      if (p.tag && matches(p, sel)) return p;
      p = p.parentNode;
    }
    return null;
  };
  Object.defineProperty(El.prototype, "innerHTML", {
    get: function () { return this._html; },
    set: function (v) {
      this._html = String(v == null ? "" : v);
      this.children = [];
      this._gen = (this._gen || 0) + 1;
      parseInto(this, this._html, this._gen);
    }
  });
  Object.defineProperty(El.prototype, "textContent", {
    get: function () { return this._text || (this._html ? stripTags(this._html) : ""); },
    set: function (v) { this._text = String(v == null ? "" : v); this._html = this._text; }
  });
  Object.defineProperty(El.prototype, "hidden", {
    get: function () { return !!this._hidden; },
    set: function (v) { this._hidden = !!v; }
  });
  Object.defineProperty(El.prototype, "className", {
    get: function () { return Object.keys(this._classes).join(" "); },
    set: function (v) { var self = this; this._classes = {}; String(v).split(/\s+/).forEach(function (c) { if (c) self._classes[c] = 1; }); }
  });

  function stripTags(s) { return String(s).replace(/<[^>]*>/g, ""); }

  function parseAttrs(text) {
    var out = {};
    var re = /([\w:-]+)(?:="([^"]*)")?/g;
    var m;
    while ((m = re.exec(text || ""))) {
      if (!m[1]) continue;
      out[m[1]] = m[2] === undefined ? "" : m[2];
    }
    return out;
  }

  var VOID = {
    img: 1, br: 1, input: 1, hr: 1, meta: 1, link: 1, source: 1, area: 1, col: 1,
    embed: 1, track: 1, wbr: 1, path: 1, circle: 1, stop: 1, ellipse: 1, line: 1,
    polyline: 1, polygon: 1, rect: 1, use: 1
  };

  var IDX = {};
  function parseInto(root, html, gen) {
    var re = /<(\/?)([a-zA-Z][\w:-]*)([^>]*?)(\/?)>/g;
    var stack = [root];
    var m;
    while ((m = re.exec(html))) {
      var closing = m[1] === "/";
      var tag = m[2].toLowerCase();
      var attrs = parseAttrs(m[3]);
      var selfClose = m[4] === "/";
      if (closing) {
        if (stack.length > 1) stack.pop();
        continue;
      }
      var el = new El(tag, attrs);
      el._owner = root;
      el._gen = gen;
      var parent = stack[stack.length - 1];
      el.parentNode = parent;
      parent.children.push(el);
      if (attrs["data-open"] !== undefined && attrs["data-open"] !== "") IDX["data-open\u0001" + attrs["data-open"]] = el;
      else if (attrs["data-cmp"] !== undefined && attrs["data-cmp"] !== "") IDX["data-cmp\u0001" + attrs["data-cmp"]] = el;
      if (!selfClose && !VOID[tag]) stack.push(el);
    }
  }

  function matches(el, sel) {
    if (!el || !el.tag) return false;
    sel = String(sel || "").trim();
    if (!sel) return false;
    if (sel.charAt(0) === "#") return el.attrs.id === sel.slice(1);
    if (sel.charAt(0) === ".") return !!el._classes[sel.slice(1)];
    var m = /^\[([\w-]+)(?:=["']([^"']*)["'])?\]$/.exec(sel);
    if (m) {
      var v = el.attrs[m[1]];
      if (v === undefined && m[1].indexOf("data-") === 0) v = el.dataset[camel(m[1].slice(5))];
      return m[2] === undefined ? v !== undefined : String(v) === m[2];
    }
    if (sel.indexOf(":") >= 0) return false;
    return el.tag === sel.toLowerCase();
  }

  function walk(root, fn) {
    var kids = root.children || [];
    for (var i = 0; i < kids.length; i++) {
      fn(kids[i]);
      walk(kids[i], fn);
    }
  }
  function queryAll(root, sel) {
    var out = [];
    walk(root, function (el) { if (matches(el, sel)) out.push(el); });
    return out;
  }
  function queryOne(root, sel) {
    var all = queryAll(root, sel);
    return all.length ? all[0] : null;
  }

  /* ---------- document ---------- */
  var BY_ID = {};
  function byId(id) { return BY_ID[id] || null; }

  ID_LIST.forEach(function (id) {
    var el = new El("div", { id: id });
    if (/^(tabDex|tabRank|tabTop5|tabPrice|tabOlympics|tabPetition)$/.test(id)) el.tag = "span";
    BY_ID[id] = el;
  });
  // 화면에 실제로 존재하는 루트 요소들
  ["app", "tabs", "chips", "grid", "rankList", "priceList", "petList", "t5List", "olyHome", "olyPlay", "olyWin", "olyHist", "toast", "sheet", "sheetInner", "reportSheet", "reportInner", "adminSheet", "adminInner", "authSheet", "authInner"].forEach(function (id) {
    if (!BY_ID[id]) BY_ID[id] = new El("div", { id: id });
  });
  // data-* 버튼(언어·탭·기간·형태)
  BTN_LIST.forEach(function (b) {
    var el = new El(b.tag || "button", b.attrs || {});
    el.parentNode = null;
    if (b.attrs && b.attrs.id && !BY_ID[b.attrs.id]) BY_ID[b.attrs.id] = el;
    BTN_LIST_ELS.push(el);
  });

  var TOP = Object.keys(BY_ID).map(function (k) { return BY_ID[k]; }).concat(BTN_LIST_ELS);

  function topLevelAll() {
    var out = [];
    TOP.forEach(function (el) { out.push(el); walk(el, function (c) { out.push(c); }); });
    return out;
  }
  function globalQueryAll(sel) {
    var out = [];
    topLevelAll().forEach(function (el) { if (matches(el, sel)) out.push(el); });
    return out;
  }

  var docHandlers = {};
  var documentEl = new El("html", {});
  documentEl.readyState = "complete";
  documentEl.documentElement = new El("html", {});
  documentEl.documentElement.lang = "ko";
  documentEl.body = new El("body", {});
  documentEl.head = new El("head", {});
  documentEl.title = "라면도감";
  documentEl.activeElement = null;
  documentEl.addEventListener = function (type, fn) {
    (docHandlers[type] = docHandlers[type] || []).push(fn);
  };
  documentEl.querySelector = function (sel) {
    if (sel && sel.charAt(0) === "#") {
      var hit = byId(sel.slice(1));
      return hit || (globalQueryAll(sel)[0] || null);
    }
    if (sel && sel.charAt(0) === "[") {
      var mm = /^\[(data-open|data-cmp)="([^"]*)"\]$/.exec(sel);
      if (mm) {
        var c = IDX[mm[1] + "\u0001" + mm[2]];
        var o = c && c._owner;
        if (c && o && o._gen === c._gen && TOP.indexOf(o) >= 0) return c;
      }
    }
    return globalQueryAll(sel)[0] || null;
  };
  documentEl.querySelectorAll = function (sel) { return globalQueryAll(sel); };
  documentEl.getElementById = function (id) { return byId(id); };
  documentEl.createElement = function (tag) { return new El(tag, {}); };
  documentEl.dispatch = function (type, el) {
    var ev = { target: el, preventDefault: function () {}, stopPropagation: function () {}, key: "", type: type };
    var node = el;
    /* documentEl(=html)까지 올라가면 멈춘다. 여기서 멈추지 않으면 document 리스너가
       두 번 불려 토글 버튼이 제자리로 돌아간다. */
    while (node && node !== documentEl) {
      var hs = node.handlers && node.handlers[type];
      if (hs) hs.slice().forEach(function (f) { f(ev); });
      node = node.parentNode;
    }
    if (docHandlers[type]) docHandlers[type].slice().forEach(function (f) { f(ev); });
  };
  documentEl.dispatchKey = function (key, el) {
    var ev = {
      target: el, preventDefault: function () {}, stopPropagation: function () {},
      key: key, type: "keydown", matches: function (s) { return matches(el, s); }
    };
    var node = el;
    while (node && node !== documentEl) {
      var hs = node.handlers && node.handlers.keydown;
      if (hs) hs.slice().forEach(function (f) { f(ev); });
      node = node.parentNode;
    }
    if (docHandlers.keydown) docHandlers.keydown.slice().forEach(function (f) { f(ev); });
  };
  documentEl.handlers = docHandlers;

  // 실제 index.html 구조에서 시트 내부는 시트의 자식이다 (이벤트 버블링 경로)
  [["sheetInner", "sheet"], ["reportInner", "reportSheet"], ["adminInner", "adminSheet"], ["authInner", "authSheet"], ["fbInner", "fbSheet"]].forEach(function (pair) {
    if (BY_ID[pair[0]] && BY_ID[pair[1]]) BY_ID[pair[0]].parentNode = BY_ID[pair[1]];
  });
  ["sheet", "reportSheet", "adminSheet", "authSheet", "fbSheet", "toast", "app"].forEach(function (id) {
    if (BY_ID[id]) BY_ID[id].parentNode = documentEl.body;
  });
  documentEl.body.parentNode = documentEl;


  /* ---------- localStorage ---------- */
  var LS = {};
  var localStorage = {
    getItem: function (k) { return LS[k] === undefined ? null : LS[k]; },
    setItem: function (k, v) { LS[k] = String(v); },
    removeItem: function (k) { delete LS[k]; },
    clear: function () { LS = {}; },
    key: function (i) { return Object.keys(LS)[i] || null; },
    get length() { return Object.keys(LS).length; }
  };

  /* ---------- window ---------- */
  var win = {
    document: documentEl,
    localStorage: localStorage,
    location: { origin: "http://localhost:3000", pathname: "/", href: "http://localhost:3000/", hash: "" },
    navigator: { onLine: true, userAgent: "quickjs-test" },
    confirm: function () { return true; },
    alert: function () {},
    scrollTo: function () {},
    setTimeout: function () { return 0; },
    clearTimeout: function () {},
    setInterval: function () { return 0; },
    clearInterval: function () {},
    console: { log: function () {}, warn: function () {}, error: function () {} },
    addEventListener: function () {},
    Promise: Promise,
    JSON: JSON,
    Math: Math,
    Date: Date
  };
  win.window = win;
  win.self = win;

  globalThis.window = win;
  globalThis.document = documentEl;
  globalThis.localStorage = localStorage;
  globalThis.navigator = win.navigator;
  globalThis.location = win.location;
  globalThis.confirm = win.confirm;
  globalThis.scrollTo = function () {};
  globalThis.setTimeout = win.setTimeout;
  globalThis.clearTimeout = win.clearTimeout;
  globalThis.setInterval = win.setInterval;
  globalThis.clearInterval = win.clearInterval;
  globalThis.console = win.console;
  globalThis.alert = function () {};
  globalThis.__BY_ID = BY_ID;
  globalThis.__ALL = ALL;
  globalThis.__BTN = BTN_LIST_ELS;
  globalThis.__LS = LS;
  globalThis.__DOC = documentEl;

  /* 결정적 난수/시계 (v8과 v9를 같은 조건에서 비교) */
  var seed = 12345;
  Math.random = function () {
    seed = (seed * 1103515245 + 12345) & 0x7fffffff;
    return seed / 0x7fffffff;
  };
  var clock = 1700000000000;
  var realNow = Date.now;
  Date.now = function () { clock += 1000; return clock; };
})();
