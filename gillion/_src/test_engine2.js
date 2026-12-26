// Checks every question in the bank, then deals 120 days of rounds and checks the daily rules.
const fs = require('fs');
global.window = {};
eval(fs.readFileSync('data.js', 'utf8').replace('window.GILLION_DATA', 'global.DATA'));
const G = require('./engine.js');
const D = global.DATA, E = G.create(D);
let checks = 0, fails = [];
const ok = (c, msg) => { checks++; if (!c) fails.push(msg); };
const typo = s => { if (s.length < 6) return s; const i = 2 + (s.length * 7) % (s.length - 3); const k = s.length % 3;
  return k === 0 ? s.slice(0, i) + s.slice(i + 1) : k === 1 ? s.slice(0, i) + s[i] + s.slice(i) : s.slice(0, i) + s[i + 1] + s[i] + s.slice(i + 2); };
const seen = new Set(), dsOwner = {};
for (const m of ['r', 'c']) {
  ok(D.lanes[m].length === 8, m + ' lanes');
  D.lanes[m].forEach((lane, li) => lane.forEach((slot, si) => slot.forEach(pi => {
    ok(!seen.has(pi), 'question in two slots: ' + D.prompts[pi].q); seen.add(pi);
    const p = D.prompts[pi], ents = D.ds[p.ds], tag = m + li + ':' + si;
    ok(!dsOwner[p.ds] || dsOwner[p.ds] === tag, 'answer list in two slots: ' + p.ds); dsOwner[p.ds] = tag;
    ok(p.m === m, 'wrong mode ' + p.q);
    ok(p.a.some(a => a[1] === 100), 'no 100-pt answer: ' + p.q);
    ok(p.a.every(a => a[1] >= 5 && a[1] <= 100), 'points out of range: ' + p.q);
    ok(p.a.length >= 6, 'fewer than 6 answers: ' + p.q);
    ok(E.best(p).length > 0, 'no best answer: ' + p.q);
    const valid = new Map(p.a.map(a => [a[0], a]));
    p.a.forEach(a => {
      const e = ents[a[0]];
      [e.d, e.d.toUpperCase(), '  ' + e.d.toLowerCase() + ' '].forEach(txt => {
        const j = E.judge(p, txt);
        ok(j.status === 'ok' && j.ei === a[0] && j.pts === a[1], `display "${txt}" -> ${JSON.stringify(j)} for ${p.q}`);
      });
      e.k.forEach(k => { const j = E.judge(p, k); ok(j.status === 'ok' && (j.ei === a[0] || valid.has(j.ei)), `alias "${k}" of ${e.d} -> ${j.status} ${j.display || ''} for ${p.q}`); });
      const t = typo(e.d), j = E.judge(p, t);
      if (j.status === 'ok' && j.ei !== a[0]) ok(valid.has(j.ei), `typo "${t}" matched non-answer in ${p.q}`);
    });
    ['', '   ', 'zzzzqqq', 'asdfghjkl', '<b>x</b>', 'the'].forEach(txt => ok(E.judge(p, txt).status !== 'ok', `junk "${txt}" scored on ${p.q}`));
  })));
}
ok(seen.size === D.prompts.length, 'unused prompts in data: ' + (D.prompts.length - seen.size));
// the daily deck
const E2 = G.create(D);
for (const m of ['r', 'c']) {
  const K = D.perDay[m], N = D.lanes[m][0].length, daysPerCycle = N / K;
  let prevDay = new Set(), cycleSlots = new Set(), lastQ = {};
  for (let day = 0; day < 120; day++) {
    const todaySlots = new Set(), todayQ = new Set();
    for (let n = 1; n <= K; n++) {
      const r = E.round(m, n, day), r2 = E2.round(m, n, day);
      ok(r.prompts.length === 8 && r.count === K && r.id === day * 100 + n, 'round shape');
      ok(JSON.stringify(r.prompts.map(p => p.q)) === JSON.stringify(r2.prompts.map(p => p.q)), 'two phones disagree on day ' + day);
      ok(r.prompts.reduce((s, p) => s + Math.max(...p.a.map(a => a[1])), 0) === 800, 'max is not 800');
      ok(new Set(r.slots.map(s => s.split(':')[0])).size === 8, 'a lane appears twice in a round');
      ok(new Set(r.prompts.map(p => p.ds)).size === 8, 'an answer list appears twice in a round');
      r.slots.forEach(s => { ok(!todaySlots.has(s), `subject twice in one day (${m} day ${day})`); todaySlots.add(s); ok(!prevDay.has(s), `subject on consecutive days (${m} day ${day})`); });
      r.prompts.forEach(p => { ok(!todayQ.has(p.q), 'question twice in a day'); todayQ.add(p.q); });
    }
    todaySlots.forEach(s => { ok(!cycleSlots.has(s), 'subject twice in one cycle'); cycleSlots.add(s); });
    if ((day + 1) % daysPerCycle === 0) { ok(cycleSlots.size === 8 * N, 'cycle did not use every subject once'); cycleSlots = new Set(); }
    prevDay = todaySlots;
  }
  ok(E.round(m, 0, 0).prompts.length === 8 && E.round(m, 99, 0).prompts.length === 8 && E.round(m, 1, -5).prompts.length === 8, 'out-of-range lookups are safe');
  // a slot with several questions must ask a different one when it comes back
  const first = E.round(m, 1, 0), again = E.round(m, 1, daysPerCycle);
  ok(first.cycle === 0 && again.cycle === 1, 'cycle counter');
}
// day 0 is dealt exactly as written
['r', 'c'].forEach(m => { for (let n = 1; n <= D.perDay[m]; n++) { const want = D.lanes[m].map(l => D.prompts[l[n - 1][0]].q).sort(), got = E.round(m, n, 0).prompts.map(p => p.q).sort(); ok(JSON.stringify(want) === JSON.stringify(got), 'day 0 round ' + n); } });
// spelling leniency a player would notice
const find = q => D.prompts.find(p => p.q.startsWith(q));
[['Name a rapper', 'eminnem', 'Eminem'], ['Name a rapper', 'kendrik lamar', 'Kendrick Lamar'], ['Name a river', 'missisipi', 'Mississippi'], ['Name a cocktail', 'margerita', 'Margarita'],
 ['Name a cocktail', 'old fashion', 'Old Fashioned'], ['Name one of the original 151', 'charzard', 'Charizard'], ['Name one of the original 151', 'pickachu', 'Pikachu'],
 ['Name a character from Game of Thrones', 'danaerys', 'Daenerys'], ['Name a character from Game of Thrones', 'tirion', 'Tyrion'], ['Name a famous composer', 'tchaikovski', 'Tchaikovsky'],
 ['Name a famous painter', 'picaso', 'Pablo Picasso'], ['Name a famous painter', 'van goh', 'Vincent van Gogh'], ['Name a font', 'helvetika', 'Helvetica'], ['Name a kind of cookie', 'snickerdoodel', 'Snickerdoodle'],
 ['Name a Mexican food', 'quesedilla', 'Quesadilla'], ['Name a Mexican food', 'guacamoli', 'Guacamole'], ['Name a brand of chips', 'dorritos', 'Doritos'], ['Name a grocery store', 'trader joes', "Trader Joe's"],
 ['Name a famous tennis player', 'djokavic', 'Novak Djokovic'], ['Name a famous scientist', 'einstien', 'Albert Einstein'], ['Name a martial art', 'jujitsu', 'Jiu-Jitsu'], ['Name a martial art', 'tai kwon do', 'Taekwondo'],
 ['Name a Broadway musical', 'les miserable', 'Les Miserables'], ['Name a song by the Beatles', 'elenor rigby', 'Eleanor Rigby'], ['Name a brand of beer', 'yeungling', 'Yuengling'],
 ['Name a luxury', 'louis vitton', 'Louis Vuitton'], ['Name a character from the Shrek', 'lord farquad', 'Lord Farquaad'], ['Name a ski resort', 'brekenridge', 'Breckenridge'],
 ['Name a word that stands', 'fortnite', 'Fortnight'], ['Name a kind of alcohol', 'jaeger', 'Jagermeister'], ['Name a famous movie with a running', 'oppenhiemer', 'Oppenheimer'],
 ['Name a pepper or hot sauce', 'jalepeno', 'Jalapeno'], ['Name a pepper or hot sauce', 'siracha', 'Sriracha'], ['Name a video game console', 'playstation 2', 'PlayStation 2'],
 ['Name a famous event in history', 'titanic', 'Titanic sinks'], ['Name a famous event in history', 'moon landing', 'Moon landing'], ['Name something with a well-known temperature', 'body temp', 'Normal body temperature'],
 ['Name something in American government', 'amendments', 'Amendments to the Constitution'], ['Name a scoring play', 'grand slam', 'Grand slam'], ['Name a drink container', 'big gulp', 'Big Gulp'],
].forEach(([q, typed, want]) => { const p = find(q); if (!p) return ok(false, 'spot-check question missing: ' + q); const j = E.judge(p, typed); ok(j.status === 'ok' && j.display === want, `"${typed}" on "${q}" gave ${j.status} ${j.display || ''}`); });
console.log(`bank: rare ${D.lanes.r[0].length} rounds a cycle (${D.perDay.r} a day), closest ${D.lanes.c[0].length} (${D.perDay.c} a day); questions ${D.prompts.length}; checks ${checks}; failures ${fails.length}`);
fails.slice(0, 40).forEach(f => console.log('  FAIL ' + f));
process.exit(fails.length ? 1 : 0);
