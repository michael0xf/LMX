"""Read old revisions through the real encrypted client and a restarted owner."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from network import Cluster, DENIED, UNKNOWN


def check(c):
    c.restart()
    initial = dict(id='empty', op='history', revision=0)
    assert c.call(6, initial) == UNKNOWN
    assert c.call(2, initial) == DENIED
    assert c.ok(1, initial) == dict(ok=True, revision=0, author=1, cells=[])

    c.ok(1, dict(id='writer', op='grant', subject=2, mask=2))
    c.ok(1, dict(id='reader', op='grant', subject=3, mask=1))
    root = c.ok(1, dict(id='owner', op='open', bias='left'))['cursor']
    blind = c.ok(2, dict(id='blind', op='open', bias='right'))['cursor']
    reader = c.ok(3, dict(id='reader_cursor', op='open', bias='right'))['cursor']
    cells = ['version one', {'nested': [3, False]}]
    one = dict(id='insert', op='edit', cursor=blind, baseRevision=0, remove=0, cells=cells)
    accepted = c.ok(2, one)
    assert accepted['revision'] == 1 and 'cells' not in accepted
    old = dict(id='archive', op='history', revision=1)
    assert c.call(2, old) == DENIED
    expected = dict(ok=True, revision=1, author=2, cells=cells)
    assert c.ok(3, old) == expected
    assert c.call(3, dict(old, id='cursor', cursor=root)) == DENIED
    assert c.call(3, dict(old, id='edit', cells=['forged'])) == DENIED
    for i, number in enumerate((-1, 2, 0.5, '1', True, None)):
        bad = dict(old, id=f'bad{i}', revision=number)
        assert c.call(3, bad) == dict(ok=False, error='unknownRevision', revision=1)
        assert c.call(2, bad) == DENIED

    two = dict(id='next', op='edit', cursor=root, baseRevision=1, remove=2, cells=['version two'])
    assert c.ok(1, two)['revision'] == 2
    assert c.ok(2, one) == accepted
    assert c.call(2, dict(one, id='stale'))['error'] == 'staleRevision'
    assert c.ok(3, dict(old, id='before_restart')) == expected
    current = dict(id='live', op='snapshot', cursor=reader)
    assert c.call(2, dict(current, cursor=blind)) == DENIED
    live = c.ok(3, current)
    assert live['revision'] == 2 and live['position'] == 1 and live['cells'] == two['cells']

    c.restart()
    assert c.ok(3, old) == expected
    assert c.ok(3, dict(old, id='fresh')) == expected
    assert c.ok(3, dict(old, id='second', revision=2)) == dict(
        ok=True, revision=2, author=1, cells=two['cells'])
    assert c.ok(3, dict(current, id='still_live')) == live
    assert c.ok(1, dict(id='check', op='snapshot'))['cells'] == two['cells']
    c.ok(1, dict(id='withdraw', op='revoke', subject=3))
    assert c.call(3, old) == DENIED
    assert c.call(3, dict(old, id='no_ticket')) == DENIED
    c.ok(1, dict(id='again', op='grant', subject=3, mask=1))
    assert c.call(3, old) == DENIED
    assert c.ok(3, dict(old, id='new_ticket')) == expected
    log = (c.data / 'vault.log').read_bytes()
    assert b'version one' not in log and b'version two' not in log
    print('PASS history, author, writer without read access, cursor, restart and revoked receipts')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        cluster = Cluster(sys.argv[1], Path(tmp))
        try:
            check(cluster)
        finally:
            cluster.close()
