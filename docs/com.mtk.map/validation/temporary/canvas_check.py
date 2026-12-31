# TEMPORARY — graphics-only integration tests for the Canvas demonstration.
"""Session serialisation, fonts, palette, icons and orientation used by web.py."""
from pathlib import Path
import sys
import tempfile
from engine import Engine
import document as doc
from manager import lines, Console, listing
from web import Session, choose_font, window


def window_check(e, root):
    session = Session(e, root, example=True)
    state = session.update({})
    app, child = session.app, session.targets['0/0.2']
    assert app.page.items[0].payload['book']['chapter'] == '11'
    assert app.page.items[1].kind == 'buttons' and len(state['rows'][2]['buttons']) == 10
    assert [key for key, _ in state['rows'][0]['buttons']] == [
        'SIDE', 'FILES', 'COMMANDS', 'APPS', 'TERMINALS', 'OPTIONS']
    assert [x['height'] for x in state['styles'].values()] == ['20', '16', '18']
    duplicate = doc.external(e, (doc.DRAFT / 'layout.lmx').read_bytes())
    assert duplicate.items[1].kind == 'workspace'
    assert duplicate.items[1].payload.base(0) is None
    assert all(not p.folder for p in duplicate.items[1].payload.pages)
    assert b'data-find-form' in window() and b'data-half-page-down' in window()
    samples = [[0, 8, [8, 4, 9, 2, 8], 16, 10],
               [1, 12, [576] * 5, 13, 9], [1, 14, [576] * 5, 15, 11],
               [1, 15, [576] * 5, 17, 12], [2, 13, [640] * 5, 16, 10]]
    choice = choose_font(e, samples, ['a', 'b', 'c'], 16)
    assert (choice['name'], choice['size'], choice['cw'], choice['ch']) == ('b', 14, 10, 16)
    # The actual document requests the system monospace family only.
    mono = [[0, px, [640] * 5, px, px - 4] for px in (16, 18, 20)]
    session.update({'metrics': {k: mono for k in state['styles']}})
    assert {f['ch'] for f in session.fonts.values()} == {16, 18, 20}
    session.update({'path': '0/0.2', 'key': 'TAB'})
    assert child.side == 1 and app.side == 0
    for key in ('Fα', 'F10'):
        assert session.update({'path': '0/0.2', 'key': key})['focus'] == '0'
        assert app.running and child.running
    session.update({'path': '0/0.2', 'key': 'TOGGLE'})
    assert child.shown == 0 and app.shown == 1
    child.press('ENTER')
    assert child.console.log[-1] == 'Микс' and not app.console.text
    c = Console(log=['x'], text='а界бвгд', pos=3)
    shown = c.display(e, 5, 10, True)
    hidden = c.display(e, 5, 10, False)
    assert shown[0] == hidden[0] and shown[2] == 0
    assert hidden[2] == hidden[1] == 2 and hidden[3] == shown[3] == 1
    app.console.log = ['first', 'second']
    app.console.text, app.console.pos = 'echo Микс', 6
    projected = session.update({})['rows'][1]['child']
    assert projected['cursor'] == 0 and len(projected['lines']) == 1
    expanded = session.update(dict(path='0', key='TOGGLE'))['rows'][0]['child']
    assert expanded['cursor'] == 2 and expanded['lines'][2] == projected['lines'][0]
    assert (expanded['index'],expanded['column']) == (projected['index'],projected['column'])
    session.update(dict(path='0', key='TOGGLE'))
    app.console.text, app.console.pos = '', 0
    app.press('ESC')
    assert len(app.trail.entries) == 3 and app.trail.at == 1
    app.press('ENTER')
    assert app.page.items[2].payload is child and not child.shown
    app.visit(0)
    app.forward()
    app.press('UP')
    app.press('ENTER')
    assert len(app.trails[0].entries) == 3 and app.page.title == 'Справка' and app.full == 1
    app.press('ESC')
    assert app.trail.at == 1 and not app.full
    app.press('TOGGLE')
    assert len(session.update({})['rows']) == 1
    app.press('TOGGLE')
    app.press('TAB')
    app.press('SAMPLE')
    session.update({})
    assert '0/1.2' in session.targets
    assert session.targets['0/1.2'] is not child
    assert session.targets['0/1.2'].shown and not child.shown
    print('document-owned fonts, nested left/right workspaces, terminal and branching OK')


def source_view(e, root):
    raw = 'Глава:\r\n    ёж :int 42 # comment\r\n    note: "😀" # text\r\n'
    for suffix in ('.lm2', '.lm3', '.lmx', '.txt'):
        f = root / ('view' + suffix)
        f.write_bytes(raw.encode('utf-8-sig'))
        page = doc.publish(e, listing(e, f))
        assert [row.caption for row in page.items] == lines(raw)
        if suffix == '.txt':
            assert not page.diagnostic and all(not row.ink for row in page.items)
            continue
        assert page.diagnostic == (0, 0, 0)
        for row in page.items:
            assert len(row.ink) == len(row.caption)
        assert page.items[0].ink == 'hhhhhp'
        assert page.items[1].ink == '    nn pnnn mm ccccccccc'
        assert page.items[2].ink == '    hhhhp sss cccccc'
    status, ink = e.syntax('input:\n    value := call(42\n')
    assert status[0] and status[1] and 'ffffpmm' in ink
    status, ink = e.syntax('input:\n    ⛳ :int 5\n')
    assert not status[0] and ink[11] == 'n'
    status, ink = e.syntax('row:\n    a :: @Row\n    x := c.sqrt(4)\n')
    assert 'g oo onnn' in ink and 'ddddddpmp' in ink
    html = window().decode()
    for role in ('signature', 'number', 'name', 'call', 'door', 'head', 'operator', 'string', 'comment', 'punctuation'):
        assert '.lmx-token-' + role + '{color:#' in html
    print('Reader diagnostics, original Unicode ranges, CRLF, plain text and EGA roles OK')


def tools(e, root):
    import base64
    from unittest.mock import patch
    from desktop import applications

    directory = root / 'applications'
    icons = root / 'icons'
    folder = icons / '32x32/apps'
    directory.mkdir()
    folder.mkdir(parents=True)
    # Tiny test fixture. No installed applications are required.
    sample = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII='
    (folder / 'demo.png').write_bytes(base64.b64decode(sample))
    text = '[Desktop Entry]\nType=Application\nName=App\nName[ru]=Пример\nIcon=demo\nExec=never-run\n'
    (directory / 'demo.desktop').write_text(text)
    (directory / 'hidden.desktop').write_text(text + 'Hidden=true\n')
    (directory / 'escape.desktop').write_text(text.replace('Icon=demo', 'Icon=../../demo'))
    (root / 'outside').write_text(text)
    (directory / 'link.desktop').symlink_to(root / 'outside')
    apps = applications(directory, icons)
    assert len(apps) == 2 and apps[0].image == sample and not apps[1].image

    session = Session(e, root)
    # Desktop entries follow the built-in apps. Make the full menu visible.
    session.update(dict(width=1200, height=64, screenWidth=1200, screenHeight=900))
    app = session.app
    session.update({})
    assert [p.folder.name for p in app.pages] == ['MIX', 'LMX']
    assert app.upper == app.menus['F9'][1] and all(t.at == 0 for t in app.trails)
    raw = (doc.DRAFT / 'menus.lmx').read_bytes()
    try:
        e.tools(raw.replace(b'action: "audio"', b'action: "unknown"'), app.menus['APPS'][1])
    except ValueError:
        pass
    else:
        raise AssertionError('unknown launch action')

    def turn(key):
        return session.update(dict(path='0', key=key))['rows'][1]['child']

    def choose(key):
        index = next(i for i, item in enumerate(app.page.items) if item.key == key)
        return session.update(dict(path='0', index=index, open=True))['rows'][1]['child']

    for side in (0, 1):
        if app.side != side:
            turn('TAB')
        other = app.pages[1-side]
        assert turn('F9')['full'] == 1
        with patch('manager.applications', return_value=apps):
            launched = choose('APPS')
            assert not launched['full'] and app.side == side
            panel = launched['panels'][side]
            assert not any(item.key == 'APPS' for item in app.page.items)
        assert any(item.get('icon') == sample for item in panel['rows'])
        choose('desktop:demo.desktop')
        assert app.page.title == 'Пример' and 'never-run' not in str(app.page.raw)
        turn('ESC')
        choose('CALC')
        for char in '0.1 + 0.2':
            turn(char)
        turn('ENTER')
        assert app.page.title == 'Результат' and app.page.current.caption == '0.30'
        turn('ENTER')
        assert app.console.text == '0.30'
        choose('CONTINUE')
        assert app.page.editor.text == '0.30'
        for char in ' + 2':
            turn(char)
        turn('ENTER')
        assert app.page.current.caption == '2.30'
        choose('CORRECT')
        assert app.page.editor.text == '0.30 + 2'
        app.visit(0)
        turn('APPS')
        assert choose('PLAYER')['panels'][side]['media'] == 'FOLDER'
        session.update(dict(path='0', tracks=['1.mp3', '2.MP3'], folder='Папка'))
        assert app.page.current.payload == 'TRACK-0'
        assert turn('DOWN')['panels'][side]['media'] == 'TRACK-1'
        assert app.pages[1-side] is other
        app.visit(0)
    print('Applications, two sides, launcher icons, calculator continuation and audio directory OK')


def commands(e, root):
    session = Session(e, root)
    session.update(dict(width=1200, height=64, screenWidth=1200, screenHeight=900))
    app = session.app

    def command(line):
        app.visit(0)
        app.console.text = line
        app.console.pos = len(line)
        app.command()
        return app.page

    assert command('go: "2"').focus == 1
    assert command('menu: "FILES"').title == 'Файлы'
    assert command('application: "CALC"').title == 'Калькулятор'
    assert command('command: "F9"').title == 'Меню'
    from terminals import CODES
    for number, name in enumerate(('Fα', 'Fβ', 'Fγ'), 10):
        assert CODES[name] == 256 + number
        for key in (name, name.upper(), f'F{number}'):
            assert doc.canonical_key(key) == name
            app.running = True
            command(f'command: "{key}"')
            assert app.running == (number != 10)
    assert e.legacy(8, 'a :int 12', 0) == '12.00'
    assert e.legacy(8, 'a :int 40', 1) == '40.00'
    assert e.legacy(8, 'a + 2', 0) == '14.00'
    assert e.legacy(8, 'a + 2', 1) == '42.00'
    print('LMX commands and panel-local calculator variables OK')


def screens(e, root):
    session = Session(e, root, example=True)
    app = session.app
    def state(w,h):
        return session.update(dict(width=w, height=23, screenWidth=w, screenHeight=h))['rows']
    def turn(key):
        return session.update(dict(path='0', key=key))['rows'][1]['child']
    assert session.update({'playlist': [20, 3, 2, 1, 0, 0]}) == -1
    assert session.update({'playlist': [20, 3, 2, 1, 1, 0]}) == 0
    assert session.update({'playlist': [20, 3, 0, -1, 1, 0]}) == 2
    assert session.update({'playlist': [20, 3, 2, 1, 0, 1]}) != 2
    assert session.update({'playlist': [21, 250, 8000, -1]}) == -1
    assert session.update({'playlist': [21, 5000, 8000, 1]}) == 6000
    for w,h in [(900,500), (500,900), (500,500)]:
        rows = state(w,h)
        ws = rows[1]['child']
        assert [label for _, label in rows[0]['buttons']] == [
            'Panel', 'Files', 'Commands', 'Applications', 'Processes', 'Options']
        assert len(rows[2]['buttons']) == 10
        assert [k for k, _ in rows[2]['buttons']] == list(doc.FUNCTION_KEYS[:10])
        assert rows[2]['leading'] == int(h > w) and rows[0]['leading'] == 0
        assert rows[2]['columns'] == (5 if h > w else 10)
        assert ws['stacked'] == (h>w) and [p['side'] for p in ws['panels']] == [0,1]
        assert session.targets['0/0.2'].side == 0 and app.trail.at == 2
    assert turn('TAB')['active'] == 1
    assert turn('FILES')['active'] == 1 and not app.full and app.page.title == 'Файлы'
    assert turn('TAB')['active'] == 0
    assert turn('COMMANDS')['active'] == 0 and not app.full and app.page.title == 'Команды'
    for side in (0,1):
        if side != app.side:
            turn('TAB')
        assert turn('SIDE')['active'] == side and app.page.title == 'Панель'
        ws = turn('APPS')
        assert ws['active'] == side and not ws['full']
        assert {row['detail'] for row in ws['panels'][side]['rows']} >= {'CALC','PLAYER'}
        ws = turn('PLAYER')
        assert ws['panels'][side]['media'] == 'FOLDER'
        trails = [(t.at, t.entries[t.at]) for t in app.trails]
        ws = turn('OPTIONS')
        assert ws['full'] == 1 and len(ws['panels']) == 1
        turn('TAB')
        assert app.side == side
        turn('ESC')
        assert all(i==t.at and t.entries[i] is p for (i,p),t in zip(trails,app.trails))
        turn('EXPAND')
        assert not app.full
    app.visit(0)
    turn('DOWN')
    ws=turn('F3')
    assert ws['panels'][0]['expand'] and not ws['panels'][1]['expand']
    assert turn('EXPAND')['full'] == 2
    assert len(state(540,850)[1]['child']['panels']) == 1
    assert len(turn('ESC')['panels']) == 2 and app.side == 0
    turn('ESC')
    assert app.side == 1
    print('orientation, active panel menu, settings, MP3 controls and full preview OK')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    with Engine(sys.argv[1]) as engine:
        for test in (window_check, source_view, tools, screens, commands):
            with tempfile.TemporaryDirectory() as tmp:
                test(engine, Path(tmp))
