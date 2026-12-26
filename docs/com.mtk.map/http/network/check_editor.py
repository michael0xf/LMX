"""Two Commanders on private Win32 consoles or POSIX PTYs, sharing an HTTP owner."""
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from check_restart import call, owner
from test_keys import WINDOWS, commander_client, system_env

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lmx_commander/native/tests'))
from machine_console import Terminal, ENTER

TREE, ESC, DOWN = '\033n', '\033', '\033[B'
F2, F4, F5, END = '\033OQ', '\033OS', '\033[15~', '\033[F'
F10 = '\033[21~'


def wait_frame(term, expected, absent, timeout, *, sent=False):
    """Check one frame, even if the title is painted before the document."""
    deadline = monotonic() + timeout
    frame = '' if sent else term.frame()
    if sent or expected[0] not in frame:
        frame = term.wait(expected[0], timeout=timeout)
    while not all(text in frame for text in expected) or any(text in frame for text in absent):
        if monotonic() >= deadline:
            raise AssertionError(('expected together', expected, 'absent', absent, frame))
        term.read_output(.04)
        frame = term.frame()
    return frame


def visible(term, text, *also, absent=()):
    return wait_frame(term, (text, *also), absent, 30)


def press(term, keys, expected, *also, absent=()):
    term.send(keys)
    return wait_frame(term, (expected, *also), absent, 60, sent=True)


@contextmanager
def editor(exe, tree, port, token, direct=False):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/start.txt').touch()
        t = Terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                     LMX_TREE_TOKEN=token, LMX_TREE_PORT=str(port), LMX_TREE_IP='127.0.0.1')
        complete = False
        try:
            t.wait('start.txt', timeout=45)
            press(t, TREE, '0   [desk]')
            press(t, ENTER, '0   [document]')
            if not direct:
                press(t, ENTER, 'F4 Edit document')
            press(t, F4, 'Edit Mix', 'a :int 1', 'b :int 2', absent=('pageBytes',))
            yield t
            complete = True
        finally:
            try:
                process = t.console if WINDOWS else t.app
                if complete:
                    # close() sends one F10. Exercise it both directly from
                    # a clean editor and immediately after a standalone Esc.
                    if not direct:
                        t.send(ESC)
                elif process.poll() is None:
                    # Also release a failed test while its draft is still open.
                    t.send(ESC)
                    t.read_output(.2)
                    if 'Discard draft?' in t.frame():
                        t.send('y')
                        t.read_output(.2)
            finally:
                t.close()


def check(exe, tree):
    admin, alice, bob = 'A'*24, 'E'*24, 'B'*24
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_TOKEN=admin, LMX_WWM_SERVICE='root',
               LMX_WWM_PEERS=f'alice={alice},bob={bob}')
    edge, desk = 'D' * 24, 'T' * 24
    remote = dict(env, LMX_WWM_SERVICE='desk', LMX_WWM_TOKEN=desk, LMX_WWM_PEERS='root=' + edge)
    with owner(tree, remote) as storage, owner(tree, dict(env,
            LMX_WWM_LINKS=f'desk=127.0.0.1:{storage}/{edge}')) as port:
        assert call(port, admin, 'attach', 'attach', target='desk')['path'] == '0'
        doc = call(storage, desk, 'create', 'create', profile='lmx',
                   pageBytes=17, text='a :int 1\nb :int 2')
        assert doc['cells'] == ['a :int 1\nb :int 2'], doc
        with editor(exe, tree, port, alice) as a, editor(exe, tree, port, bob, direct=True) as b:
            press(b, DOWN + END + '9', 'b :int 29')
            press(a, END + '8', 'a :int 18')
            press(a, F2, 'Saved')
            press(b, F2, 'Draft kept', 'Before', 'Owner', 'a :int 18', 'b :int 29')
            assert call(port, admin, 'peek', 'snapshot', path='0.0')['cells'] == ['a :int 18', 'b :int 2']
            press(b, '\033OR', 'Owner revision', 'a :int 18')
            press(b, '\033OR', 'Original revision', absent=('a :int 18',))
            press(b, ESC, 'Draft kept', 'b :int 29')
            press(b, F5, 'Merged', 'a :int 18', 'b :int 29')
            # Both drafts must start before the owner publishes revision 2.
            press(a, DOWN + END + '7', 'b :int 27')
            press(b, F2, 'Saved')
            latest = call(port, admin, 'check', 'snapshot', path='0.0')
            assert latest['revision'] == 2 and latest['cells'] == ['a :int 18', 'b :int 29'], latest
            press(a, F2, 'Draft kept')
            press(a, F5, 'Overlapping', 'b :int 27')
            press(a, F10, 'Discard draft?   Y Quit')
            press(a, ESC, 'Overlapping', 'b :int 27')
            press(a, ESC, 'Discard draft?')
            press(a, 'y', 'Draft closed')
            press(b, ESC, 'F4 Edit document')
            assert call(port, admin, 'end', 'snapshot', path='0.0')['revision'] == 2
            # A long line includes a multibyte edit followed by a mark.
            before = 'я' * 120
            text = 'title :[]char "' + before + '{note}"'
            call(storage, desk, 'long', 'create', text=text, profile='lmx')
            press(b, '\x7f', '1   [')
            press(b, DOWN + F4, 'Edit Mix 0.1')
            press(b, END + '\033[D' * 7 + 'ю', 'ю{note}')
            press(b, F2, 'Saved')
            current = call(port, admin, 'longread', 'snapshot', path='0.1')
            assert current['cells'] == [text.replace('{note}', 'ю{note}')], current
        print('PASS two Commanders through a second owner, F4, F2 split, conflict, F5 merge, draft kept, F10 exit')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B check_editor.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
