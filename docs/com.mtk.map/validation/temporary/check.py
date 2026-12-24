# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Offline checks, Linux, Python 3.10+, with the actual kernel-3 Reader."""
from pathlib import Path
import sys
import tempfile
from engine import Engine
import document as doc
from manager import Manager, paragraphs, lines, Console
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
    assert not list(right.iterdir())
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
    app.press('DOWN')
    app.press('ENTER')
    assert app.page.title == 'Files'
    assert app.trail.entries[-2].title == 'Меню'
    assert app.trails[1] is before
    assert e.run(2, 0, 1, 0, 0, 9) == (1, -1, 0)
    q = doc.publish(e, paragraphs('тест', '"текст" \\ {tag} %7B'))
    assert q.current.caption == '"текст" \\ {tag} %7B'
    external = doc.external(e, q.raw)
    assert not external.current.action and not external.folder
    print('one Reader, lists, menus, paragraphs, search, history, edit, confirmations OK')


def window_check(e, root):
    session = Session(e, root)
    state = session.update({})
    app, child = session.app, session.targets['0/0.2']
    assert app.page.items[0].payload['book']['chapter'] == '11'
    assert app.page.items[1].kind == 'buttons' and len(state['rows'][2]['buttons']) == 10
    assert len(state['rows'][0]['buttons']) == 5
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
    assert shown[0] == hidden[0] and shown[2] == 8
    assert hidden[2] == hidden[1] == 2 and hidden[3] == shown[3] == 1
    app.press('ESC')
    assert len(app.trail.entries) == 3 and app.trail.at == 1
    app.press('ENTER')
    assert app.page.items[2].payload is child and not child.shown
    app.visit(0)
    app.forward()
    app.press('UP')
    app.press('ENTER')
    assert len(app.trail.entries) == 3 and app.page.title == 'Справка'
    assert app.pages[1].query == 'MixPath'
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


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    with Engine(sys.argv[1]) as engine:
        for folder in [doc.DRAFT, doc.DRAFT.parent / 'http']:
            for source in sorted(folder.glob('*.lmx')):
                assert engine.read(source.read_bytes())
        paths(engine)
        with tempfile.TemporaryDirectory() as tmp:
            viewer(engine, Path(tmp))
        with tempfile.TemporaryDirectory() as tmp:
            window_check(engine, Path(tmp))
