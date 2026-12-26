"""C1. Keep typing through a real disconnection and a lost edit receipt."""
from pathlib import Path
import sys

from live import BACK, view, visible
from machine_console import Terminal
from check_collaboration import KEYS, same, session
from check_collaboration_relay import relay
from check_editor import END, ESC, F2, press

F3 = '\033OR'


def check(exe, tree, terminal=Terminal):
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=edit') as s, relay(s.port) as wire:
        initial = 'a :int 1\nb :int 2'
        s.create(initial)

        def verify(text, rev):
            wire.check()
            same(s.request('root', 'snapshot', path=s.path), text, rev)
            assert not wire.lost

        with view(exe, tree, wire.port, KEYS['alice'], terminal) as a:
            visible(a, 'Role edit')
            wire.offline = True
            visible(a, 'Offline')
            press(a, END + '7', 'a :int 17')
            s.edit('bob', 0, initial, '2', '29')
            wire.offline = False
            frame = visible(a, 'Rev 2 ')
            assert 'a :int 17' in frame and 'b :int 29' in frame, frame
            verify('a :int 17\nb :int 29', 2)
            print('PASS offline typing without F2, disjoint edit merged on reconnect')

            # Lose the successful response and disconnect before the retry.
            # The second draft must stay editable and become its own change.
            wire.fail_next('drop_and_pause', op='edit')
            press(a, END + '3', 'a :int 173')
            press(a, F2, 'Offline')
            assert wire.offline and len(wire.lost) == 1, list(wire.events)
            same(s.request('root', 'snapshot', path=s.path), 'a :int 173\nb :int 29', 3)
            press(a, '60', 'a :int 17360')
            wire.offline = False
            frame = visible(a, 'Rev 4 ')
            assert 'a :int 17360\n' in frame and '*' not in frame.splitlines()[0], frame
            verify('a :int 17360\nb :int 29', 4)
            assert wire.stats['same_receipt'] == 1, list(wire.events)
            print('PASS same id and body after a lost receipt, further typing published once')

            wire.offline = True
            visible(a, 'Offline')
            press(a, '3', 'a :int 173603')
            s.request('root', 'setRole', path=s.path, subject='alice', role='read')
            wire.offline = False
            assert 'a :int 173603' in visible(a, 'Role read')
            press(a, F2, 'Cannot edit')
            verify('a :int 17360\nb :int 29', 4)
            s.request('root', 'setRole', path=s.path, subject='alice', role='edit')
            visible(a, 'Role edit')
            wire.fail_next('duplicate', op='edit')
            press(a, F2, 'Rev 5 ')
            assert wire.stats['duplicate_write'] == 1
            verify('a :int 173603\nb :int 29', 5)
            print('PASS revocation during outage keeps the draft, resubmission after grant')

            wire.offline = True
            visible(a, 'Offline')
            press(a, BACK + '9', 'a :int 173609')
            s.editor('bob', 'edit', baseRevision=5, beginByte=12, endByte=13, text='5')
            wire.offline = False
            frame = visible(a, 'Overlapping')
            assert 'a :int 173609' in frame and 'Draft kept' in frame, frame
            assert 'a :int 173605' in press(a, F3, 'Owner revision')
            assert 'a :int 173609' in press(a, ESC, 'Overlapping')
            verify('a :int 173605\nb :int 29', 6)
            press(a, ESC, 'Discard draft?')
            press(a, 'y', 'Draft closed')
            print('PASS overlapping offline change needs review, both versions intact')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B live_offline.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
