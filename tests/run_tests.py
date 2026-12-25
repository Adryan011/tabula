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

    # 8. Backup reminder and storage protection
    day = 86400000
    real = {"learners": [{"id": "L9", "code": "Z9", "targets": [{"id": "x1", "name": "Old", "kind": "frequency", "def": ""}]}],
            "sessions": [{"id": "r1", "learnerId": "L9", "date": "2026-12-01", "setting": "Home", "ms": 600000,
                          "counts": {"x1": 1}, "durations": {}, "episodes": {}, "trials": {}, "abc": [], "notes": ""}],
            "live": None}

    def with_backup(p, data, bk):
        p.evaluate('([d,b])=>{localStorage.setItem("tabula.v1",JSON.stringify(d));'
                   'if(b===null)localStorage.removeItem("tabula.backup");else localStorage.setItem("tabula.backup",JSON.stringify(b))}', [data, bk])
        p.reload(); p.wait_for_timeout(300)
        return p.locator('#bkRemind').count() == 1

    pg5 = page(width=390)
    check(pg5.locator('#bkRemind').count() == 0, 'no backup reminder for sample data')
    check(with_backup(pg5, real, None), 'backup reminder shows when no backup was ever made')
    old_bk = pg5.evaluate('Date.now()') - 10 * day
    check(with_backup(pg5, real, {"last": old_bk}), 'backup reminder shows when the last backup is over 7 days old')
    check('10 days ago' in pg5.inner_text('#bkRemind'), 'backup reminder says how old the last backup is')
    check(not with_backup(pg5, real, {"last": pg5.evaluate('Date.now()') - 2 * day}), 'no backup reminder after a recent backup')
    check(not with_backup(pg5, dict(real, sample=True), None), 'no backup reminder when the data is sample data')
    check(with_backup(pg5, real, None), 'backup reminder is back for the next checks')
    check(pg5.evaluate('document.documentElement.scrollWidth') <= 390, 'backup reminder fits a phone screen')
    pg5.click('[data-act=later]'); pg5.wait_for_timeout(200)
    check(pg5.locator('#bkRemind').count() == 0, 'backup reminder can be dismissed')
    pg5.reload(); pg5.wait_for_timeout(300)
    check(pg5.locator('#bkRemind').count() == 0, 'dismissed reminder stays hidden for a day')
    check(with_backup(pg5, real, {"later": pg5.evaluate('Date.now()') - 2 * day}), 'dismissed reminder returns after a day')
    pg5.click('[data-act=gobackup]'); pg5.wait_for_timeout(200)
    check(pg5.evaluate('location.hash') == '#data' and pg5.evaluate('document.activeElement.dataset.f') == 'json',
          'Back up now opens the backup download')
    check('Home Screen' in pg5.inner_text('main'), 'data tab explains adding Tabula to the Home Screen')
    check('not made a backup' in pg5.inner_text('#lastBk'), 'data tab says no backup was made yet')
    with pg5.expect_download():
        pg5.click('[data-act=dl][data-f=json]')
    check('Last backup' in pg5.inner_text('#lastBk'), 'downloading a backup records its date')
    check(pg5.evaluate('JSON.parse(localStorage.getItem("tabula.v1")).sessions.length') == 1 and
          'last' not in pg5.evaluate('localStorage.getItem("tabula.v1")'), 'backup date is kept apart from the saved data')
    pg5.click('[data-tab=session]'); pg5.wait_for_timeout(200)
    check(pg5.locator('#bkRemind').count() == 0, 'backup reminder disappears after a backup')
    # Copy backup also counts as a backup
    pg5.context.grant_permissions(['clipboard-read', 'clipboard-write'])
    with_backup(pg5, real, None)
    pg5.click('[data-tab=data]'); pg5.click('[data-act=copy][data-f=json]'); pg5.wait_for_timeout(300)
    check('Last backup' in pg5.inner_text('#lastBk'), 'copying a backup records its date')
    pg5.click('[data-act=copy][data-f=csv]'); pg5.wait_for_timeout(200)
    # Spanish reminder
    pg6 = page(width=390, locale='es-ES')
    with_backup(pg6, real, None)
    check('Haz una copia de seguridad' in pg6.inner_text('#bkRemind'), 'backup reminder is in Spanish')

    # Persistent storage: requested when there is real data; page still works without navigator.storage
    ctx = b.new_context(locale='en-US')
    ctx.add_init_script('window.__persist=0;Object.defineProperty(Navigator.prototype,"storage",{configurable:true,get:()=>({'
                        'persisted:()=>Promise.resolve(false),persist:()=>{window.__persist++;return Promise.resolve(true)}})})')
    p7 = ctx.new_page(); p7.on('pageerror', lambda e: errors.append(str(e)))
    p7.goto(APP); p7.wait_for_timeout(300)
    check(p7.evaluate('window.__persist') == 0, 'persistent storage is not requested for sample data')
    p7.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', real); p7.reload(); p7.wait_for_timeout(300)
    check(p7.evaluate('window.__persist') == 1, 'persistent storage is requested when there is real data')
    ctx.close()
    ctx = b.new_context(locale='en-US')
    ctx.add_init_script('Object.defineProperty(Navigator.prototype,"storage",{configurable:true,get:()=>undefined})')
    p8 = ctx.new_page(); p8.on('pageerror', lambda e: errors.append(str(e)))
    p8.goto(APP); p8.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', real); p8.reload(); p8.wait_for_timeout(300)
    check(p8.locator('#bkRemind').count() == 1 and p8.locator('#startForm').count() == 1,
          'page still loads when navigator.storage is missing')
    ctx.close()

    # 9. Moving to the Home Screen on iPhone and iPad (the Home Screen app has its own storage)
    pg9 = page(width=390)
    check(pg9.locator('#moveNote').count() == 0, 'no "Moving from Safari" note in the browser')
    pg9.click('[data-tab=data]')
    check(pg9.locator('#moveSteps li').count() == 3 and 'Download backup' in pg9.inner_text('#moveSteps'),
          'data tab gives the three steps: back up, add to Home Screen, import')

    def standalone_page(locale='en-US', how='ios'):
        c = b.new_context(locale=locale, viewport={'width': 390, 'height': 844})
        if how == 'ios':
            c.add_init_script('Object.defineProperty(Navigator.prototype,"standalone",{configurable:true,get:()=>true})')
        else:
            c.add_init_script('const _mm=window.matchMedia.bind(window);window.matchMedia=q=>q.includes("display-mode: standalone")?'
                              '{matches:true,media:q,addEventListener(){},removeEventListener(){},addListener(){},removeListener(){}}:_mm(q)')
        p = c.new_page(); p.on('pageerror', lambda e: errors.append(str(e)))
        p.goto(APP); p.wait_for_timeout(300)
        return c, p

    ctx, p9 = standalone_page()
    check(p9.locator('#moveNote').count() == 1, 'Home Screen app with sample data shows "Moving from Safari?"')
    check(p9.evaluate('document.documentElement.scrollWidth') <= 390, '"Moving from Safari?" note fits a phone screen')
    p9.click('[data-act=goimport]'); p9.wait_for_timeout(200)
    check(p9.evaluate('location.hash') == '#data' and p9.evaluate('document.activeElement.id') == 'importFile',
          'the note\'s button opens the import section')
    check(p9.locator('#moveSteps').count() == 0, 'Home Screen advice is hidden when Tabula runs from the Home Screen')
    p9.fill('#importText', json.dumps(real)); p9.click('[data-act=importtext]'); p9.click('#dlgYes'); p9.wait_for_timeout(200)
    p9.click('[data-tab=session]'); p9.wait_for_timeout(200)
    check(p9.locator('#moveNote').count() == 0 and 'Z9' in p9.inner_text('main'), 'note goes away once a backup is imported')
    p9.click('[data-tab=data]'); p9.click('[data-act=reset]'); p9.click('#dlgYes'); p9.click('[data-tab=session]'); p9.wait_for_timeout(200)
    check(p9.locator('#moveNote').count() == 1, 'note shows in an empty Home Screen app')
    p9.click('[data-act=nomove]'); p9.wait_for_timeout(200)
    check(p9.locator('#moveNote').count() == 0, 'note can be dismissed with Not now')
    p9.reload(); p9.wait_for_timeout(300)
    check(p9.locator('#moveNote').count() == 0, 'dismissed note stays hidden')
    check(p9.evaluate('JSON.parse(localStorage.getItem("tabula.backup")).nomove') == 1 and
          'nomove' not in p9.evaluate('localStorage.getItem("tabula.v1")'), 'dismissal is kept apart from the saved data')
    ctx.close()
    ctx, p10 = standalone_page(how='display-mode')
    check(p10.locator('#moveNote').count() == 1, 'display-mode standalone is detected too')
    p10.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', real); p10.reload(); p10.wait_for_timeout(300)
    check(p10.locator('#moveNote').count() == 0, 'no note when the Home Screen app already has real data')
    ctx.close()
    ctx, p11 = standalone_page(locale='es-ES')
    check('¿Vienes de Safari?' in p11.inner_text('#moveNote'), '"Moving from Safari?" note is in Spanish')
    ctx.close()
    pg12 = page(width=390, locale='es-ES'); pg12.click('[data-tab=data]')
    check('pantalla de inicio' in pg12.inner_text('#moveSteps'), 'Home Screen steps are in Spanish')

    # 10. Edit targets without losing past data
    pe = page(width=390)
    state = lambda: pe.evaluate('JSON.parse(localStorage.getItem("tabula.v1"))')
    tgt = lambda tid: next(t for t in state()['learners'][0]['targets'] if t['id'] == tid)
    pe.click('[data-tab=learners]')
    pe.click('[data-act=edittarget][data-t=t3]'); pe.wait_for_timeout(200)
    check(pe.locator('#editTarget').count() == 1 and pe.input_value('#editTarget input[name=name]') == 'Mand for break',
          'Edit opens a form filled in with the target')
    check(pe.evaluate('document.documentElement.scrollWidth') <= 390, 'edit form fits a phone screen')
    pe.fill('#editTarget input[name=name]', 'Mand for a break')
    pe.fill('#editTarget textarea[name=def]', 'New definition text')
    pe.click('#editTarget button.primary'); pe.wait_for_timeout(200)
    t3 = tgt('t3')
    check(t3['name'] == 'Mand for a break' and t3['def'] == 'New definition text' and t3.get('goal') == 80 and len(t3.get('phases', [])) == 1,
          'name and definition change, goal and phase lines are kept')
    check(pe.locator('#editTarget').count() == 0 and 'Mand for a break' in pe.inner_text('main'), 'saved edit shows in the target list')
    before = len([s for s in state()['sessions'] if 't3' in s.get('trials', {})])
    check(before == 8, 'renamed target keeps all its past sessions')
    pe.click('[data-tab=graphs]'); pe.select_option('#gT', 't3'); pe.wait_for_timeout(300)
    check(pe.locator('#chart circle').count() == before, 'renamed target still graphs every past session')
    # Interval length: past sessions keep the length they were recorded with.
    pe.click('[data-tab=learners]'); pe.click('[data-act=edittarget][data-t=t5]'); pe.wait_for_timeout(200)
    pe.fill('#editTarget input[name=len]', '15'); pe.click('#editTarget button.primary'); pe.wait_for_timeout(200)
    check(tgt('t5')['len'] == 15 and all(s['iv']['t5'].get('len') == 30 for s in state()['sessions'] if 't5' in s.get('iv', {})),
          'changing interval length keeps 30 s on past sessions')
    # Task-analysis steps: past scoring is unchanged.
    pe.click('[data-tab=session]'); pe.click('[data-act=open] >> nth=0'); pe.wait_for_timeout(200)
    old_report = pe.inner_text('.report')
    check('30 s' in old_report, 'past session summary still shows the old interval length')
    pe.click('[data-tab=learners]'); pe.click('[data-act=edittarget][data-t=t6]'); pe.wait_for_timeout(200)
    pe.fill('#editTarget textarea[name=steps]', 'Turn on water\nWash hands\nTurn off water')
    pe.click('#editTarget button.primary'); pe.wait_for_timeout(200)
    check(tgt('t6')['steps'] == ['Turn on water', 'Wash hands', 'Turn off water'], 'task-analysis steps can be changed')
    check(all(len(s['taSteps']['t6']) == 7 for s in state()['sessions'] if s.get('chains', {}).get('t6')),
          'past sessions keep the 7 steps they were scored with')
    pe.click('[data-tab=session]'); pe.click('[data-act=open] >> nth=0'); pe.wait_for_timeout(200)
    new_report = pe.inner_text('.report')
    pick = lambda txt, key: next(l for l in txt.split('\n') if key in l)
    check('7 steps' in new_report and pick(new_report, 'steps independent') == pick(old_report, 'steps independent'),
          'past session summary keeps its steps and % independent after the edit')
    pe.click('[data-tab=learners]'); pe.click('[data-act=edittarget][data-t=t6]')
    pe.fill('#editTarget textarea[name=steps]', '  \n '); pe.click('#editTarget button.primary'); pe.wait_for_timeout(200)
    check(len(tgt('t6')['steps']) == 3 and pe.locator('#editTarget').count() == 1, 'steps cannot be emptied')
    pe.click('[data-act=canceledit]'); pe.wait_for_timeout(100)
    check(pe.locator('#editTarget').count() == 0, 'Cancel closes the edit form')
    # A new session uses the edited target and saves what it was recorded with.
    pe.click('[data-tab=session]'); pe.click('text=Start session'); pe.wait_for_timeout(200)
    check(pe.locator('#card-t6 .step').count() == 3 and '15 s' in pe.inner_text('#card-t5'), 'a new session uses the edited steps and length')
    pe.click('#card-t6 [data-act=step][data-i="0"][data-c="+"]')
    pe.click('[data-tab=learners]'); pe.wait_for_timeout(100)
    check(pe.locator('[data-act=edittarget]').count() == 0 and 'end the current session' in pe.inner_text('main'),
          'targets cannot be edited during that learner\'s session')
    pe.click('[data-tab=session]'); pe.click('[data-act=end]'); pe.click('#dlgYes'); pe.wait_for_timeout(200)
    last = state()['sessions'][-1]
    check(last['taSteps']['t6'] == ['Turn on water', 'Wash hands', 'Turn off water'] and last['iv'].get('t5', {}).get('len', 15) == 15,
          'a new session stores the steps it was recorded with')
    # Data saved by version 1.0 can be edited.
    pe.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', old); pe.reload(); pe.wait_for_timeout(300)
    pe.click('[data-tab=learners]'); pe.click('[data-act=edittarget]'); pe.fill('#editTarget input[name=name]', 'Old renamed')
    pe.click('#editTarget button.primary'); pe.wait_for_timeout(200)
    pe.click('[data-tab=session]'); pe.click('[data-act=open]')
    check('Old renamed' in pe.inner_text('.report') and '2 occurrences' in pe.inner_text('.report'), 'a target from version 1.0 data can be edited')
    pes = page(width=390, locale='es-ES'); pes.click('[data-tab=learners]'); pes.click('[data-act=edittarget][data-t=t5]')
    check('Editar objetivo' in pes.inner_text('#editTarget') and 'duración de intervalo' in pes.inner_text('#editTarget'), 'edit form is in Spanish')

    # 11. Edit a saved session: changes save straight away, the session is marked edited, its length never changes
    pd = page(width=390)
    sess = lambda sid: next(s for s in pd.evaluate('JSON.parse(localStorage.getItem("tabula.v1"))')['sessions'] if s['id'] == sid)
    sid = pd.get_attribute('[data-act=open] >> nth=0', 'data-s')
    pd.click('[data-act=open] >> nth=0'); pd.wait_for_timeout(200)
    check(pd.locator('#edLine').count() == 0, 'an unedited session is not marked edited')
    pd.click('[data-act=edsess]'); pd.wait_for_timeout(200)
    orig = sess(sid)
    check('edited' not in orig, 'opening the editor does not mark the session edited')
    check(pd.locator('[data-ed=date]').count() == 1 and '2:00:00' in pd.inner_text('main'), 'Edit session opens the edit screen with the recorded length')
    check(pd.evaluate('document.documentElement.scrollWidth') <= 390, 'edit screen fits a phone screen')
    small = pd.evaluate('''[...document.querySelectorAll('main button, main select, main input')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<44).map(e=>e.outerHTML.slice(0,60))''')
    check(not small, 'edit screen controls are at least 44 px tall' + (f' ({small})' if small else ''))
    pd.click('[data-act=eddone]'); pd.wait_for_timeout(200)
    check('edited' not in sess(sid) and pd.locator('#edLine').count() == 0, 'opening and closing the editor without changes does not mark the session edited')
    pd.click('[data-act=edsess]'); pd.wait_for_timeout(200)
    pd.fill('[data-ed=count][data-t=t1]', '7')
    check(sess(sid)['counts']['t1'] == 7, 'frequency count edit saves straight away')
    check(sess(sid).get('edited') == pd.evaluate('(d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0"))(new Date())'),
          'an edit marks the session with today\'s date')
    check('7 occurrences · 3.5 per hour' in pd.inner_text('#ed-t1'), 'edited result shows at once, with the rate from the recorded length')
    pd.select_option('[data-ed=trial][data-t=t3][data-i="0"]', '-')
    pd.click('#ed-t3 [data-act=edtrial][data-c=V]'); pd.wait_for_timeout(150)
    t3 = sess(sid)['trials']['t3']
    check(t3[0] == '-' and len(t3) == 11 and t3[-1] == 'V', 'a trial can be changed and a trial added')
    pd.click('#ed-t3 [data-act=edtrialrm]'); pd.wait_for_timeout(150)
    check(len(sess(sid)['trials']['t3']) == 10, 'the last trial can be removed')
    pd.fill('[data-ed=dur][data-u=m][data-t=t2]', '3'); pd.fill('[data-ed=dur][data-u=s][data-t=t2]', '30')
    check(sess(sid)['durations']['t2'] == 210000, 'duration can be corrected in minutes and seconds')
    pd.select_option('[data-ed=iv][data-t=t5][data-i="0"]', '')
    check(sess(sid)['iv']['t5']['res'][0] is None, 'an interval can be set to not scored')
    pd.select_option('[data-ed=step][data-t=t6][data-r="0"][data-i="6"]', 'FP')
    check(sess(sid)['chains']['t6'][0][6] == 'FP', 'a task-analysis step can be rescored')
    pd.fill('[data-ed=date]', '2026-01-15'); pd.select_option('[data-ed=setting]', 'Clinic')
    pd.fill('[data-ed=notes]', 'Corrected note')
    pd.fill('[data-ed=abc][data-k=a][data-i="0"]', 'Transition')
    pd.click('[data-act=edaddabc]'); pd.wait_for_timeout(150)
    pd.fill('[data-ed=abc][data-k=time][data-i="1"]', '11:05'); pd.fill('[data-ed=abc][data-k=b][data-i="1"]', 'Elopement')
    pd.click('[data-act=edaddabc]'); pd.wait_for_timeout(150)  # a blank entry left empty is dropped
    s = sess(sid)
    check(s['date'] == '2026-01-15' and s['setting'] == 'Clinic' and s['notes'] == 'Corrected note', 'date, setting and notes can be edited')
    check(s['abc'][0]['a'] == 'Transition' and s['abc'][1]['time'] == '11:05' and s['ms'] == orig['ms'], 'ABC entries can be edited and added; the session length is unchanged')
    pd.click('[data-act=eddone] >> nth=0'); pd.wait_for_timeout(200)
    rep = pd.inner_text('.report')
    check(len(sess(sid)['abc']) == 2, 'an empty new ABC entry is dropped when editing is done')
    check(pd.locator('#edLine').count() == 1 and 'Edited' in rep and 'Corrected note' in rep and 'Clinic' in rep and '2:00:00' in rep,
          'the summary shows Edited with the date and the corrected data')
    check(pd.evaluate('getComputedStyle(document.querySelector("#edLine")).display') != 'none' and
          pd.locator('#edLine').evaluate('e=>!e.closest(".noprint")'), 'the Edited line is part of the printed summary')
    pd.click('[data-act=back]'); pd.wait_for_timeout(200)
    check(pd.locator('.edtag').count() == 1, 'session history shows Edited on the edited session only')
    pd.context.grant_permissions(['clipboard-read', 'clipboard-write'])
    pd.click('[data-tab=data]'); pd.click('[data-act=copy][data-f=csv]'); pd.wait_for_timeout(300)
    csvtxt = pd.evaluate('navigator.clipboard.readText()').split('\n')
    check(csvtxt[0].endswith(',edited') and any(l.startswith('2026-01-15') and l.endswith(sess(sid)['edited']) for l in csvtxt[1:]),
          'CSV export has an edited column with the date')
    pd.click('[data-tab=session]'); pd.wait_for_timeout(150)
    pd.click('[data-act=open] >> nth=-1'); pd.click('[data-act=edsess]'); pd.wait_for_timeout(150)
    pd.click('[data-act=eddelabc][data-i="1"]'); pd.wait_for_timeout(150)
    check(len(sess(sid)['abc']) == 1, 'an ABC entry can be removed')
    pd.fill('[data-ed=count][data-t=t1]', ''); pd.click('[data-act=eddone] >> nth=0'); pd.wait_for_timeout(150)
    check('t1' not in sess(sid)['counts'] and 'Elopement' not in pd.inner_text('.report table'), 'clearing a count removes that result')
    pd.click('[data-tab=graphs]'); pd.select_option('#gT', 't3'); pd.wait_for_timeout(300)
    check('2026-01-15' in pd.inner_text('main'), 'graphs use the edited date')
    # Data saved by version 1.0 can be edited, and other sessions stay unedited
    pd.evaluate('d=>localStorage.setItem("tabula.v1",JSON.stringify(d))', old); pd.reload(); pd.wait_for_timeout(300)
    pd.click('[data-tab=session]'); pd.click('[data-act=open]'); pd.click('[data-act=edsess]'); pd.wait_for_timeout(150)
    pd.fill('[data-ed=count][data-t=x1]', '4'); pd.click('[data-act=eddone] >> nth=0'); pd.wait_for_timeout(150)
    check('4 occurrences' in pd.inner_text('.report') and pd.locator('#edLine').count() == 1, 'a session from version 1.0 data can be edited')
    pde = page(width=1100, locale='es-ES'); pde.click('[data-act=open] >> nth=0'); pde.click('[data-act=edsess]'); pde.wait_for_timeout(150)
    check('Editar sesión' in pde.inner_text('main') and 'Terminar de editar' in pde.inner_text('main'), 'edit screen is in Spanish')
    pde.fill('[data-ed=count][data-t=t1]', '2'); pde.click('[data-act=eddone] >> nth=0'); pde.wait_for_timeout(150)
    check('Editada' in pde.inner_text('#edLine'), 'Edited mark is in Spanish')

    check(not errors, 'no JavaScript errors' + (f': {errors}' if errors else ''))
    b.close()


def resource_checks(pw):
    """The free resources in resources/: pages, links, PDFs, privacy and the IOA formulas."""
    res = ROOT / 'resources'
    pages = sorted(res.glob('*.html'))
    check(len(pages) >= 7, f'resources has its pages ({len(pages)} found)')
    # Privacy: resource pages never talk to a server either.
    for f in pages + [res / 'site.js']:
        txt = f.read_text(encoding='utf-8')
        for bad in ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'WebSocket', 'gtag(']:
            check(bad not in txt, f'{f.name}: no network call ({bad})')
    # Every relative link points at a file that exists.
    missing = []
    for f in pages:
        for href in re.findall(r'(?:href|src)="([^"#:]+)(?:#[^"]*)?"', f.read_text(encoding='utf-8')):
            if href.startswith(('http', '//', 'mailto')) or '${' in href:
                continue
            target = (f.parent / href).resolve()
            if target.is_dir():
                target = target / 'index.html'
            if not target.exists():
                missing.append(f'{f.name} -> {href}')
    check(not missing, 'resource links all resolve' + (f' (missing: {missing})' if missing else ''))
    # One PDF per data sheet and language.
    sheet_ids = re.findall(r"\{id:'([a-z]+)'", (res / 'sheets.html').read_text(encoding='utf-8'))
    pdfs = [res / 'pdf' / l / f'{i}.pdf' for l in ('en', 'es') for i in sheet_ids]
    check(len(sheet_ids) >= 7 and all(p.exists() for p in pdfs), f'a PDF exists for each of the {len(sheet_ids)} data sheets in both languages')

    b = pw.chromium.launch()
    errors = []
    for f in pages:
        for lang in ('en', 'es'):
            pg = b.new_page(viewport={'width': 360, 'height': 800})
            pg.on('pageerror', lambda e, n=f.name: errors.append(f'{n}: {e}'))
            pg.goto('file://' + str(f))
            pg.evaluate('l => window.tabulaSetLang(l)', lang)
            pg.wait_for_timeout(200)
            ok = pg.evaluate('document.documentElement.lang') == lang and pg.locator('#langBtn').is_visible()
            visible_h1 = pg.locator('h1:visible').count()
            wide = pg.evaluate('document.documentElement.scrollWidth')
            check(ok and visible_h1 == 1, f'{f.name} ({lang}): switches language and shows one heading')
            if f.name != 'sheets.html':  # the paper preview scrolls inside its own box
                check(wide <= 360, f'{f.name} ({lang}): no sideways scrolling on a phone ({wide}px)')
            pg.close()
    # IOA formulas against hand-worked answers.
    pg = b.new_page()
    pg.goto('file://' + str(res / 'ioa.html'))
    cases = {
        'IOA.totalCount(10,12)': 83.3, 'IOA.totalCount(0,0)': 100, 'IOA.totalDuration(330,360)': 91.7,
        'IOA.meanCountPerInterval([2,0,1,3,0,1],[2,0,2,3,0,1])': 91.7,
        'IOA.exactCountPerInterval([2,0,1,3,0,1],[2,0,2,3,0,1])': 83.3,
        'IOA.meanDurationPerOccurrence([40,70,25],[45,60,25])': 91.5,
        'IOA.trialByTrial(["+","+","-","V"],["+","+","-","+"])': 75,
        'IOA.intervalByInterval([1,0,0,1,0,0,0,1,0,0].map(Boolean),[1,0,0,0,0,0,0,1,0,1].map(Boolean))': 80,
        'IOA.scoredInterval([1,0,0,1,0,0,0,1,0,0].map(Boolean),[1,0,0,0,0,0,0,1,0,1].map(Boolean))': 50,
        'IOA.unscoredInterval([1,0,0,1,0,0,0,1,0,0].map(Boolean),[1,0,0,0,0,0,0,1,0,1].map(Boolean))': 75,
        'IOA.scoredInterval([false,false],[false,false])': None,
    }
    for js, exp in cases.items():
        got = pg.evaluate(js)
        check(got == exp, f'IOA {js.split("(")[0][4:]}: {got} (expected {exp})')
    pg.click('[data-m="interval"]'); pg.fill('textarea[name=a]', '++-'); pg.fill('textarea[name=b]', '++')
    check('3' in pg.inner_text('#out') and '2' in pg.inner_text('#out'), 'IOA explains records of different lengths')
    pg.close()
    # The app links to the resources.
    pg = b.new_page(); pg.goto(APP); pg.wait_for_timeout(300); pg.click('[data-tab=data]')
    check(pg.locator('a[href="resources/"]').count() == 1, 'the app links to Resources')
    pg.close()
    check(not errors, 'no JavaScript errors on resource pages' + (f': {errors}' if errors else ''))
    b.close()


def offline_checks(pw):
    """Offline use: manifest, icons and the service worker (sw.js)."""
    import functools, http.server, shutil, struct, tempfile, threading
    sw = (ROOT / 'sw.js').read_text(encoding='utf-8')
    # The manifest and its icons.
    man = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    check(man.get('display') == 'standalone' and man.get('start_url') == './' and man.get('name') == 'Tabula',
          'manifest names Tabula, starts at ./ and opens standalone')

    def png_size(p):
        b = p.read_bytes()
        return struct.unpack('>II', b[16:24]) if b[:8] == b'\x89PNG\r\n\x1a\n' else None
    bad = [i['src'] for i in man['icons'] if png_size(ROOT / i['src']) != tuple(int(x) for x in i['sizes'].split('x'))]
    check(not bad and any(i.get('purpose') == 'maskable' for i in man['icons']), 'manifest icons are PNGs of the stated size, with a maskable one' + (f' (bad: {bad})' if bad else ''))
    check(png_size(ROOT / 'apple-touch-icon.png') == (180, 180), 'apple-touch-icon is a 180 px PNG for iPhone and iPad')
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    check('rel="manifest" href="manifest.json"' in html and 'rel="apple-touch-icon" href="apple-touch-icon.png"' in html,
          'index.html links the manifest and the Home Screen icon')
    # The service worker's file list and rules.
    pdfs = re.search(r"const PDFS=\[([^\]]*)\]", sw).group(1)
    core = re.findall(r"'([^']+)'", re.search(r"const CORE=\[(.*?)\];", sw, re.S).group(1))
    core = [c for c in core if not c.endswith('/') and not c.startswith('.')] + [f'resources/pdf/{l}/{p}.pdf' for l in ('en', 'es') for p in re.findall(r"'(\w+)'", pdfs)]
    missing = [c for c in core if not (ROOT / c).exists()]
    check(not missing, 'every file the service worker saves exists' + (f' (missing: {missing})' if missing else ''))
    res = ROOT / 'resources'
    wanted = [str(p.relative_to(ROOT)) for p in list(res.glob('*.html')) + list(res.glob('*.css')) + list(res.glob('*.js')) + list(res.glob('pdf/*/*.pdf'))]
    left = sorted(set(wanted) - set(core))
    check(not left, 'the service worker saves every resource page, PDF, style and script' + (f' (not saved: {left})' if left else ''))
    newest = re.search(r'^## (\d+\.\d+\.\d+)', (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8'), re.M).group(1)
    check(f"const CACHE='tabula-app-{newest}'" in sw, f'service worker cache name matches the newest version ({newest})')
    for bad in ['POST', 'sendBeacon', 'XMLHttpRequest', 'WebSocket', 'localStorage', 'importScripts']:
        check(bad not in sw, f'service worker never sends or reads data ({bad})')
    check("r.method!=='GET')return" in sw and "library/')" in sw and "startsWith('tabula-app-')" in sw,
          'service worker handles only GET, skips library/ and deletes only its own old caches')

    # In a browser, served over http like the live site.
    tmp = pathlib.Path(tempfile.mkdtemp())
    site = tmp / 'tabula'
    shutil.copytree(ROOT, site, ignore=shutil.ignore_patterns('.git', 'tests', 'docs', '__pycache__'))
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(tmp))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://127.0.0.1:{srv.server_port}/tabula/'
    b = pw.chromium.launch()
    errors = []
    ctx = b.new_context(locale='en-US', viewport={'width': 390, 'height': 844})
    p = ctx.new_page()
    p.on('pageerror', lambda e: errors.append(str(e)))
    # Caches left by an older version and by Tabula Kids.
    p.goto(url + 'manifest.json')
    p.evaluate('Promise.all([caches.open("tabula-app-0.0.1"),caches.open("tabula-kids-test")])')
    p.goto(url); p.evaluate('navigator.serviceWorker.ready'); p.wait_for_timeout(500)
    keys = p.evaluate('caches.keys()')
    check(f'tabula-app-{newest}' in keys and 'tabula-app-0.0.1' not in keys and 'tabula-kids-test' in keys,
          f'service worker installs, deletes its old cache and keeps Tabula Kids\' cache ({keys})')
    p.reload(); p.wait_for_timeout(300)
    check(p.evaluate('!!navigator.serviceWorker.controller'), 'service worker controls the app after a reload')
    p.click('text=Start session'); p.click('#card-t1 [data-act=tap]'); p.wait_for_timeout(200)
    # Network first: a newer index.html on the server reaches the page while online.
    idx = site / 'index.html'
    idx.write_text(idx.read_text(encoding='utf-8').replace('<title>', '<meta name="tabula-test" content="v2"><title>'), encoding='utf-8')
    p.reload(); p.wait_for_timeout(400)
    check(p.locator('meta[name=tabula-test]').count() == 1, 'online, the newest index.html is shown (network first)')
    ctx.set_offline(True)
    p.reload(); p.wait_for_timeout(400)
    check(p.locator('#clock').count() == 1 and p.inner_text('#card-t1 .tally') == '1', 'offline, the app opens and the live session is still there')
    check(p.locator('meta[name=tabula-test]').count() == 1, 'offline, the saved copy is the newest one seen')
    p.goto(url + 'resources/ioa.html'); p.wait_for_timeout(300)
    check(p.evaluate('typeof IOA') == 'object', 'offline, the IOA calculator opens')
    p.goto(url + 'resources/'); p.wait_for_timeout(300)
    check(p.locator('h1:visible').count() == 1, 'offline, the resources hub opens')
    check(p.evaluate(f'caches.match("{url}resources/pdf/es/dtt.pdf").then(r=>!!r&&r.ok)'), 'offline, the PDF data sheets are saved')
    ctx.set_offline(False)
    p.goto(url + 'library/'); p.wait_for_timeout(800)
    lib = p.evaluate(f'caches.open("tabula-app-{newest}").then(c=>c.keys()).then(ks=>ks.filter(r=>r.url.includes("/library/")).length)')
    check(lib == 0, 'the app\'s service worker leaves Tabula Kids (library/) alone')
    # A downloaded copy opened as a file still works, without a service worker.
    pf = b.new_page(); pf.on('pageerror', lambda e: errors.append(str(e))); pf.goto(APP); pf.wait_for_timeout(300)
    check(pf.locator('#startForm').count() == 1 and not pf.evaluate('!!navigator.serviceWorker?.controller'), 'index.html opened as a file works without a service worker')
    pf.click('[data-tab=data]')
    check('without internet' in pf.inner_text('main'), 'data tab says Tabula works without internet')
    check(not errors, 'no JavaScript errors offline' + (f': {errors}' if errors else ''))
    b.close(); srv.shutdown(); shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    static_checks()
    with sync_playwright() as pw:
        browser_checks(pw)
        resource_checks(pw)
        offline_checks(pw)
    print(f'\n{len(failures)} failure(s)')
    sys.exit(1 if failures else 0)
