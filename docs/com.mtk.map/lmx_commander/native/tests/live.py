"""Shared F4 editor on two real Commander consoles or SDL windows."""
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from machine_console import Terminal
from check_editor import TREE, DOWN, END, ESC, F2, F4, press
from check_collaboration import KEYS, session
from check_collaboration_agent import agent
from test_keys import commander_client

UNDO, REDO, LEFT, UP, BACK = '\032', '\031', '\033[D', '\033[A', '\x7f'
F7, F8 = '\033[18~', '\033[19~'


@contextmanager
def view(exe, tree, port, token, terminal):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/start.txt').touch()
        term = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                        LMX_TREE_TOKEN=token, LMX_TREE_PORT=str(port), LMX_TREE_IP='127.0.0.1')
        try:
            term.wait('start.txt', timeout=45)
            press(term, TREE, '0   [document]')
            press(term, F4, 'Edit Mix 0')
            yield term
        finally:
            if 'Edit Mix ' in term.frame():
                term.send(ESC)
                term.read_output(.2)
                if 'Discard draft?' in term.frame():
                    term.send('y')
                    term.read_output(.2)
            term.close()


def visible(term, text):
    frame = term.frame()
    return frame if text in frame else term.wait(text, timeout=30)


def undo(a, b):
    press(b, LEFT + 't', 'ляt')
    assert 'ляt' in press(b, UNDO, 'Save or discard draft')
    press(b, F2, 'Saved')
    visible(a, 'Last bob')
    frame = press(a, UNDO, 'Undone')
    assert 'a :int 1\n' in frame and 'ляt' in frame, frame
    assert 'ляt' in visible(b, 'Rev 3')
    frame = press(a, REDO, 'Redone')
    assert 'a :int 17' in frame and 'ляt' in frame, frame
    assert 'a :int 17' in visible(b, 'Rev 4')
    press(b, UP + END + BACK + '9', 'a :int 19')
    press(b, F2, 'Saved')
    visible(a, 'Rev 5')
    frame = press(a, UNDO, 'Undo conflict')
    assert '"7"' in frame and '"9"' in frame and '""' in frame, frame
    assert 'a :int 19' in press(a, 'n', 'Kept current text')
    press(a, UNDO, 'Undo conflict')
    frame = press(a, 'y', 'Undone')
    assert 'a :int 1\n' in frame and 'ляt' in frame, frame
    assert 'a :int 1\n' in visible(b, 'Rev 6')
    print('PASS private draft, own undo/redo after a peer edit, explicit keep or replace on overlap')


def proposals(a, b, tree, s):
    with agent(tree, s) as ask:
        assert any(d['path'] == '0' for d in ask('documents')['documents'])
        assert ask('fragment', path='0', beginByte=7, endByte=8)['text'] == '1'
        ask('propose', path='0', baseRevision=6, beginByte=7, endByte=8, text='5')
        frame = visible(a, 'Proposal agent')
        assert '"1"' in frame and '"5"' in frame and 'a :int 1\n' in frame, frame
        assert 'a :int 5' in press(a, F7, 'Accepted')
        assert 'a :int 5' in visible(b, 'Last agent')
        assert ask('watch', path='0', since=6)['changed']
        ask('propose', path='0', baseRevision=7, beginByte=7, endByte=8, text='8')
        visible(a, 'Proposal agent')
        press(b, END + BACK + '9', 'a :int 9')
        press(b, F2, 'Saved')
        visible(a, 'Stale proposal')
        press(a, F7, 'Cannot accept')
        assert 'a :int 9' in press(a, F8, 'Rejected')
        print('PASS agent proposal preview, accept and reject after a conflicting peer edit')


def check(exe, tree, terminal=Terminal):
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=edit,agent=suggest') as s:
        s.request('root', 'create', profile='lmx', pageBytes=12, text='a :int 1\nb :[]char "ля"')
        with view(exe, tree, s.port, KEYS['alice'], terminal) as a, view(exe, tree, s.port, KEYS['bob'], terminal) as b:
            visible(a, 'People 2')
            visible(b, 'People 2')
            press(b, DOWN + END, '2:15')
            visible(a, 'bob 2:15')
            if hasattr(a, 'check_marker'):
                a.check_marker(2, 15)
            press(a, END + '7', 'a :int 17')
            assert 'bob 2:15' in press(a, F2, 'Saved')
            frame = visible(b, 'Last alice')
            assert 'a :int 17' in frame and '2:15' in frame, frame
            assert 'bob 2:15' in visible(a, 'Last alice')
            if hasattr(a, 'check_marker'):
                a.check_marker(2, 15)
            print('PASS two participants, UTF-8 caret follows an edit above it, clean view refresh and author')
            undo(a, b)
            proposals(a, b, tree, s)
            press(a, ESC, 'F4 Edit document')
            visible(b, 'People 1')
            press(b, ESC, 'F4 Edit document')
            print('PASS immediate departure from a shared editor')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B live.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
