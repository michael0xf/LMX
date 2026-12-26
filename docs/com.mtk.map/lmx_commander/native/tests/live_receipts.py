"""У3. An owner can add space in a second panel while a guest keeps typing."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from live import view, visible
from machine_console import Terminal
from check_collaboration import KEYS, session
from check_editor import END, F2, TREE, press
from test_keys import commander_client


def check(exe, tree, terminal=Terminal):
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=edit') as s:
        s.create('a :int 1')
        with view(exe, tree, s.port, KEYS['alice'], terminal) as guest, TemporaryDirectory() as work:
            visible(guest, 'Role edit')
            used = s.request('root', 'receiptStatus')['used']
            for _ in range(4096 - used):
                s.request('root', 'node')
            assert s.request('root', 'receiptStatus')['used'] == 4096
            press(guest, END + '7', 'a :int 17')
            press(guest, F2, 'Receipts full', 'a :int 17')
            assert s.request('root', 'fragment', path=s.path, atByte=0, radius=32)['text'] == 'a :int 1'
            root = Path(work)
            (root/'Left').mkdir()
            (root/'Right').mkdir()
            (root/'Left/start.txt').touch()
            owner = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                             LMX_TREE_TOKEN=KEYS['root'], LMX_TREE_PORT=str(s.port),
                             LMX_TREE_IP='127.0.0.1')
            try:
                owner.wait('start.txt', timeout=45)
                press(owner, TREE, 'Receipts full')
                press(owner, 'q', 'Add 4096 receipt slots')
                press(owner, 'n', 'Cancelled')
                assert s.request('root', 'receiptStatus')['slots'] == 4096
                press(owner, 'q', 'Add 4096 receipt slots')
                press(owner, 'y', 'Receipt space increased')
                press(owner, 'r', 'F7 New')
                assert s.request('root', 'receiptStatus')['slots'] == 8192
                press(guest, F2, 'Saved', 'a :int 17')
                published = s.request('root', 'fragment', path=s.path, atByte=0, radius=32)
                assert published['revision'] == 1 and published['text'] == 'a :int 17', published
                print('PASS draft retained, owner Q, cancel, Q Y, R and one successful F2')
            finally:
                owner.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (3, 4) or sys.argv[3:] not in ([], ['--sdl']):
        raise SystemExit('usage: python3 -B live_receipts.py COMMANDER TREE [--sdl]')
    window = Terminal
    if sys.argv[3:]:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gui'))
        from check_live import Sdl
        window = Sdl
    check(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), window)
