"""Shared F4 editor on two real Commander consoles or SDL windows."""
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from machine_console import Terminal
from check_editor import TREE, DOWN, END, ESC, F2, F4, press
from check_restart import call, owner
from test_keys import commander_client, system_env

ROOT, ALICE, BOB = 'A'*24, 'E'*24, 'B'*24
UNDO, REDO, LEFT, UP, BACK = '\032', '\031', '\033[D', '\033[A', '\x7f'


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


def check(exe, tree, terminal=Terminal):
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_TOKEN=ROOT, LMX_WWM_SERVICE='root',
               LMX_WWM_PEERS=f'alice={ALICE},bob={BOB}')
    with owner(tree, env) as port:
        assert call(port, ROOT, 'doc', 'create', profile='lmx', pageBytes=12,
                    text='a :int 1\nb :[]char "ля"')['ok']
        with view(exe, tree, port, ALICE, terminal) as a, view(exe, tree, port, BOB, terminal) as b:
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
            print('PASS two participants, UTF-8 caret follows an edit above it, clean view refresh and author')
            undo(a, b)
            press(a, ESC, 'F4 Edit document')
            visible(b, 'People 1')
            press(b, ESC, 'F4 Edit document')
            print('PASS immediate departure from a shared editor')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B live.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
