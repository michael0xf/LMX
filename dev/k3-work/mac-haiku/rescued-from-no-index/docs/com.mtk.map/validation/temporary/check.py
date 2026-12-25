# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Offline checks, Linux, Python 3.10+, with the actual kernel-3 Reader."""
from pathlib import Path
import sys
import tempfile
from engine import Engine
import document as doc
from manager import Manager, paragraphs, lines, Console, listing
from web import Session, choose_font, window


def paths(e):
    huge = '7' * 200
    assert e.canonical('003.017.4.0.0002') == '3.17.4.0.2'
    assert e.canonical('00.' + huge) == '0.' + huge
    assert e.canonical('.'.join(['01'] * 150)) == '.'.join(['1'] * 150)
    for path in ['', 'a.b.c.d.e', '.1', '2.', '1..2', '-1', '+2', '0x10', '1/2', '1 2']:
        try:
            e.canonical(path)
        except ValueError:
            continue
        raise AssertionError(path)
    assert e.pair('3.1', '3.10.7')[2] == 0
    assert e.owner('3.17.4.2', [('3.017', 'x'), ('3', 'y')]) == 'x'
    assert e.owner('3.170.4.2', [('3.17', 'x')]) is None
    try:
        e.owner('3', [('3', 'x'), ('003', 'y')])
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate owner')
    occupied = ['1.1', '1.2.3', '1.009', '1.100', '1.10', '2.8', '1.' + huge]
    assert e.neighbour('1.10', occupied, -1) == '1.9'
    assert e.neighbour('1.10', occupied, 1) == '1.100'
    assert e.neighbour('1.100', occupied, 1) == '1.' + huge
    assert e.neighbour('1.1', occupied, -1) is None
    assert e.run(7, 1, 2, 0, 1, 0) == (400,)
    assert e.run(7, 1, 0, 0, 1, 0) == (411,)
    assert e.run(8, 1, 1, 0, 1, 1) == (503,)
    assert e.run(8, 1, 1, 1, 0, 1) == (403,)
    assert e.run(8, 1, 1, 1, 1, 0) == (500,)
    assert e.run(9, 1, 1, 1, 3, 4) == (3,)
    assert e.run(9, 0, 1, 1, 3, 4) == (1,)
    print('paths, sparse bunches, route and owner decisions OK')


def viewer(e, root):
    left, right = root / 'left', root / 'right'
    left.mkdir()
    right.mkdir()
    name = left / 'Я {тест} 100%.txt'
    content = 'TEST test\r\n\n' + '\n'.join('ряд ' + str(i) for i in range(30)) + '\n'
    name.write_text(content)
    assert lines('x\r\n\n') == ['x', ''] and lines('') == []
    doc_page = Manager.load(e, left, right, root)
    app = doc_page.items[1].payload
    app.visit(0)
    app.resize(6)
    assert doc.decode(e, app.page.raw)['item'][1]['caption'] == name.name
    app.press('DOWN')
    app.press('F3')
    p = app.page
    assert app.side == 1 and app.pages[0].folder == left
    assert p.preview and not app.full
    app.press('EXPAND')
    assert app.full == 2 and app.page is p
    app.press('ESC')
    assert not app.full and app.page is p
    assert len(p.items) == 32 and p.items[1].caption == ''
    for direction, start in [(1, 0), (1, 5), (1, 0), (-1, 5)]:
        app.find('test', direction)
        assert p.match == (0, start)
    app.scroll(3)
    assert (p.focus, p.top) == (0, 4)
    app.scroll(4)
    assert p.top == 10
    app.press('WHEELDOWN')
    assert (p.focus, p.top) == (0, 13)
    app.press('ESC')
    app.press('F3')
    assert app.page is p and p.top == 13
    app.find('ряд 22')
    assert p.focus == 24
    app.find_all('ряд 22')
    app.press('ENTER')
    assert app.page.focus == 24 and app.page.items[24].caption == 'ряд 22'
    app.press('F4')
    app.press('!')
    app.press('ENTER')
    assert app.page.current.caption == 'ряд 22!'
    assert name.read_bytes() == content.encode()
    app.visit(0)
    app.press('TAB')
    app.press('INS')
    app.press('REFRESH')
    assert app.page.items[1].marked
    app.press('F5')
    assert app.page.current.key == 'cancel'
    app.press('TAB')
    app.press('REFRESH')
    app.press('TAB')
    app.press('DOWN')
    app.press('ENTER')
    assert not app.outbox and app.page.title == 'Устаревший план'
    app.visit(0)
    app.press('F5')
    app.press('DOWN')
    app.press('ENTER')
    assert len(app.outbox) == 1 and app.outbox[0].paths == (name,)
    assert (right / name.name).read_bytes() == name.read_bytes() and app.marks == ((), ())
    app.visit(0)
    app.press('F7')
    for key in 'новая':
        app.press(key)
    app.press('ENTER')
    assert app.page.items[1].payload.paths == (left / 'новая',)
    before = app.trail
    app.press('SWAP')
    assert app.side == 1 and app.trail is before
    app.press('TAB')
    app.press('F9')
    assert app.full == 1
    app.press('ENTER')
    assert app.side == 0 and not app.full
    app.press('DOWN')
    app.press('ENTER')
    assert app.page.title == 'Файлы'
    assert app.trail.entries[-2].title == 'Панель'
    assert app.trails[1] is before
    assert e.run(2, 0, 1, 0, 0, 9) == (1, -1, 0)
    q = doc.publish(e, paragraphs('тест', '"текст" \\ {tag} %7B'))
    assert q.current.caption == '"текст" \\ {tag} %7B'
    external = doc.external(e, q.raw)
    assert not external.current.action and not external.folder
    print('one Reader, lists, menus, paragraphs, search, history, edit, confirmations OK')


def window_check(e, root):
    session = Session(e, root, example=True)
    state = session.update({})
    app, child = session.app, session.targets['0/0.2']
    assert app.page.items[0].payload['book']['chapter'] == '11'
    assert app.page.items[1].kind == 'buttons' and len(state['rows'][2]['buttons']) == 10
    assert len(state['rows'][0]['buttons']) == 7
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
    session.update({'metrics': {k: samples for k in state['styles']}})
    session.update({'path': '0/0.2', 'key': 'TAB'})
    assert child.side == 1 and app.side == 0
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


def collections(e, root):
    left, right = root/'left', root/'right'
    tree, dest = left/'tree', left/'dest'
    dest.mkdir(parents=True)
    right.mkdir()
    (tree/'a').mkdir(parents=True)
    (tree/'keep').write_bytes(b'K'*150000)
    (tree/'a'/'omit').write_text('not selected')
    (tree/'a'/'again').write_text('back')
    (left/'single').write_text('alone')
    (right/'other').write_text('other')
    app = Manager.load(e, left, right, root).items[1].payload
    app.visit(0)
    def pick(key, cmd='ENTER'):
        app.page.focus = next(i for i,r in enumerate(app.page.items) if r.key == str(key))
        app.press(cmd)
    pick(tree,'INS')
    pick(tree)
    assert next(r.marked for r in app.page.items if r.key == str(tree/'a'))
    pick(tree/'a','INS')
    pick(tree/'a')
    pick(tree/'a'/'again','INS')
    pick(tree)
    pick(left)
    assert app.files(1, tree/'keep') and not app.files(1, tree/'a'/'omit')
    assert app.files(1, tree/'a'/'again') and app.marks[1] == ((tree/'a',tree),)
    pick(left/'single','INS')
    old = app.marks
    app.press('TAB')
    assert not app.marks[0]
    pick(right/'other','INS')
    app.press('SWAP')
    assert app.side == 0 and app.marks[0] == (right/'other',)
    app.press('SWAP')
    app.press('TAB')
    assert app.marks == old
    app.press('CALC')
    assert app.page.collection
    pick(left/'single','INS')
    assert left/'single' not in app.marks[0]
    pick('resume')
    for k in '0.1+0.2':
        app.press(k)
    app.press('ENTER')
    assert app.page.current.caption == '0.3'
    app.visit(0)
    app.press('MARKS')
    pick('F5')
    pick('send')
    assert (right/'tree'/'keep').read_bytes() == b'K'*150000
    assert not (right/'tree'/'a'/'omit').exists()
    assert not (right/'again').exists()
    assert (right/'tree'/'a'/'again').read_text() == 'back'
    assert not app.marks[0], app.marks
    app.press('ESC')
    app.press('ESC')
    assert app.page.collection and not any(i.action == 'drop' for i in app.page.items)
    app.visit(0)
    pick(left/'single','INS')
    pick(dest)
    app.press('MARKS')
    pick('HERE')
    pick('send')
    assert (dest/'single').read_text() == 'alone'
    app.visit(0)
    (left/'single').write_text('changed')
    pick(left/'single','INS')
    pick(dest)
    app.press('HERE')
    pick('send')
    assert (dest/'single').read_text() == 'alone' and app.marks[0] == (left/'single',)
    app.press('NOTES')
    pick('clear')
    assert not app.marks[0]
    pick('resume')
    assert app.page.title == 'Блокнот'
    app.press('TAB')
    app.press('MARKS')
    assert app.marks[0] == (right/'other',)
    pick('clear')
    app.visit(0)
    pick(right/'other')
    assert app.side == 0 and app.page.preview
    print('two independent collections, exception/reselection, opposite + here, retry, review and calculator OK')


def relative_paths(e, root):
    # Run the original ABI with the new L2 root rule, without the UI.
    src, dst = root/'abc', root/'target'
    dst.mkdir()
    source = src/'skip'/'under'/'with'
    source.mkdir(parents=True)
    for name in ('one','two'):
        folder = source/name
        folder.mkdir()
        (folder/'same').write_text(name)
        (folder/'omit').write_text('excluded')
    (src/'skip'/'omit').write_text('excluded')
    (src/'public').write_text('ordinary')
    f = e.legacy
    def change(op, path):
        assert f(op, path) == 0, (op, path)
    f(4)
    change(2, src)
    change(3, src/'skip')
    change(2, source)
    change(3, source/'one')
    change(2, source/'one'/'same')
    change(3, source/'two'/'omit')
    before = f(7)
    assert f(5, src/'skip') == 107 and f(7) == before
    (dst/'abc').write_text('block')
    assert f(5, dst) == 104 and f(7) == before
    (dst/'abc').unlink()
    change(5, dst)
    assert not f(7)[0]
    assert sorted(str(p.relative_to(dst)) for p in dst.rglob('*') if p.is_file()) == [
        'abc/public', 'abc/skip/under/with/one/same', 'abc/skip/under/with/two/same']
    for name in ('one','two'):
        assert (dst/'abc/skip/under/with'/name/'same').read_text() == name
    # A child marked before its parent is absorbed once. Its exception survives.
    other = root/'other'
    other.mkdir()
    change(2, source/'one')
    change(3, source/'one'/'omit')
    change(2, src)
    change(5, other)
    assert not f(7)[0] and not (other/'one').exists()
    assert not (other/'abc/skip/under/with/one/omit').exists()
    assert (other/'abc/skip/under/with/one/same').read_text() == 'one'
    # Prefix lookalikes are unrelated. Without an explicit ancestor, flatten
    # just the root itself as ClearShell did.
    prefix = root/'ab'
    prefix.mkdir()
    direct = root/'direct'
    direct.mkdir()
    change(2, prefix)
    change(2, source/'one'/'same')
    change(5, direct)
    assert (direct/'same').read_text() == 'one' and (direct/'ab').is_dir()
    assert not f(7)[0]
    print('selected ancestor, nested exclusions, equal names, retry, reverse order, prefix boundary OK')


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
    app = session.app
    session.update({})
    assert [p.folder.name for p in app.pages] == ['MIX', 'LMX']
    assert app.upper == app.menus['F9'][1] and all(t.at == 0 for t in app.trails)
    raw = (doc.DRAFT / 'menus.lmx').read_bytes()
    try:
        e.tools(raw.replace(b'action: "audio"', b'action: "unknown"'), app.menus['TOOLS'][1])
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
        assert not choose('TOOLS')['full'] and app.side == side
        with patch('manager.applications', return_value=apps):
            panel = choose('APPS')['panels'][side]
        assert any(item.get('icon') == sample for item in panel['rows'])
        choose('desktop:demo.desktop')
        assert app.page.title == 'Пример' and 'never-run' not in str(app.page.raw)
        turn('ESC')
        choose('CALC')
        for char in '0.1+0.2':
            turn(char)
        turn('ENTER')
        assert app.page.title == 'Результат' and app.page.current.caption == '0.3'
        turn('ENTER')
        assert app.console.text == '0.3'
        choose('CONTINUE')
        assert app.page.editor.text == '0.3'
        turn('+')
        turn('2')
        turn('ENTER')
        assert app.page.current.caption == '2.3'
        choose('CORRECT')
        assert app.page.editor.text == '0.3+2'
        app.visit(0)
        turn('TOOLS')
        assert choose('PLAYER')['panels'][side]['media'] == 'FOLDER'
        session.update(dict(path='0', tracks=['1.mp3', '2.MP3'], folder='Папка'))
        assert app.page.current.payload == 'TRACK-0'
        assert turn('DOWN')['panels'][side]['media'] == 'TRACK-1'
        assert app.pages[1-side] is other
        app.visit(0)
    print('Tools, two sides, launcher icons, calculator continuation and audio directory OK')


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
        assert len(rows[0]['buttons']) == 7 and len(rows[2]['buttons']) == 10
        assert rows[2]['leading'] == int(h > w) and rows[0]['leading'] == 0
        assert rows[2]['columns'] == (5 if h > w else 10)
        assert ws['stacked'] == (h>w) and [p['side'] for p in ws['panels']] == [0,1]
        assert session.targets['0/0.2'].side == 0 and app.trail.at == 2
    assert turn('PICKFILES')['full'] == 1
    assert turn('RIGHTFILES')['active'] == 1 and not app.full and app.page.title == 'Файлы'
    assert turn('PICKCOMMANDS')['full'] == 1
    assert turn('LEFTCOMMANDS')['active'] == 0 and not app.full and app.page.title == 'Команды'
    for side in (0,1):
        turn(('LEFTMENU','RIGHTMENU')[side])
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
    print('orientation, explicit sides, settings, MP3 controls and full preview OK')


def terminals(e, root):
    import time
    session = Session(e, root, example=True)
    app = session.app
    def turn(**event):
        return session.update(dict(path='0', **event))
    def wait(condition):
        deadline = time.monotonic() + 4
        while time.monotonic() < deadline:
            app.pump()
            if condition():
                return
            time.sleep(.01)
        raise AssertionError((app.console.log, app.children))
    def command(text):
        app.console.text, app.console.pos = text, len(text)
        app.press('ENTER')

    state = session.update({})
    assert [k for k, _ in state['rows'][0]['buttons']][2:4] == ['PICKCOMMANDS', 'TERMINALS']
    assert all(key != 'BOOKMARK' for _, entries in app.menus.values() for key, _ in entries)
    assert 'BOOKMARK' not in [i.key for i in app.page.items]
    turn(side=0, key='BOOKMARK')
    turn(side=0, key='BOOKMARK')
    turn(side=1, key='BOOKMARK')
    assert app.paths == [root/'MIX', root/'LMX'/'address.lm2']
    turn(side=1, key='TERMINALS')
    assert [r.caption for r in app.page.items] == ['Left', 'Right', '/MIX', '/LMX/address.lm2']
    assert [r.detail for r in app.page.items[2:]] == ['★', '★']
    app.press('RIGHTMENU')
    app.press('SORT')
    app.press('SORTNAME')
    assert [r.caption for r in app.page.items] == ['Left', 'Right', '/LMX/address.lm2', '/MIX']
    app.press('RIGHTMENU')
    app.press('SORT')
    app.press('SORTORIGINAL')
    assert app.page.items[2].caption == '/MIX'
    app.press('SWAP')
    assert app.side == 0
    app.press('ESC')
    other = app.pages[0]
    turn(side=1, key='TERMINALS')
    app.activate(app.page.items[3])
    assert app.side == 1 and app.page.location == root/'LMX'/'address.lm2' and app.pages[0] is other
    app.press('ESC')
    assert app.side == 1 and app.page.switcher
    app.activate(app.page.items[0])
    assert app.side == 0 and not app.page.switcher
    turn(key='TERMINALS')
    app.activate(app.page.items[2])
    assert app.side == 0 and app.page.folder == root/'MIX'
    portrait = session.update(dict(width=680, height=36, screenWidth=700, screenHeight=1100))
    assert portrait['rows'][2]['columns'] == 5 and len(portrait['rows'][2]['buttons']) == 10
    assert [t for k,t in portrait['rows'][0]['buttons'] if k in ('LEFTMENU','RIGHTMENU')] == ['Top', 'Bottom']
    app.press('TERMINALS')
    assert [r.caption for r in app.page.items[:2]] == ['Top', 'Bottom']
    app.press('ESC')
    app.press('TOGGLE')
    app.console.text, app.console.pos = 'uname suffix', 5
    app.press('ENTER')
    wait(lambda: app.transcript.job is None)
    assert app.console.text == ' suffix' and app.console.pos == 0
    assert 'Linux\n[exit 0]' in app.transcript.file.read_text()
    command('wc')
    command('Строка')
    app.press('CTRL+D')
    wait(lambda: app.transcript.job is None)
    assert app.console.log[-2].strip() == '1'
    command('pty cat')
    first = app.active_child
    assert first and not app.shown
    for k in [*'Привет', 'ENTER']:
        app.press(k)
    def screen(child):
        return '\n'.join(child.display(20, 68)[0])
    wait(lambda: screen(first).count('Привет') == 2)
    app.press('TOGGLE')
    assert app.shown and not app.active_child and len(app.children) == 1
    app.press('PTYLESS')
    second = app.active_child
    wait(lambda: 'include:' in screen(second))
    turn(key='TERMINALS')
    assert [r.payload[0] for r in app.page.items] == [0, 1, 2, 2, 3, 3]
    assert [r.payload[1] for r in app.page.items[2:4]] == [first.ident, second.ident]
    stale = app.page.items[3]
    app.activate(app.page.items[2])
    assert app.active_child is first and 'Привет' in screen(first)
    app.press('TERMINALS')
    app.activate(stale)
    app.press('q')
    wait(lambda: app.active_child is None)
    assert app.shown and len(app.children) == 1
    app.press('TERMINALS')
    app.activate(stale)
    assert app.page.switcher and app.active_child is None
    app.activate(app.page.items[2])
    app.press('CTRL+D')
    wait(lambda: not app.children)
    assert app.shown
    turn(key='TERMINALS')
    app.page.focus = 2
    app.press('DELETE')
    assert app.paths == [root/'LMX'/'address.lm2']
    print('shared paths, explicit sort, 0.1.2 stdin/log, two real PTYs, resume and exit OK')


def vt_screen(e):
    assert e.run(26, 6, 28) == (1,)
    def feed(raw):
        e.file.write_bytes(raw)
        assert e.exchange(f'27 -1 0 0 {e.file}') == ['0']
        return e.file.read_bytes()
    def read():
        rows, y, x = map(int, e.exchange('28'))
        return [e.process.stdout.readline().rstrip('\n') for _ in range(rows)], y, x
    feed(b'base\x1b[?1049h\x1b[2J\x1b[3;')
    feed(b'5H' + 'Я'.encode()[:1])
    feed('Я'.encode()[1:])
    lines, y, x = read()
    assert lines[2].strip() == 'Я' and (y, x) == (2, 5), (lines, y, x)
    assert feed(b'\x1b[6n') == b'\x1b[3;6R'
    feed(b'\x1b[?1049l')
    assert read()[0][0] == 'base'
    print('VT alternate screen, split UTF-8 and CSI, cursor and replies OK')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    with Engine(sys.argv[1]) as engine:
        for folder in [doc.DRAFT, doc.DRAFT.parent / 'http', doc.DRAFT.parent / 'rights']:
            for source in sorted(folder.glob('*.lmx')):
                assert engine.read(source.read_bytes())
        paths(engine)
        with tempfile.TemporaryDirectory() as tmp:
            viewer(engine, Path(tmp))
        with tempfile.TemporaryDirectory() as tmp:
            window_check(engine, Path(tmp))
        vt_screen(engine)
        for test in (source_view, collections, relative_paths, tools, screens, terminals):
            with tempfile.TemporaryDirectory() as tmp:
                test(engine, Path(tmp))
