/* =========================================================
   브라우저 테스트용 가짜 Supabase 클라이언트
   - app.js가 부르는 체인(select/order/limit/eq/insert/upsert/delete/rpc)만 구현
   - 실제 네트워크 없이 클라우드 경로 전체를 실행한다
   ========================================================= */
(function () {
  var now = Date.now();
  function iso(off) { return new Date(now - (off || 0) * 1000).toISOString(); }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }

  var TASTE = {heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:3};

  var DB = {
    ramen_items: [
      { id: "a", name_ko: "테스트라면A", name_en: "Test A", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag", "cup"], poster_url: "", poster_from: "테스트몰", poster_fit: null, tone: "#C8102F",
        taste: TASTE, price: {bag: 1000, cup: 1500}, desc_ko: "A 설명", desc_en: "A desc",
        points: {ko: ["A 포인트"], en: ["A point"]}, reviews_seed: [], released_at: "2026-05-01",
        source: "seed", sort_no: 1, created_at: iso(300) },
      { id: "b", name_ko: "테스트라면B", name_en: "Test B", brand_ko: "테스트", brand_en: "Test", cat: "stir",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#17181A",
        taste: TASTE, price: {bag: 1200}, desc_ko: "B 설명", desc_en: "B desc",
        points: {ko: ["B 포인트"], en: ["B point"]}, reviews_seed: [], released_at: "2025-01-10",
        source: "seed", sort_no: 2, created_at: iso(200) },
      { id: "c", name_ko: "테스트라면C", name_en: "Test C", brand_ko: "테스트", brand_en: "Test", cat: "jjajang",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#4F311C",
        taste: TASTE, price: {bag: 900}, desc_ko: "C 설명", desc_en: "C desc",
        points: {ko: ["C 포인트"], en: ["C point"]}, reviews_seed: [], released_at: "2024-03-03",
        source: "seed", sort_no: 3, created_at: iso(100) },
      { id: "d", name_ko: "테스트라면D", name_en: "Test D", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "D 설명", desc_en: "D desc",
        points: {ko: ["D 포인트"], en: ["D point"]}, reviews_seed: [], released_at: "2023-04-01",
        source: "seed", sort_no: 4, created_at: iso(90) },
      { id: "e", name_ko: "테스트라면E", name_en: "Test E", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "E 설명", desc_en: "E desc",
        points: {ko: ["E 포인트"], en: ["E point"]}, reviews_seed: [], released_at: "2023-04-02",
        source: "seed", sort_no: 5, created_at: iso(89) },
      { id: "f", name_ko: "테스트라면F", name_en: "Test F", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "F 설명", desc_en: "F desc",
        points: {ko: ["F 포인트"], en: ["F point"]}, reviews_seed: [], released_at: "2023-04-03",
        source: "seed", sort_no: 6, created_at: iso(88) },
      { id: "g", name_ko: "테스트라면G", name_en: "Test G", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "G 설명", desc_en: "G desc",
        points: {ko: ["G 포인트"], en: ["G point"]}, reviews_seed: [], released_at: "2023-04-04",
        source: "seed", sort_no: 7, created_at: iso(87) },
      { id: "h", name_ko: "테스트라면H", name_en: "Test H", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "H 설명", desc_en: "H desc",
        points: {ko: ["H 포인트"], en: ["H point"]}, reviews_seed: [], released_at: "2023-04-05",
        source: "seed", sort_no: 8, created_at: iso(86) },
      { id: "i", name_ko: "테스트라면I", name_en: "Test I", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "I 설명", desc_en: "I desc",
        points: {ko: ["I 포인트"], en: ["I point"]}, reviews_seed: [], released_at: "2023-04-06",
        source: "seed", sort_no: 9, created_at: iso(85) },
      { id: "j", name_ko: "테스트라면J", name_en: "Test J", brand_ko: "테스트", brand_en: "Test", cat: "soup",
        formats: ["bag"], poster_url: "", poster_from: "", poster_fit: null, tone: "#215F9A",
        taste: TASTE, price: {bag: 1100}, desc_ko: "J 설명", desc_en: "J desc",
        points: {ko: ["J 포인트"], en: ["J point"]}, reviews_seed: [], released_at: "2023-04-07",
        source: "seed", sort_no: 10, created_at: iso(84) }
    ],
    ramen_reviews: [
      { id: "p1", item_id: "a", user_id: "u2", author_name: "다른사람", stars: 5, heat: 3,
        body: "이웃이 남긴 리뷰", taste: null, created_at: iso(60) },
      { id: "p2", item_id: "a", user_id: "u3", author_name: "또다른사람", stars: 4, heat: 2,
        body: "두번째 이웃 리뷰", taste: null, created_at: iso(30) }
    ],
    user_top5: [
      { user_id: "u2", item_id: "c", rank: 1, weight: 5 },
      { user_id: "u3", item_id: "c", rank: 1, weight: 5 }
    ],
    discontinued_votes: [
      { disc_id: "ibaeknyang", user_id: "u2" },
      { disc_id: "ibaeknyang", user_id: "u3" },
      { disc_id: "giseumyeon", user_id: "u2" }
    ],
    discontinued_memos: [
      { id: "m1", disc_id: "ibaeknyang", user_id: "u2", author_name: "다른사람", body: "옛날 그 맛", created_at: iso(90) }
    ],
    olympics_history: [],
    ramen_submissions: [],
    admin_users: [{ email: "admin@example.com", user_id: "admin1" }]
  };

  var USERS = {
    me: { id: "u1", email: "me@example.com", user_metadata: { full_name: "테스터" }, app_metadata: { provider: "google" } },
    admin: { id: "admin1", email: "admin@example.com", user_metadata: { full_name: "관리자" }, app_metadata: { provider: "email" } }
  };
  var session = { user: USERS.me, access_token: "fake" };
  var listeners = [];

  function setSession(s) {
    session = s;
    listeners.forEach(function (cb) { try { cb(s ? "SIGNED_IN" : "SIGNED_OUT", s); } catch (e) {} });
  }

  function isAdmin() {
    if (!session) return false;
    var uid = session.user.id, mail = String(session.user.email || "").toLowerCase();
    return DB.admin_users.some(function (a) { return a.user_id === uid || String(a.email || "").toLowerCase() === mail; });
  }

  function view(name) {
    if (name === "ramen_item_stats") return DB.ramen_items.map(function (i) {
      var rs = DB.ramen_reviews.filter(function (r) { return r.item_id === i.id; });
      var avg = rs.length ? rs.reduce(function (n, r) { return n + r.stars; }, 0) / rs.length : 0;
      return { item_id: i.id, review_count: rs.length, avg_stars: Math.round(avg * 100) / 100 };
    });
    if (name === "user_top5_weights") {
      var map = {};
      DB.user_top5.forEach(function (r) {
        var m = map[r.item_id] || (map[r.item_id] = { item_id: r.item_id, total_weight: 0, voters: 0 });
        m.total_weight += r.weight; m.voters += 1;
      });
      return Object.keys(map).map(function (k) { return map[k]; });
    }
    if (name === "discontinued_vote_counts") {
      var c = {};
      DB.discontinued_votes.forEach(function (v) { c[v.disc_id] = (c[v.disc_id] || 0) + 1; });
      return Object.keys(c).map(function (k) { return { disc_id: k, votes: c[k] }; });
    }
    return null;
  }

  function keyOf(table, row, onConflict) {
    if (onConflict) return onConflict.split(",").map(function (c) { return String(row[c.trim()]); }).join("|");
    if (table === "discontinued_votes") return row.disc_id + "|" + row.user_id;
    if (table === "user_top5") return row.user_id + "|" + row.rank;
    return String(row.id);
  }

  function exec(b) {
    var viewRows = view(b.table);
    var rows = viewRows ? viewRows.slice() : (DB[b.table] || []).slice();
    if (b.op === "select") {
      (b.filters || []).forEach(function (f) {
        rows = rows.filter(function (r) { return String(r[f[0]]) === String(f[1]); });
      });
      if (b.ord) {
        var col = b.ord[0], asc = !b.ord[1] || b.ord[1].ascending !== false;
        rows.sort(function (x, y) {
          var a = x[col], c = y[col];
          if (a === c) return 0;
          return (a > c ? 1 : -1) * (asc ? 1 : -1);
        });
      }
      if (b.lim) rows = rows.slice(0, b.lim);
      return { data: clone(rows), error: null };
    }
    if (b.op === "insert" || b.op === "upsert") {
      var list = Array.isArray(b.payload) ? b.payload : [b.payload];
      var table = DB[b.table] || (DB[b.table] = []);
      list.forEach(function (row) {
        var r = clone(row);
        if (!r.id && b.table === "ramen_submissions") r.id = "sub" + (table.length + 1);
        if (!r.created_at) r.created_at = new Date(now).toISOString();
        if (b.op === "upsert") {
          var k = keyOf(b.table, r, b.onConflict);
          var idx = -1;
          table.forEach(function (x, i) { if (keyOf(b.table, x, b.onConflict) === k) idx = i; });
          if (idx >= 0) table[idx] = r; else table.push(r);
        } else {
          table.push(r);
        }
      });
      return { data: null, error: null };
    }
    if (b.op === "delete") {
      var t = DB[b.table] || [];
      DB[b.table] = t.filter(function (r) {
        return !(b.filters || []).every(function (f) { return String(r[f[0]]) === String(f[1]); });
      });
      return { data: null, error: null };
    }
    if (b.op === "update") {
      var tt = DB[b.table] || [];
      tt.forEach(function (r) {
        if ((b.filters || []).every(function (f) { return String(r[f[0]]) === String(f[1]); })) {
          Object.keys(b.payload || {}).forEach(function (k) { r[k] = b.payload[k]; });
        }
      });
      return { data: null, error: null };
    }
    return { data: null, error: null };
  }

  function Builder(table) {
    this.table = table; this.op = "select"; this.filters = []; this.ord = null; this.lim = null;
    this.payload = null; this.onConflict = null;
  }
  Builder.prototype.select = function () { return this; };
  Builder.prototype.order = function (col, opt) { this.ord = [col, opt]; return this; };
  Builder.prototype.limit = function (n) { this.lim = n; return this; };
  Builder.prototype.eq = function (col, val) { this.filters.push([col, val]); return this; };
  Builder.prototype.insert = function (rows) { this.op = "insert"; this.payload = rows; return this; };
  Builder.prototype.upsert = function (rows, opt) {
    this.op = "upsert"; this.payload = rows; this.onConflict = opt && opt.onConflict; return this;
  };
  Builder.prototype.update = function (row) { this.op = "update"; this.payload = row; return this; };
  Builder.prototype["delete"] = function () { this.op = "delete"; return this; };
  Builder.prototype.then = function (res, rej) {
    var self = this;
    return Promise.resolve().then(function () { return exec(self); }).then(res, rej);
  };

  var client = {
    from: function (table) { return new Builder(table); },
    rpc: function (name, args) {
      return Promise.resolve().then(function () {
        if (name === "is_admin") return { data: isAdmin(), error: null };
        if (name === "approve_submission") {
          if (!isAdmin()) return { data: null, error: { message: "admin only" } };
          var sub = DB.ramen_submissions.filter(function (s) { return s.id === args.p_id && s.status === "pending"; })[0];
          if (!sub) return { data: null, error: { message: "not pending" } };
          var patch = args.p_patch || {};
          var itemId = "user-" + sub.id;
          var nameKo = (patch.name_ko && String(patch.name_ko).trim()) || sub.name;
          DB.ramen_items.push({
            id: itemId, name_ko: nameKo,
            name_en: (patch.name_en && String(patch.name_en).trim()) || nameKo,
            brand_ko: (patch.brand_ko && String(patch.brand_ko).trim()) || sub.brand || "기타",
            brand_en: (patch.brand_en && String(patch.brand_en).trim()) || sub.brand || "Other",
            cat: patch.cat || sub.cat,
            formats: (patch.formats && patch.formats.length) ? patch.formats : sub.formats,
            poster_url: patch.poster_url || sub.poster_url || sub.photo_data || "",
            poster_from: "", poster_fit: null,
            tone: "#4A4E57", taste: patch.taste || TASTE, price: patch.price || {},
            desc_ko: patch.desc_ko || sub.desc, desc_en: patch.desc_en || sub.desc,
            points: {ko: [], en: []}, reviews_seed: [], released_at: patch.released_at || sub.released_at,
            source: "submission", sort_no: 900, created_at: new Date(now).toISOString()
          });
          sub.status = "approved"; sub.item_id = itemId; sub.reviewed_by = session.user.id;
          return { data: itemId, error: null };
        }
        if (name === "update_ramen_item") {
          if (!isAdmin()) return { data: null, error: { message: "admin only" } };
          var item = DB.ramen_items.filter(function (i) { return i.id === args.p_id; })[0];
          if (!item) return { data: null, error: { message: "item not found" } };
          var p = args.p_patch || {};
          if (p.name_ko) { item.name_ko = p.name_ko; item.name_en = p.name_en || p.name_ko; }
          else if (p.name_en) item.name_en = p.name_en;
          if (p.brand_ko) { item.brand_ko = p.brand_ko; item.brand_en = p.brand_en || p.brand_ko; }
          else if (p.brand_en) item.brand_en = p.brand_en;
          if (["soup", "stir", "mix", "jjajang"].indexOf(p.cat) >= 0) item.cat = p.cat;
          if (p.formats && p.formats.length) item.formats = p.formats;
          if (typeof p.poster_url === "string") item.poster_url = p.poster_url;
          if (p.price && Object.keys(p.price).length) item.price = p.price;
          if (p.taste && Object.keys(p.taste).length) item.taste = p.taste;
          if (p.desc_ko) { item.desc_ko = p.desc_ko; item.desc_en = p.desc_en || p.desc_ko; }
          else if (p.desc_en) item.desc_en = p.desc_en;
          if (p.released_at) item.released_at = p.released_at;
          return { data: true, error: null };
        }
        if (name === "reject_submission") {
          if (!isAdmin()) return { data: null, error: { message: "admin only" } };
          DB.ramen_submissions.forEach(function (s) { if (s.id === args.p_id) s.status = "rejected"; });
          return { data: null, error: null };
        }
        return { data: null, error: { message: "unknown rpc " + name } };
      });
    },
    auth: {
      getSession: function () { return Promise.resolve({ data: { session: session }, error: null }); },
      onAuthStateChange: function (cb) {
        listeners.push(cb);
        return { data: { subscription: { unsubscribe: function () {} } } };
      },
      signInWithOAuth: function () { return Promise.resolve({ data: null, error: { message: "oauth off in test" } }); },
      signInWithOtp: function (o) { globalThis.__LAST_OTP = o; return Promise.resolve({ data: {}, error: null }); },
      signOut: function () {
        return Promise.resolve().then(function () { setSession(null); return { error: null }; });
      }
    }
  };

  window.supabase = { createClient: function () { return client; } };
  window.__FAKE = {
    db: DB,
    user: function () { return session ? session.user : null; },
    setUser: function (which) { setSession(which ? { user: USERS[which], access_token: "fake" } : null); },
    calls: [],
    reset: function () { DB.ramen_submissions = []; }
  };
})();
