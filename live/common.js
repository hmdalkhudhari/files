// Live course games: shared database layer + helpers.
// Uses Firebase Realtime Database when window.LIVE_CONFIG.firebase is set,
// otherwise a local demo store (same browser only, for rehearsal/testing).
(function () {
  const CFG = window.LIVE_CONFIG || {};
  const ROOT = 'kse/' + (CFG.room || 'course1') + '/';
  const FB = 'https://www.gstatic.com/firebasejs/10.12.2/';
  const TS_LOCAL = { '.sv': 'timestamp' };

  function localApi() {
    const KEY = 'live-db-' + ROOT;
    const bc = 'BroadcastChannel' in window ? new BroadcastChannel(KEY) : null;
    const subs = [];
    const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } };
    const split = p => (ROOT + p).split('/').filter(Boolean);
    const getAt = (tree, parts) => parts.reduce((n, k) => (n == null ? undefined : n[k]), tree);
    const fix = v => (v && typeof v === 'object' && v['.sv'] === 'timestamp') ? Date.now()
      : (v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, fix(x)])) : v);
    const write = (p, v, merge) => {
      const tree = load(), parts = split(p);
      let n = tree;
      for (let i = 0; i < parts.length - 1; i++) { if (typeof n[parts[i]] !== 'object' || n[parts[i]] === null) n[parts[i]] = {}; n = n[parts[i]]; }
      const last = parts[parts.length - 1];
      if (merge) {
        if (typeof n[last] !== 'object' || n[last] === null) n[last] = {};
        for (const [k, x] of Object.entries(v)) {
          const sub = k.split('/'); let m = n[last];
          for (let i = 0; i < sub.length - 1; i++) { if (typeof m[sub[i]] !== 'object' || m[sub[i]] === null) m[sub[i]] = {}; m = m[sub[i]]; }
          if (x === null) delete m[sub[sub.length - 1]]; else m[sub[sub.length - 1]] = fix(x);
        }
      } else if (v === null) delete n[last]; else n[last] = fix(v);
      localStorage.setItem(KEY, JSON.stringify(tree));
      notify(); if (bc) bc.postMessage(1);
    };
    const notify = () => { const tree = load(); subs.forEach(s => s.cb(clone(getAt(tree, split(s.p))))); };
    const clone = v => v === undefined ? null : JSON.parse(JSON.stringify(v));
    window.addEventListener('storage', e => { if (e.key === KEY) notify(); });
    if (bc) bc.onmessage = notify;
    return {
      mode: 'local',
      on(p, cb) { const s = { p, cb }; subs.push(s); setTimeout(() => cb(clone(getAt(load(), split(p)))), 0); return () => subs.splice(subs.indexOf(s), 1); },
      async get(p) { return clone(getAt(load(), split(p))); },
      async set(p, v) { write(p, v, false); },
      async update(p, v) { write(p, v, true); },
      push(p, v) { const k = Date.now().toString(36) + Math.random().toString(36).slice(2, 7); write(p + '/' + k, v, false); return k; },
      async remove(p) { write(p, null, false); },
      TS: TS_LOCAL,
      offset(cb) { cb(0); },
      conn(cb) { cb(true); },
    };
  }

  async function firebaseApi() {
    const { initializeApp } = await import(FB + 'firebase-app.js');
    const d = await import(FB + 'firebase-database.js');
    const app = initializeApp(CFG.firebase);
    const rdb = d.getDatabase(app);
    const R = p => d.ref(rdb, ROOT + p);
    return {
      mode: 'firebase',
      on(p, cb) { return d.onValue(R(p), s => cb(s.val())); },
      async get(p) { return (await d.get(R(p))).val(); },
      set(p, v) { return d.set(R(p), v); },
      update(p, v) { return d.update(R(p), v); },
      push(p, v) { return d.push(R(p), v).key; },
      remove(p) { return d.remove(R(p)); },
      TS: d.serverTimestamp(),
      offset(cb) { d.onValue(d.ref(rdb, '.info/serverTimeOffset'), s => cb(s.val() || 0)); },
      conn(cb) { d.onValue(d.ref(rdb, '.info/connected'), s => cb(!!s.val())); },
    };
  }

  let apiP = null;
  const LIVE = {
    db() { return apiP || (apiP = CFG.firebase ? firebaseApi() : Promise.resolve(localApi())); },
    T: 20, // seconds per question
    points(dt, ok) { if (!ok) return 0; const x = Math.min(Math.max(dt / 1000 / LIVE.T, 0), 1); return Math.round(1000 * (1 - x / 2)); },
    esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); },
    // رموز المشاركين (نفس رموز الصفحة الرئيسية) + أيقونات الواجهة، كلها خطوط بدون إيموجي
    AV: {robot:'<rect x="4.5" y="7.5" width="15" height="11" rx="2.5"/><path d="M12 7.5V4.5"/><circle cx="12" cy="3.4" r="1.1"/><circle cx="9.3" cy="12.2" r="1.2"/><circle cx="14.7" cy="12.2" r="1.2"/><path d="M9.8 15.4h4.4"/><path d="M2.5 11v3.5M21.5 11v3.5"/><path d="M8.5 18.5v2M15.5 18.5v2"/>',robota:'<rect x="4.5" y="7.5" width="15" height="11" rx="5.5"/><path d="M12 7.5V5"/><circle cx="12" cy="4" r="1.1"/><path d="M16.2 7.6l-1.9-1.4v2.8zM16.2 7.6l1.9-1.4v2.8z"/><circle cx="9.3" cy="12.4" r="1.15"/><circle cx="14.7" cy="12.4" r="1.15"/><path d="M8 11.4l-.9-.7M16 11.4l.9-.7"/><path d="M10 15.2c1.2.9 2.8.9 4 0"/><path d="M2.8 11.2v3.2M21.2 11.2v3.2"/>',compass:'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/><circle cx="12" cy="12" r=".6"/>',gear:'<path d="M18.4 10.4L21.1 10.7L21.1 13.3L18.4 13.6L17.7 15.4L19.3 17.5L17.5 19.3L15.4 17.7L13.6 18.4L13.3 21.1L10.7 21.1L10.4 18.4L8.6 17.7L6.5 19.3L4.7 17.5L6.3 15.4L5.6 13.6L2.9 13.3L2.9 10.7L5.6 10.4L6.3 8.6L4.7 6.5L6.5 4.7L8.6 6.3L10.4 5.6L10.7 2.9L13.3 2.9L13.6 5.6L15.4 6.3L17.5 4.7L19.3 6.5L17.7 8.6z"/><circle cx="12" cy="12" r="3"/>',square:'<path d="M4 20V4l16 16z"/><path d="M8 16v-3.5l3.5 3.5z"/><path d="M4 8h2M4 12h2"/>',circuit:'<rect x="7" y="7" width="10" height="10" rx="1.5"/><rect x="10" y="10" width="4" height="4" rx=".5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',network:'<circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="12" cy="11" r="1.6"/><path d="M6.8 7l3.8 2.9M17.2 7l-3.8 2.9M12 12.6V17"/>',shield:'<path d="M12 3l7 3v5.2c0 4.4-2.9 7.9-7 9.8-4.1-1.9-7-5.4-7-9.8V6z"/><path d="M9 12l2 2 4-4"/>',chart:'<path d="M4 4v16h16"/><path d="M8 15l3.5-4 3 2.5L20 7"/><path d="M16 7h4v4"/>',wrench:'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',lens:'<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.4-4.4"/><path d="M11 8.2v5.6M8.2 11h5.6"/>',bridge:'<path d="M2.5 17h19"/><path d="M3 17c3.5-7 14.5-7 18 0"/><path d="M7 13.4V17M12 11.8V17M17 13.4V17"/>',tower:'<path d="M4 21h16"/><path d="M6 21V9l6-5 6 5v12"/><path d="M10 21v-5h4v5"/><path d="M9.5 11h1M13.5 11h1"/>',bolt:'<path d="M13 2.5L4.5 13.5h6.5l-1 8 8.5-11h-6.5z"/>',layers:'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/>',target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>'},
    EMO: {'🤖':'robot','🧭':'compass','⚙️':'gear','📐':'square','💻':'circuit','🧠':'network','🛡️':'shield','📈':'chart','🔧':'wrench','🔬':'lens','🌉':'bridge','🏢':'tower','⚡':'bolt','💎':'layers','🎯':'target'},
    I: {
      user: '<circle cx="12" cy="8.5" r="3.6"/><path d="M4.8 20c.9-3.6 3.7-5.6 7.2-5.6s6.3 2 7.2 5.6"/>',
      back: '<path d="M5 12h14M13 6l6 6-6 6"/>', go: '<path d="M19 12H5M11 6l-6 6 6 6"/>',
      check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>',
      clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
      trophy: '<path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 5.5H4.2c0 3 1.3 4.7 3.3 5M17 5.5h2.8c0 3-1.3 4.7-3.3 5"/><path d="M12 14v3.5M8.5 20.5h7M9.5 17.5h5"/>',
      trash: '<path d="M4.5 7h15M9.5 7V4.8h5V7M6.5 7l.8 12.2h9.4L17.5 7M10 10.5v5.5M14 10.5v5.5"/>',
      plus: '<path d="M12 5v14M5 12h14"/>',
      heart: '<path d="M12 20.5s-7.5-4.6-9.3-9.3C1.4 7.8 3.6 4.5 7 4.5c2 0 3.3 1.1 5 3 1.7-1.9 3-3 5-3 3.4 0 5.6 3.3 4.3 6.7-1.8 4.7-9.3 9.3-9.3 9.3z"/>',
    },
    svg(d, extra) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"' + (extra || '') + '>' + d + '</svg>'; },
    // الاسم بدون الإيموجي القديم اللي كان ينحط قبله
    plain(name) { return String(name == null ? '' : name).replace(/^[^\p{L}\p{N}]+/u, '').trim(); },
    // رمز + اسم لأي سجل فيه name و icon (أو emoji قديم)
    who(rec) {
      rec = rec || {}; const nm = String(rec.name == null ? '' : rec.name), lead = (nm.match(/^[^\p{L}\p{N}]+/u) || [''])[0].trim();
      const id = LIVE.AV[rec.icon] ? rec.icon : (LIVE.EMO[rec.emoji] || LIVE.EMO[lead] || '');
      return '<span class="avi">' + LIVE.svg(id ? LIVE.AV[id] : LIVE.I.user) + '</span><span class="nmx">' + LIVE.esc(LIVE.plain(nm) || '—') + '</span>';
    },
    // المدرب حذف المشارك: نمسح بياناته من الجهاز ونرجعه لصفحة التسجيل
    signOut(to) {
      try { ['live-name', 'live-emoji', 'kse-email', 'kse-av', 'kse-quiz-done', 'live-pid'].forEach(k => localStorage.removeItem(k)); } catch (e) {}
      if (to !== false) location.replace(to || '../kse/');
    },
    async removed(db, pid) { try { return !!(await Promise.race([db.get('removed/' + pid), new Promise(r => setTimeout(() => r(null), 6000))])); } catch (e) { return false; } },
    LETTERS: ['A', 'B', 'C', 'D'],
    // Score a quiz set from its answers. returns {players:{pid:pts}, teams:[{tid,name,avg,total,n}]}
    score(set, ans, starts, players, teams) {
      const S = window.LIVE_SETS[set]; const P = {};
      if (!S) return { players: P, teams: [] };
      S.qs.forEach((q, i) => {
        const a = (ans && ans[i]) || {}, st = starts && starts[i];
        for (const [pid, r] of Object.entries(a)) {
          P[pid] = (P[pid] || 0) + (st ? LIVE.points(r.t - st, r.a === q.c) : 0);
        }
      });
      const T = {};
      for (const [pid, p] of Object.entries(players || {})) {
        if (!p.team || !(teams || {})[p.team]) continue;
        const t = T[p.team] || (T[p.team] = { tid: p.team, name: teams[p.team].name, total: 0, n: 0 });
        t.total += P[pid] || 0; t.n++;
      }
      const list = Object.values(T).map(t => Object.assign(t, { avg: Math.round(t.total / Math.max(t.n, 1)) })).sort((a, b) => b.avg - a.avg);
      return { players: P, teams: list };
    },
    cupTotals(cup, teams) {
      return Object.entries(teams || {}).map(([tid, t]) => {
        const ev = (cup && cup[tid]) || {};
        return { tid, name: t.name, pts: Object.values(ev).reduce((a, b) => a + (+b || 0), 0), ev };
      }).sort((a, b) => b.pts - a.pts);
    },
    // shrink a photo to a small JPEG data URL
    shrink(file, max = 900, q = 0.72) {
      return new Promise((res, rej) => {
        const img = new Image(), url = URL.createObjectURL(file);
        img.onload = () => {
          const k = Math.min(1, max / Math.max(img.width, img.height));
          const c = document.createElement('canvas'); c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
          c.getContext('2d').drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
          res(c.toDataURL('image/jpeg', q));
        };
        img.onerror = rej; img.src = url;
      });
    },
  };
  window.LIVE = LIVE;
})();
