"""Shared F4 editor on two real Commander consoles or SDL windows."""
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from machine_console import ENTER, Terminal
from check_editor import TREE, DOWN, END, ESC, F2, F4, press, visible
from check_collaboration import KEYS, session
from check_collaboration_agent import agent
from live_history import history
from test_keys import commander_client

UNDO, REDO, LEFT, UP, BACK = '\032', '\031', '\033[D', '\033[A', '\x7f'
F7, F8 = '\033[18~', '\033[19~'
F9 = '\033[20~'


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
            try:
                if 'Edit Mix ' in term.frame() or 'Access revoked' in term.frame():
                    term.send(ESC)
                    term.read_output(.2)
                    if 'Discard draft?' in term.frame():
                        term.send('y')
                        term.read_output(.2)
            finally:
                term.close()


def undo(a, b):
    press(b, LEFT + 't', 'ляt')
    press(b, UNDO, 'Save or discard draft', 'ляt')
    press(b, F2, 'Saved')
    visible(a, 'Last bob')
    press(a, UNDO, 'Undone', 'a :int 1\n', 'ляt')
    visible(b, 'Rev 3', 'ляt')
    press(a, REDO, 'Redone', 'a :int 17', 'ляt')
    visible(b, 'Rev 4', 'a :int 17')
    press(b, UP + END + BACK + '9', 'a :int 19')
    press(b, F2, 'Saved')
    visible(a, 'Rev 5')
    press(a, UNDO, 'Undo conflict', '"7"', '"9"', '""')
    press(a, 'n', 'Kept current text', 'a :int 19')
    press(a, UNDO, 'Undo conflict')
    press(a, 'y', 'Undone', 'a :int 1\n', 'ляt')
    visible(b, 'Rev 6', 'a :int 1\n')
    print('PASS private draft, own undo/redo after a peer edit, explicit keep or replace on overlap')


def proposals(a, b, tree, s):
    with agent(tree, s) as ask:
        assert any(d['path'] == '0' for d in ask('documents')['documents'])
        assert ask('fragment', path='0', beginByte=7, endByte=8)['text'] == '1'
        visible(a, 'agent 1:8', 'People 3')
        ask('propose', path='0', baseRevision=6, beginByte=7, endByte=8, text='5')
        visible(a, 'Proposal agent', '"1"', '"5"', 'a :int 1\n')
        press(a, F7, 'Accepted', 'a :int 5')
        visible(b, 'Last agent', 'a :int 5')
        assert ask('watch', path='0', since=6)['changed']
        ask('propose', path='0', baseRevision=7, beginByte=7, endByte=8, text='8')
        visible(a, 'Proposal agent')
        press(b, END + BACK + '9', 'a :int 9')
        press(b, F2, 'Saved')
        visible(a, 'Stale proposal')
        press(a, F7, 'Cannot accept')
        press(a, F8, 'Rejected', 'a :int 9')
        print('PASS agent proposal preview, accept and reject after a conflicting peer edit')


def roles(a, b, owner, tree, s):
    def select(name):
        press(owner, F9, 'Document roles')
        press(owner, name + ENTER, '2 Suggest', name)

    def confirm(name, key, *updated):
        press(owner, key, 'Role updated', 'Role owner', *updated, absent=('Waiting for owner',))
        people = s.request('root', 'members', path='0')['people']
        masks = {row['name']: row['mask'] for row in people}
        assert masks.get(name, 0) == {'0': 0, '1': 1, '2': 9, '3': 3}[key], (name, key, masks)

    def grant(name, key):
        select(name)
        confirm(name, key)

    visible(owner, 'Role owner')
    press(a, F9, 'Only the owner')
    press(b, END + BACK + '1', 'a :int 1')
    grant('bob', '1')
    visible(b, 'Role read', 'a :int 1')
    press(b, '2', 'Cannot edit', 'a :int 1')
    grant('bob', '0')
    visible(b, 'Access revoked', absent=('a :int',))
    grant('bob', '2')
    visible(b, 'Role suggest', 'a :int 1')
    press(b, F2, 'Proposed', 'a :int 1')
    visible(a, 'Proposal bob', 'a :int 9')
    press(b, F2, 'Already proposed')
    press(a, F7, 'Accepted', 'a :int 1')
    visible(b, 'Proposal published', 'a :int 1')
    grant('bob', '3')
    visible(b, 'Role edit')
    grant('agent', '3')
    with agent(tree, s) as ask:
        # A peer edit during the dialog must not erase the confirmation.
        # Check the updated text and the acknowledgement in the same frame.
        select('agent')
        reply = ask('patch', path='0', baseRevision=9, beginByte=7, endByte=8, text='2')
        assert reply['revision'] == 10, reply
        confirm('agent', '0', 'Last agent', 'Rev 10', 'a :int 2')
        visible(a, 'Last agent', 'a :int 2')
        visible(b, 'Last agent', 'a :int 2')
        ask('patch', path='0', baseRevision=10, beginByte=7, endByte=8, text='3', error='denied')
    press(owner, ESC, 'F4 Edit document')
    visible(a, 'People 2')
    print('PASS owner grants, immediate read and revoke, private draft proposal and signed agent edit')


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
            press(a, F2, 'Saved', 'bob 2:15')
            visible(b, 'Last alice', 'a :int 17', '2:15')
            visible(a, 'Last alice', 'bob 2:15')
            if hasattr(a, 'check_marker'):
                a.check_marker(2, 15)
            print('PASS two participants, UTF-8 caret follows an edit above it, clean view refresh and author')
            undo(a, b)
            proposals(a, b, tree, s)
            with view(exe, tree, s.port, KEYS['root'], terminal) as owner:
                roles(a, b, owner, tree, s)
            history(a, b)
            press(a, ESC, 'F4 Edit document')
            visible(b, 'People 1')
            press(b, ESC, 'F4 Edit document')
            print('PASS immediate departure from a shared editor')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B live.py COMMANDER TREE')
    check(*[Path(path).resolve() for path in sys.argv[1:]])
