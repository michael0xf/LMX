"""Ordered Mix receipts survive checkpoints and refuse forgotten writes."""
from pathlib import Path
import os
from subprocess import run
import sys
from tempfile import TemporaryDirectory

from check_restart import call, owner


def ticket(index, stream='desk'):
    return f'W{stream}_{index:012d}'


def check(exe, path, count):
    keys, data = path / 'keys', path / 'data'
    admin, alice, bob = 'A' * 24, 'L' * 24, 'B' * 24
    env = dict(LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=admin,
               LMX_WWM_PEERS=f'alice={alice},bob={bob}',
               LMX_TREE_COMPACT='64', LMX_TREE_JOURNAL_KEYS=str(keys),
               LMX_TREE_JOURNAL_DATA=str(data))
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    else:
        for directory in (keys, data):
            directory.mkdir(mode=0o700)
    run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)

    with owner(exe, env) as port:
        legacy = call(port, admin, 'initial', 'create', cells=['one', 'two'])
        assert legacy['ok'], legacy
        # These three senders must advance independently.
        opened = call(port, alice, ticket(1), 'open')
        other = call(port, alice, ticket(1, 'desk2'), 'open')
        peer = call(port, bob, ticket(1), 'open')
        assert len({opened['cursor'], other['cursor'], peer['cursor']}) == 3
        cursor = opened['cursor']
        for serial in range(2, count + 1):
            moved = call(port, alice, ticket(serial), 'move', cursor=cursor, position=serial % 2)
            assert moved.get('position') == serial % 2, (serial, moved)
        # A successful move at the same id must never execute again, even
        # though the cursor remains valid and the operation has no base revision.
        assert call(port, alice, ticket(count-1), 'move', cursor=cursor,
                    position=(count-1) % 2)['error'] == 'receiptExpired'
        assert call(port, alice, ticket(count), 'move', cursor=cursor,
                    position=(count+1) % 2)['error'] == 'idConflict'
        assert call(port, alice, ticket(count), 'move', cursor=cursor, position=count % 2) == moved

    with owner(exe, env) as port:
        assert call(port, alice, ticket(1), 'open')['error'] == 'receiptExpired'
        assert call(port, alice, ticket(count), 'move', cursor=cursor, position=count % 2) == moved
        assert call(port, alice, ticket(1, 'desk2'), 'open') == other
        assert call(port, bob, ticket(1), 'open') == peer
        assert call(port, admin, 'initial', 'create', cells=['one', 'two']) == legacy
        assert call(port, alice, 'read', 'snapshot', cursor=cursor)['position'] == count % 2
        failed = call(port, alice, ticket(count+1), 'move', cursor='bad', position=0)
        assert failed['error'] == 'unknownCursor', failed
        assert call(port, alice, ticket(count), 'move', cursor=cursor,
                    position=count % 2)['error'] == 'receiptExpired'
        assert call(port, alice, ticket(count+1), 'move', cursor='bad', position=0) == failed
        # Force a checkpoint after a non-journalled failure.
        for i in range(2, 66):
            assert call(port, bob, ticket(i), 'move', cursor=peer['cursor'], position=0)['ok']

    with owner(exe, env) as port:
        assert call(port, alice, ticket(1), 'open')['error'] == 'receiptExpired'
        assert call(port, alice, ticket(count), 'move', cursor=cursor, position=count % 2) == moved
        assert call(port, alice, ticket(count+2), 'move', cursor=cursor, position=0)['ok']
        assert call(port, alice, ticket(count+1), 'open')['error'] == 'receiptExpired'
    print(f'PASS {count} ordered requests, checkpoint + tail, two restarts, independent senders, '
          'exact retry, old and skipped serials refused, legacy retry')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit('usage: python3 -B check_collaboration_receipts.py OWNER [COUNT]')
    with TemporaryDirectory() as scratch:
        check(Path(sys.argv[1]).resolve(), Path(scratch), int(sys.argv[2]) if len(sys.argv) == 3 else 4200)
