# Two phones play on day 0, a third opens the same room on day 1: yesterday's scores must not leak into today's board.
import subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8767']); time.sleep(1.2)
errs = []
PICK = """([q]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); return {t: D.ds[p.ds][s[0][0]].d, p: s[0][1]}; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
def page(b, day, hash_=''):
    pg = b.new_context(viewport={'width': 390, 'height': 844}).new_page()
    pg.add_init_script("window.GILLION_FAST = true; window.GILLION_DAY = %d; window.GILLION_BROKERS = ['ws://127.0.0.1:8767'];" % day)
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(URL + hash_); return pg
def play(pg):
    pg.click('#start'); tot = 0; qs = []
    for qi in range(8):
        pg.wait_for_function(WAITQ, arg=[qi + 1]); q = pg.inner_text('#prompt'); qs.append(q)
        a = pg.evaluate(PICK, [q]); tot += a['p']; pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    pg.wait_for_function("document.body.dataset.screen === 'results'"); return tot, qs
def rows(pg, sel): return pg.eval_on_selector_all(sel + ' li', "els => els.map(e => e.innerText.replace(/\\s+/g, ' ').trim())")
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    A = page(b, 0); A.fill('#join-name', 'Ann'); A.click('#join-new'); code = A.inner_text('#room-code')
    B = page(b, 0, '#room-' + code); B.fill('#join-name', 'Bo'); B.click('#join-go')
    ta, qa = play(A); tb, qb = play(B); assert qa == qb, 'same day, same round: same questions in the same order'
    A.wait_for_function("document.querySelectorAll('#board-round li:not(.wait)').length === 2")
    C = page(b, 1, '#room-' + code); C.fill('#join-name', 'Cy'); C.click('#join-go')
    assert 'Dec 27' in C.inner_text('#round-note'), C.inner_text('#round-note')
    C.wait_for_function("document.getElementById('room-meta').textContent.indexOf('3 players') >= 0")
    tc, qc = play(C); assert not (set(qc) & set(qa)), 'day 1 shares a question with day 0'
    C.wait_for_timeout(500)
    rc, tcr = rows(C, '#board-round'), rows(C, '#board-total')
    assert sum('STILL PLAYING' in r for r in rc) == 2 and any('Cy' in r and str(tc) in r for r in rc), rc
    assert any('Cy' in r and str(tc) in r for r in tcr) and all((str(ta) not in r) for r in tcr if 'Ann' in r), tcr
    ra = rows(A, '#board-total'); assert any('Ann' in r and str(ta) in r for r in ra) and any(r.startswith('3 Cy 00 rounds') for r in ra), ra
    A.click('#next-round'); A.wait_for_timeout(600)                                   # day 0 phone moves its room on
    assert C.inner_text('#next-round').upper() == 'NEXT ROUND', C.inner_text('#next-round')   # the day 1 phone does not follow it
    print('day tests OK; errors:', errs)
finally:
    relay.terminate()
sys.exit(1 if errs else 0)
