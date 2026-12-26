"""Exercise the compiled Commander's Alt+N panel and local LMX API on disposable data."""
from contextlib import contextmanager
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lmx_commander/native/tests'))
from terminal import Terminal
from api import exchange, fields, check as check_reply

ESC, ENTER, BACK = '\033', '\r', '\x7f'
HOME, DOWN, TREE = '\033[H', '\033[B', '\033n'


def press(term, keys, expected):
    term.send(keys)
    return term.wait(expected, timeout=60)


def agent(term, op='tree', status='ok', **args):
    result = exchange(term, term.tmp / 'agent', fields(op, **args))
    assert 'Private one' not in result and 'Private two' not in result
    return check_reply(result, status)


@contextmanager
def panel(commander, env):
    with TemporaryDirectory() as name:
        root = Path(name)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        (root / 'Left/start.txt').touch()
        # The Terminal fixture sets its own HOME, PATH, TERM, and directories.
        cfg = {k: str(v) for k, v in env.items() if k.startswith('LMX_')
               and k not in ('LMX_LEFT', 'LMX_RIGHT', 'LMX_COMMANDER_SOCKET')}
        cfg['LMX_COMMANDER_PIPE'] = str(root / 'agent')
        term = Terminal(commander, root, **cfg)
        try:
            term.wait('start.txt', timeout=60)
            frame = press(term, TREE, '3   [commander]')
            assert 'Mix tree   /' in frame and '0   [orders]' in frame and 'Rights' not in frame
            assert '1   [stock]' in frame and '2   [secure]' in frame
            yield term
        finally:
            term.close()


def enter(term, index, expected):
    return press(term, HOME + DOWN * index + ENTER, expected)


def services(term, cluster):
    frame = enter(term, 0, 'Owner orders')
    assert 'C Create' in frame and 'I Insert' not in frame
    press(term, 'cPT72 FOO 2' + ENTER, 'id=PT72 sku=FOO qty=2')
    assert 'id=PT72 sku=FOO qty=2' in agent(term)
    press(term, BACK, '0   [orders]')
    frame = enter(term, 1, 'Owner stock')
    assert 'C Create' in frame and 'I Insert' not in frame
    lot = 'lot=C723 depot=BA units=4 aisle=2'
    press(term, 'cC723 BA 4' + ENTER, lot)
    cluster.stop_stock()
    try:
        assert lot not in press(term, 'r', 'Offline')
    finally:
        cluster.start_stock()
    frame = press(term, 'r', lot)
    assert 'Mix tree   1' in frame and frame.count(lot) == 1
    press(term, BACK, '0   [orders]')


def desk(first, second, cluster):
    for term in (first, second):
        enter(term, 3, '0   [desk]')
        layout = press(term, HOME + DOWN + ENTER, 'document:')
        assert 'Mix tree   3.1' in layout and 'document:' in layout
        press(term, BACK, '0   [desk]')
        term.send(HOME)
        frame = press(term, ENTER, 'Task zero')
        assert 'Mix tree   3.0' in frame and 'Owner desk' in frame and 'Cursor 0' in frame

    # A local agent can inspect, but cannot accept its own proposal.
    before = agent(first)
    assert 'path: "3.0"' in before and 'owner: "desk"' in before and 'Task zero' in before
    assert 'mask:' not in before
    agent(first, 'proposeInsert', 'pending', text='Not accepted')
    if 'F2 Confirm' not in first.frame():
        first.wait('F2 Confirm')
    assert 'Agent' in first.frame() and 'Not accepted' in first.frame()
    agent(first, 'confirm', 'invalid')
    press(first, ESC, 'Cancelled')
    assert agent(first) == before

    # Both opened at position zero. The other right-biased cursor must
    # follow the winning insert even while its panel shows the old revision.
    press(first, 'iFirst edit' + ENTER, 'Inserted')
    press(second, 'iSecond edit' + ENTER, 'Conflict')
    shifted = press(second, 'r', 'First edit')
    assert 'Cursor 1' in shifted and 'Second edit' not in shifted
    press(second, 'iSecond edit' + ENTER, 'Inserted')
    fresh = press(first, 'r', 'Second edit')
    assert 'Cursor 2' in fresh and 'Not accepted' not in fresh
    for i, cell in enumerate(('First edit', 'Second edit', 'Task zero')):
        assert f'{i}   "{cell}"' in fresh and fresh.count(cell) == 1
    snapshot = agent(first)
    cluster.detach()
    try:
        assert 'Task zero' not in press(first, 'r', 'Link removed')
    finally:
        cluster.attach()
    restored = press(first, 'r', 'Second edit')
    assert 'Cursor 2' in restored and agent(first) == snapshot
    for term in (first, second):
        press(term, BACK, '0   [desk]')
        press(term, BACK, '0   [orders]')


def history(first, second, cluster):
    for term, mask in ((first, 7), (second, 3)):
        frame = enter(term, 2, 'Private two')
        assert f'Owner secure   Revision 2   Rights {mask}' in frame
        agent(term, status='busy')
        agent(term, 'proposeInsert', 'busy', text='Not permitted')
    older = press(second, 'h', 'Private one')
    assert 'History 1   Author #1   Read only' in older and 'Private two' not in older
    agent(second, status='busy')
    assert 'Private one' not in press(second, 'r', 'Private two')
    cluster.revoke()
    denied = press(second, 'r', 'Closed')
    assert 'Private one' not in denied and 'Private two' not in denied
    agent(second, status='busy')
    assert 'Private two' in press(first, 'r', 'Private two')
    for term in (first, second):
        press(term, BACK, '0   [orders]')
        press(term, ESC, 'start.txt')


def check(commander, env1, env2, env3, cluster):
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    with panel(commander, env3) as visitor:
        enter(visitor, 2, 'Closed')
        agent(visitor, status='busy')
        assert b'Private one' not in visitor.raw and b'Private two' not in visitor.raw
        press(visitor, BACK, '0   [orders]')
        press(visitor, ESC, 'start.txt')
    with panel(commander, env1) as first, panel(commander, env2) as second:
        services(first, cluster)
        desk(first, second, cluster)
        history(first, second, cluster)
    print('PASS PTY navigation, orders, stock restart, conflict, shifted cursors, '
          'reattach, history, closed branch, revocation and cancelled proposal')
