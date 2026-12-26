/* Gillion engine: answer matching, scoring lookups, rounds. Works in the browser and in Node (for tests). */
(function (root) {
  'use strict';

  function norm(s) {
    s = String(s == null ? '' : s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, ' and ');
    s = s.replace(/['’‘`.]/g, '').replace(/[^a-z0-9]+/g, ' ').trim().replace(/^the /, '').replace(/\bsaint\b/g, 'st');
    return s.replace(/\s+/g, ' ').trim();
  }

  // Optimal string alignment distance (typos + swapped letters), capped at max + 1.
  function dist(a, b, max) {
    var la = a.length, lb = b.length;
    if (Math.abs(la - lb) > max) return max + 1;
    var prev2 = null, prev = new Array(lb + 1), cur, i, j;
    for (j = 0; j <= lb; j++) prev[j] = j;
    for (i = 1; i <= la; i++) {
      cur = new Array(lb + 1); cur[0] = i;
      var rowMin = cur[0];
      for (j = 1; j <= lb; j++) {
        var cost = a.charCodeAt(i - 1) === b.charCodeAt(j - 1) ? 0 : 1;
        var v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost);
        if (i > 1 && j > 1 && a.charCodeAt(i - 1) === b.charCodeAt(j - 2) && a.charCodeAt(i - 2) === b.charCodeAt(j - 1)) {
          v = Math.min(v, prev2[j - 2] + 1);
        }
        cur[j] = v; if (v < rowMin) rowMin = v;
      }
      if (rowMin > max) return max + 1;
      prev2 = prev; prev = cur;
    }
    return prev[lb];
  }

  function create(data) {
    var indexes = {}, answerMaps = new Map();

    function answers(prompt) {
      var m = answerMaps.get(prompt);
      if (!m) { m = new Map(); prompt.a.forEach(function (a) { m.set(a[0], a); }); answerMaps.set(prompt, m); }
      return m;
    }

    function squash(s) { return s.replace(/ /g, ''); }
    // Sound-alike skeleton: first letter plus consonants, doubles collapsed, look-alike consonants merged.
    function skel(s) {
      var t = squash(s).replace(/ph/g, 'f').replace(/ck/g, 'k').replace(/[cq]/g, 'k').replace(/z/g, 's').replace(/x/g, 'ks');
      var out = t.charAt(0);
      for (var i = 1; i < t.length; i++) {
        var ch = t.charAt(i);
        if ('aeiouyh'.indexOf(ch) >= 0 || ch === out.charAt(out.length - 1)) continue;
        out += ch;
      }
      return out;
    }
    function index(ds) {
      if (indexes[ds]) return indexes[ds];
      var map = new Map(), list = [];
      data.ds[ds].forEach(function (ent, ei) {
        ent.k.forEach(function (k) { if (!map.has(k)) { map.set(k, ei); list.push({ k: k, sq: squash(k), sk: skel(k), words: k.split(' '), ei: ei }); } });
      });
      return (indexes[ds] = { map: map, list: list });
    }
    function uniq(ids) { return ids.filter(function (v, i) { return ids.indexOf(v) === i; }); }

    // Every entity the input could mean. Exact match first, then typos, then sound-alikes, then clear partial answers.
    function candidates(ds, input) {
      var n = norm(input); if (!n) return { exact: false, ids: [] };
      var idx = index(ds), L = idx.list, i;
      if (idx.map.has(n)) return { exact: true, ids: [idx.map.get(n)] };
      var sq = squash(n), len = sq.length;
      for (i = 0; i < L.length; i++) if (L[i].sq === sq) return { exact: true, ids: [L[i].ei] };
      var budget = len <= 4 ? 0 : len === 5 ? 1 : len <= 8 ? 2 : len <= 12 ? 3 : 4;
      if (budget) {
        var best = budget + 1, ids = [];
        for (i = 0; i < L.length; i++) {
          if (L[i].sq.length <= 3) continue;
          var allow = Math.min(budget, L[i].sq.length <= 5 ? 1 : L[i].sq.length <= 8 ? 2 : budget);
          var d = dist(sq, L[i].sq, allow);
          if (d > allow) continue;
          if (d < best) { best = d; ids = [L[i].ei]; } else if (d === best) ids.push(L[i].ei);
        }
        if (ids.length) return { exact: false, ids: uniq(ids) };
      }
      if (len >= 4) {
        var sk = skel(n), same = [];
        if (sk.length >= 3) for (i = 0; i < L.length; i++) if (L[i].sk === sk && L[i].sq.charAt(0) === sq.charAt(0)) same.push(L[i].ei);
        same = uniq(same); if (same.length && same.length <= 3) return { exact: false, ids: same };
        var pre = [];
        for (i = 0; i < L.length; i++) if (L[i].sq.length > len && (L[i].sq.indexOf(sq) === 0 || L[i].k.indexOf(n + ' ') === 0)) pre.push(L[i].ei);
        pre = uniq(pre); if (pre.length === 1) return { exact: false, ids: pre };
        var word = [];
        for (i = 0; i < L.length; i++) if (L[i].words.length > 1 && L[i].words.indexOf(n) >= 0) word.push(L[i].ei);
        word = uniq(word); if (word.length === 1) return { exact: false, ids: word };
        if (len >= 6) {                       // one last pass: a typo inside a sound-alike spelling
          var near = [];
          for (i = 0; i < L.length; i++) if (L[i].sk.length >= 4 && L[i].sq.charAt(0) === sq.charAt(0) && dist(sk, L[i].sk, 1) <= 1) near.push(L[i].ei);
          near = uniq(near); if (near.length === 1) return { exact: false, ids: near };
        }
      }
      return { exact: false, ids: [] };
    }

    function judge(prompt, input) {
      var c = candidates(prompt.ds, input);
      if (!c.ids.length) return { status: 'unknown' };
      var ans = answers(prompt), valid = c.ids.filter(function (ei) { return ans.has(ei); });
      if (!valid.length) {
        return c.exact ? { status: 'invalid', display: data.ds[prompt.ds][c.ids[0]].d } : { status: 'unknown' };
      }
      valid.sort(function (a, b) { return a - b; });
      var a = ans.get(valid[0]);
      return { status: 'ok', ei: a[0], display: data.ds[prompt.ds][a[0]].d, pts: a[1], val: a[2] || '' };
    }

    function best(prompt, n) {
      var ents = data.ds[prompt.ds], out = [];
      if (prompt.m === 'c') {
        prompt.a.forEach(function (a) { if (a[1] === 100 && out.length < (n || 2)) out.push({ display: ents[a[0]].d, val: a[2] }); });
      } else {
        for (var i = prompt.a.length - 1; i >= 0 && out.length < (n || 3); i--) {
          if (prompt.a[i][1] === 100) out.push({ display: ents[prompt.a[i][0]].d, val: '' });
        }
      }
      return out;
    }

    // ── The daily deck ──
    // Each mode has 8 lanes of slots; a slot is one subject. A round takes one slot from each lane. A cycle plays every
    // slot once, perDay rounds a day, so consecutive days never share a subject. Each new cycle reshuffles every lane
    // (so the rounds are different mixes) and moves each slot on to its next question if it has more than one.
    function rng(seed) {
      var a = seed >>> 0;
      return function () { a = (a + 0x6D2B79F5) >>> 0; var t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    }
    function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
    var permCache = {};
    function perm(mode, lane, cycle) {
      var key = mode + lane + ':' + cycle;
      if (permCache[key]) return permCache[key];
      var n = data.lanes[mode][lane].length, k = data.perDay[mode], p = [], i, t;
      for (i = 0; i < n; i++) p.push(i);
      if (cycle > 0) {
        var r = rng(hash('gillion|' + mode + '|' + lane + '|' + cycle));
        for (i = n - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); t = p[i]; p[i] = p[j]; p[j] = t; }
        // the first day of this cycle must not reuse anything from the last day of the cycle before it
        var bad = {}, swap = k;
        perm(mode, lane, cycle - 1).slice(n - k).forEach(function (x) { bad[x] = 1; });
        for (i = 0; i < k; i++) if (bad[p[i]]) { while (bad[p[swap]]) swap++; t = p[i]; p[i] = p[swap]; p[swap] = t; swap++; }
      }
      return (permCache[key] = p);
    }
    function round(mode, number, day) {
      var lanes = data.lanes[mode], n = lanes[0].length, k = data.perDay[mode];
      var d = Math.max(0, day | 0), j = Math.max(1, Math.min(k, number | 0)) - 1;
      var g = d * k + j, cycle = Math.floor(g / n), row = g % n, picks = [], slots = [], i, t;
      for (var c = 0; c < cycle - 1; c++) for (i = 0; i < lanes.length; i++) perm(mode, i, c);   // warm the cache in order (no deep recursion)
      for (i = 0; i < lanes.length; i++) {
        var si = perm(mode, i, cycle)[row], sl = lanes[i][si];
        picks.push(data.prompts[sl[cycle % sl.length]]); slots.push(i + ':' + si);
      }
      var r = rng(hash('order|' + mode + '|' + g));
      for (i = picks.length - 1; i > 0; i--) { var x = Math.floor(r() * (i + 1)); t = picks[i]; picks[i] = picks[x]; picks[x] = t; }
      return { prompts: picks, count: k, id: d * 100 + j + 1, slots: slots, cycle: cycle, repeat: false };
    }

    return { judge: judge, best: best, round: round, candidates: candidates };
  }

  var RANKS = [
    { min: 0, name: 'Broke' }, { min: 160, name: 'Hustler' }, { min: 320, name: 'Baller' },
    { min: 480, name: 'Millionaire' }, { min: 600, name: 'Billionaire' }, { min: 700, name: 'Gillionaire' }
  ];
  function rank(total) {
    var r = 0;
    for (var i = 0; i < RANKS.length; i++) if (total >= RANKS[i].min) r = i;
    return r;
  }
  function tier(mode, pts) {
    if (mode === 'c') {
      if (pts >= 100) return 'Bullseye';
      if (pts >= 90) return 'Dead close';
      if (pts >= 70) return 'Close';
      if (pts >= 40) return 'In the area';
      if (pts >= 15) return 'Way off';
      return pts > 0 ? 'Not even close' : 'Nothing';
    }
    if (pts >= 100) return 'One in a Gillion';
    if (pts >= 85) return 'Deep cut';
    if (pts >= 60) return 'Rare';
    if (pts >= 30) return 'Solid';
    if (pts >= 15) return 'Common';
    return pts > 0 ? 'Too easy' : 'Nothing';
  }

  var FACTS = RANKS.map(function (r) { return r.min + '+ pts'; });
  function quip(mode, pts, timedOut) {
    if (timedOut) return 'The clock won that one.';
    if (mode === 'c') {
      if (pts >= 100) return 'Dead on.';
      if (pts >= 90) return 'So close you could smell it.';
      if (pts >= 70) return 'Right neighborhood.';
      if (pts >= 40) return 'Same zip code, barely.';
      if (pts >= 15) return 'That was a reach.';
      return 'Wrong planet.';
    }
    if (pts >= 100) return 'Nobody else is saying that.';
    if (pts >= 85) return 'Hardly anyone goes there.';
    if (pts >= 60) return 'Now that scores.';
    if (pts >= 30) return 'Solid points.';
    if (pts >= 15) return 'Safe. A little too safe.';
    return 'Everybody said that.';
  }

  var api = { norm: norm, dist: dist, create: create, RANKS: RANKS, rank: rank, tier: tier, MAX: 800, FACTS: FACTS, quip: quip };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.GillionEngine = api;
})(typeof window !== 'undefined' ? window : globalThis);
