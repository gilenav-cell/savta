import json, subprocess, sys, time
from playwright.sync_api import sync_playwright
URL = 'file:///home/claude/gillion/index.html'
relay = subprocess.Popen(['node', 'broker.js', '8766']); time.sleep(1.2)
errs = []
PICK = """([q, how]) => { const D = window.GILLION_DATA, p = D.prompts.find(x => x.q === q); const s = p.a.slice().sort((a, b) => b[1] - a[1]); const a = how === 'best' ? s[0] : how === 'worst' ? s[s.length - 1] : s[Math.floor(s.length / 2)]; return {t: D.ds[p.ds][a[0]].d, p: a[1]}; }"""
WAITQ = "([n]) => document.getElementById('play').dataset.phase === 'answer' && document.getElementById('q-count').textContent === n + '/8' && document.getElementById('countdown').hidden"
def page(b, relay_url, hash_=''):
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg = ctx.new_page(); pg.add_init_script("window.GILLION_FAST = true;" + (f"window.GILLION_BROKERS = ['{relay_url}'];" if relay_url else ''))
    pg.on('pageerror', lambda e: errs.append('pageerror ' + str(e)))
    pg.goto(URL + hash_); return pg
def play(pg, how):
    pg.click('#start'); tot = 0
    for qi in range(8):
        pg.wait_for_function(WAITQ, arg=[qi + 1])
        a = pg.evaluate(PICK, [pg.inner_text('#prompt'), how]); tot += a['p']
        pg.fill('#answer', a['t']); pg.press('#answer', 'Enter')
        pg.wait_for_function("([n]) => document.body.dataset.screen === 'results' || document.getElementById('q-count').textContent === (n + 1) + '/8'", arg=[qi + 1])
    pg.wait_for_function("document.body.dataset.screen === 'results'"); return tot
def board(pg, sel):
    return pg.eval_on_selector_all(sel + ' li', "els => els.map(e => [e.querySelector('.nm') ? e.querySelector('.nm').firstChild.textContent : '', e.querySelector('b') ? e.querySelector('b').firstChild.textContent : ''])")
try:
  with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    R = 'ws://127.0.0.1:8766'
    A = page(b, R)
    assert A.evaluate('document.body.dataset.screen') == 'lobby'
    A.click('#join-new'); assert A.is_visible('#join-err')                         # name is required
    A.fill('#join-name', 'Gil'); A.click('#join-new')
    A.wait_for_function("document.body.dataset.screen === 'home' && !document.getElementById('roombar').hidden")
    code = A.inner_text('#room-code'); assert len(code) == 4, code
    B = page(b, R, '#room-' + code)                                                  # invite link pre-fills the code
    assert B.input_value('#join-code') == code
    B.fill('#join-name', 'Ciana'); B.click('#join-go')
    C = page(b, R); C.fill('#join-name', 'Dana'); C.fill('#join-code', 'zz'); C.click('#join-go'); assert C.is_visible('#join-err')
    C.fill('#join-code', code.lower()); C.click('#join-go')
    for pg in (A, B, C): pg.wait_for_function("document.getElementById('room-meta').textContent.includes('3 players') && document.getElementById('room-meta').textContent.includes('live')")
    # round 1: everyone plays, every phone ends up with the same board
    ta, tb = play(A, 'best'), play(B, 'worst'); assert ta == 800
    A.wait_for_function("document.querySelectorAll('#board-round li').length === 3")
    assert board(A, '#board-round') == [['Gil', '800'], ['Ciana', str(tb)], ['Dana', 'STILL PLAYING']], board(A, '#board-round')
    tc = play(C, 'mid')
    want = sorted([['Gil', 800], ['Ciana', tb], ['Dana', tc]], key=lambda x: (-x[1], x[0]))
    for pg in (A, B, C):
        pg.wait_for_function("([n]) => document.querySelectorAll('#board-round li:not(.wait)').length === n", arg=[3])
        assert board(pg, '#board-round') == [[n, str(s)] for n, s in want], board(pg, '#board-round')
        assert board(pg, '#board-total') == [[n, str(s)] for n, s in want]
    assert A.locator('#board-round li.me .nm i').inner_text() == 'YOU' and A.locator('#board-round li.lead').count() == 1
    A.screenshot(path='shot_live.png', full_page=True)
    # the room follows whoever taps Next round
    assert A.inner_text('#next-round') == 'NEXT ROUND'; A.click('#next-round')
    assert A.inner_text('#round-num') == '02'
    for pg in (B, C):
        pg.wait_for_function("document.getElementById('next-round').textContent === 'JOIN RARE ROUND 2'"); pg.click('#next-round')
        assert pg.evaluate('document.body.dataset.screen') == 'home' and pg.inner_text('#round-num') == '02'
    # round 2: two play, one is still playing; totals add up
    tb2, ta2 = play(B, 'best'), play(A, 'worst')
    for pg in (A, B):
        pg.wait_for_function("document.querySelectorAll('#board-round li:not(.wait)').length === 2")
        assert board(pg, '#board-round') == [['Ciana', str(tb2)], ['Gil', str(ta2)], ['Dana', 'STILL PLAYING']], board(pg, '#board-round')
        tot = sorted([['Gil', 800 + ta2], ['Ciana', tb + tb2], ['Dana', tc]], key=lambda x: (-x[1], x[0]))
        assert board(pg, '#board-total') == [[n, str(s)] for n, s in tot], board(pg, '#board-total')
    # a phone that reloads rejoins by itself and rebuilds the whole board from the relay's history
    C.reload(); C.wait_for_function("document.body.dataset.screen === 'home' && document.getElementById('room-meta').textContent.includes('3 players')")
    C.click('#open-scores'); C.wait_for_function("document.querySelectorAll('#standings li').length === 3")
    assert board(C, '#standings') == [[n, str(s)] for n, s in tot], board(C, '#standings')
    assert C.is_hidden('#add-player') and C.is_hidden('#sc-reset')
    # replaying a round does not overwrite the first score
    A.click('#next-round'); A.click('#round-prev'); assert A.inner_text('#round-num') == '02'
    again = play(A, 'best'); assert again == 800
    B.wait_for_timeout(500); assert ['Gil', str(ta2)] in board(B, '#board-round'), board(B, '#board-round')
    # a 9th, 10th... player and odd names are fine; names are shown as text, never as markup
    D = page(b, R, '#room-' + code); D.fill('#join-name', '<b>Zed</b>'); D.click('#join-go')
    A.wait_for_function("document.getElementById('room-meta').textContent.includes('4 players')")
    A.click('#res-scores'); A.wait_for_function("document.querySelectorAll('#standings li').length === 4")
    assert A.locator('#standings b >> text=Zed').count() == 0 and '<b>Zed</b>' in A.inner_text('#standings')
    # relay unreachable: the game still plays and shows my own score; nothing crashes
    E = page(b, 'ws://127.0.0.1:9')
    E.fill('#join-name', 'Solo'); E.click('#join-new'); E.wait_for_function("document.body.dataset.screen === 'home'")
    te = play(E, 'mid'); E.wait_for_timeout(600)
    assert board(E, '#board-round') == [['Solo', str(te)]] and 'offline' in E.inner_text('#live-status')
    # play without a room: no lobby next time, manual scorekeeper still there
    F = page(b, R); F.click('#join-solo'); assert F.evaluate('document.body.dataset.screen') == 'home' and F.is_hidden('#roombar')
    F.reload(); F.wait_for_timeout(200); assert F.evaluate('document.body.dataset.screen') == 'home'
    tf = play(F, 'best'); assert F.is_hidden('#live')
    # Claude-page build (no relay): never shows the lobby, manual scorekeeper works as before
    Gp = page(b, None); assert Gp.evaluate('document.body.dataset.screen') == 'home' and Gp.is_hidden('#roombar')
    Gp.click('#open-scores'); Gp.fill('#player-name', 'Gil'); Gp.press('#player-name', 'Enter'); assert Gp.locator('#standings .row').count() == 1
    Gp.click('#sc-back'); tg = play(Gp, 'mid'); assert Gp.is_hidden('#live') and Gp.inner_text('#res-total') == str(tg)
    # screenshots for one visual check
    S = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2).new_page(); S.add_init_script(f"window.GILLION_BROKERS = ['{R}'];")
    S.goto(URL); S.wait_for_timeout(700); S.screenshot(path='shot_lobby.png')
    S.fill('#join-name', 'Gil'); S.fill('#join-code', code); S.click('#join-go'); S.wait_for_timeout(900); S.screenshot(path='shot_home2.png')
    S.click('#start'); S.wait_for_function(WAITQ, arg=[1], timeout=8000)
    a = S.evaluate(PICK, [S.inner_text('#prompt'), 'best']); S.fill('#answer', a['t']); S.press('#answer', 'Enter'); S.wait_for_timeout(700); S.screenshot(path='shot_reveal2.png')
    b.close()
  print('room tests OK; errors:', errs)
finally:
    relay.terminate()
sys.exit(1 if errs else 0)
