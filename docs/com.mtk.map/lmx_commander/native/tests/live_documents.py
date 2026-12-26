"""C4. Name, share and revoke a live Mix document from the keyboard."""
from contextlib import contextmanager
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

from live import F7, F8, F9, visible
from machine_console import ENTER, Terminal
from check_collaboration import KEYS, session
from check_editor import END, ESC, F2, F4, TREE, press
from test_keys import commander_client

F6 = '\033[17~'


@contextmanager
def branch(exe, tree, port, name, terminal):
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/start.txt').touch()
        window = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                          LMX_TREE_TOKEN=KEYS[name], LMX_TREE_PORT=str(port), LMX_TREE_IP='127.0.0.1')
        try:
            window.wait('start.txt', timeout=45)
            press(window, TREE, 'F7 New')
            yield window
        finally:
            window.close()


def issue(owner, level):
    press(owner, F8, 'Create code')
    press(owner, '1', '1 Read')
    frame = press(owner, level, 'Esc Hide code')
    found = re.search(r'^(\d+(?:\.\d+)*-[0-9a-f]{24})$', frame, re.M)
    assert found, 'Invitation must include a complete document path and 24 hex digits'
    code = found[1]
    assert code not in press(owner, ESC, 'F7 New')
    return code


def redeem(window, code, expected):
    press(window, F8, 'Enter code')
    press(window, '2', 'path-code')
    return press(window, code + ENTER, expected)


def check(exe, tree, terminal=Terminal):
    with session(tree, LMX_WWM_ROLES='alice=none,bob=none') as s:
        with branch(exe, tree, s.port, 'root', terminal) as owner:
            press(owner, F7, 'New document')
            press(owner, 'Макет' + ENTER, '0   [document]   Макет')
            press(owner, F6, 'Rename document')
            label = '0   [document]   Образец'
            press(owner, 'Образец' + ENTER, label)
            press(owner, F4, 'Edit Mix 0')
            press(owner, 'a :int 1', 'a :int 1')
            press(owner, F2, 'Saved')
            press(owner, ESC, 'F4 Edit document')
            press(owner, '\x7f', label)
            print('PASS create, rename Cyrillic title and edit the new document')
            first = issue(owner, '1')
            code = issue(owner, '3')
            assert first != code and code.startswith('0-')
            with branch(exe, tree, s.port, 'alice', terminal) as guest:
                assert 'Образец' not in guest.frame()
                redeem(guest, first, 'Invalid or expired code')
                redeem(guest, code, label)
                press(guest, F4, 'Edit Mix 0')
                assert 'a :int 1' in visible(guest, 'Role edit')
                press(guest, END + '7', 'a :int 17')
                press(guest, F2, 'Saved')
                assert s.request('root', 'snapshot', path='0')['cells'] == ['a :int 17']
                with branch(exe, tree, s.port, 'bob', terminal) as other:
                    redeem(other, code, 'Invalid or expired code')
                    assert 'Образец' not in other.frame()
                print('PASS invitation replacement, one recipient, new editor and single-use code')
                press(owner, F9, 'Document participants')
                frame = visible(owner, 'alice')
                assert re.search(r'online\s+edit\s+alice', frame), frame
                press(owner, 'alice' + ENTER, '0 Revoke')
                press(owner, '0', 'Role updated')
                assert 'a :int 17' not in visible(guest, 'Access revoked')
                assert 'Образец' not in press(guest, ESC, 'F7 New')
                print('PASS member list, online identity and immediate withdrawal')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B live_documents.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
