"""Tabula end-to-end tests.

Run:  python3 tests/run_tests.py
Needs: pip install playwright && python3 -m playwright install chromium

Every change must pass before it is published. The script exits with code 1 on any failure.
"""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = 'file://' + str(ROOT / 'index.html')
failures = []


def check(cond, msg):
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        failures.append(msg)


def static_checks():
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    # Every interface string must have a Spanish translation.
    es = json.loads(re.search(r'const ES=(\{.*?\});\n', html, re.S).group(1))
    keys = set(re.findall(r"\bT\('((?:[^'\\]|\\.)*)'", html))
    for one, many in re.findall(r"\bP\([^,()]+,'([^']*)','([^']*)'\)", html):
        keys |= {one, many}
    keys = {k.replace("\\'", "'") for k in keys}
    missing = sorted(k for k in keys if k not in es)
    check(not missing, 'every T() string has a Spanish translation' + (f' (missing: {missing})' if missing else ''))
    # Privacy: the app must never talk to a server.
    script = html.split('<script>', 1)[1]
    for bad in ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'WebSocket', 'analytics', 'gtag(']:
        check(bad not in script, f'no network call or tracking in the app script ({bad})')


def browser_checks(pw):
    b = pw.chromium.launch()
    errors = []

    def page(width=1100, locale='en-US'):
        p = b.new_page(viewport={'width': width, 'height': 900}, locale=locale)
        p.on('pageerror', lambda e: errors.append(str(e)))
        p.on('console', lambda m: errors.append(m.text) if m.type == 'error' and 'fonts.g' not in m.text else None)
        p.goto(APP)
        p.wait_for_timeout(500)
        return p

    # 1. Full session in English
    pg = page()
    pg.click('text=Start session'); pg.wait_for_timeout(200)
    for _ in range(3):
        pg.click('#card-t1 [data-act=tap]')
    check(pg.inner_text('#card-t1 .tally') == '3', 'frequency counter counts taps')
    pg.click('#card-t1 [data-act=untap]')
    check(pg.inner_text('#card-t1 .tally') == '2', 'frequency undo works')
    pg.click('#card-t2 [data-act=dur]'); pg.wait_for_timeout(1300); pg.click('#card-t2 [data-act=dur]')
    check(pg.inner_text('#card-t2 .tally') != '0:00', 'duration timer records time')
    for c in ['+', '+', 'V', '-']:
        pg.click(f'#card-t3 [data-act=trial][data-c="{c}"]')
    check('50%' in pg.inner_text('#card-t3 .stat'), 'trial % independent is correct (2 of 4)')
    pg.click('#card-t6 [data-act=step][data-i="0"][data-c="+"]')
    pg.click('#card-t6 [data-act=step][data-i="1"][data-c="M"]')
    check('2 of 7' in pg.inner_text('#card-t6 .stat'), 'task analysis scores steps')
    pg.fill('input[name=a]', 'Demand placed')
    pg.click('#card-t1 [data-act=tap]')
    check(pg.input_value('input[name=a]') == 'Demand placed', 'tapping a card keeps text typed in ABC fields')
    pg.fill('input[name=b]', 'Elopement'); pg.fill('input[name=c]', 'Redirected to task')
    pg.click('#abcForm button.primary')
    check(pg.locator('.log li').count() == 1, 'ABC entry is added')
    pg.fill('#notes', 'Test note')
    pg.reload(); pg.wait_for_timeout(400)
    check(pg.locator('#clock').count() == 1 and pg.input_value('#notes') == 'Test note', 'live session survives a reload')
    pg.click('[data-act=end]'); pg.click('#dlgYes'); pg.wait_for_timeout(300)
    check(pg.locator('.report').count() == 1, 'ending a session opens its summary')
    check('Test note' in pg.inner_text('.report'), 'summary shows the session notes')
    pg.click('[data-act=back]')
    n = pg.locator('[data-act=open]').count()
    pg.click('[data-act=open] >> nth=0'); pg.click('[data-act=delsession]'); pg.click('#dlgYes'); pg.wait_for_timeout(200)
    check(pg.locator('[data-act=open]').count() == n - 1, 'a session can be deleted')

    # 2. Graphs, goal and phase lines
    pg.click('[data-tab=graphs]'); pg.select_option('#gT', 't3'); pg.wait_for_timeout(400)
    check(pg.locator('#chart circle').count() >= 8, 'graph draws a point per session')
    pg.fill('#goalForm input[name=goal]', '90'); pg.click('#goalForm button'); pg.wait_for_timeout(200)
    check('90' in pg.inner_text('.legend'), 'goal line is saved')
    pg.fill('#phaseForm input[name=label]', 'New phase'); pg.click('#phaseForm button.primary'); pg.wait_for_timeout(200)
    check(pg.locator('#phaseForm li').count() == 2, 'phase change is added')

    # 3. Learners and targets
    pg.click('[data-tab=learners]')
    f = pg.locator('form.addTarget').first
    f.locator('input[name=name]').fill('Test chain'); f.locator('select[name=kind]').select_option('chain')
    f.locator('textarea[name=steps]').fill('Step one\nStep two'); f.locator('button').click(); pg.wait_for_timeout(200)
    check('Step two' in pg.inner_text('main'), 'task analysis target can be added with steps')

    # 4. Data export
    pg.click('[data-tab=data]')
    check(pg.locator('[data-act=copy][data-f=csv]').count() == 1, 'data tab offers CSV export')

    # 5. Interval recording (5 s MTS)
    pg2 = page(width=400)
    pg2.click('[data-tab=learners]')
    f = pg2.locator('form.addTarget').first
    f.locator('input[name=name]').fill('MTS test'); f.locator('select[name=kind]').select_option('interval')
    f.locator('select[name=method]').select_option('mts'); f.locator('input[name=len]').fill('5'); f.locator('button').click()
    pg2.click('[data-tab=session]'); pg2.click('text=Start session'); pg2.wait_for_timeout(200)
    last = lambda: pg2.locator('article.card').last
    last().locator('[data-act=ivstart]').click(); pg2.wait_for_timeout(6500)
    check(last().locator('[data-act=ivans]').count() == 2, 'MTS asks a question at the end of an interval')
    last().locator('[data-act=ivans][data-c="+"]').click()
    check('100%' in last().locator('.stat').last.inner_text(), 'MTS answer is scored')
    check(pg2.evaluate('document.documentElement.scrollWidth') <= 400, 'no sideways scrolling on a phone')

    # 6. Spanish
    pg3 = page(locale='es-ES')
    check(pg3.evaluate('document.documentElement.lang') == 'es', 'Spanish browsers start in Spanish')
    check('Empezar una sesión' in pg3.inner_text('main'), 'session tab is in Spanish')
    pg3.click('#langBtn'); pg3.wait_for_timeout(200)
    check('Start a session' in pg3.inner_text('main'), 'language switch changes to English')
    pg3.reload(); pg3.wait_for_timeout(300)
    check(pg3.evaluate('document.documentElement.lang') == 'en', 'language choice is remembered')

    # 7. Old data still loads (backward compatibility)
    pg4 = page()
    old = {"learners": [{"id": "L9", "code": "Z9", "targets": [{"id": "x1", "name": "Old", "kind": "frequency", "def": ""}]}],
           "sessions": [{"id": "o1", "learnerId": "L9", "date": "2026-01-02", "setting": "School", "ms": 3600000,
                         "counts": {"x1": 2}, "durations": {}, "episodes": {}, "trials": {}, "abc": [], "notes": ""}],
           "live": None}
    pg4.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', old); pg4.reload(); pg4.wait_for_timeout(300)
    pg4.click('[data-act=open]')
    check('2 occurrences' in pg4.inner_text('.report'), 'data saved by version 1.0 still opens')

    check(not errors, 'no JavaScript errors' + (f': {errors}' if errors else ''))
    b.close()


if __name__ == '__main__':
    static_checks()
    with sync_playwright() as pw:
        browser_checks(pw)
    print(f'\n{len(failures)} failure(s)')
    sys.exit(1 if failures else 0)
