"""A full set of cursor anchors across splits, regrouping, restart and reuse."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from check_collaboration import KEYS, tree
from check_restart import call, owner
from test_keys import system_env


def check(exe, directory):
    keys, data = directory / 'keys', directory / 'data'
    if os.name != 'nt':
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    token = KEYS['root']
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=token, LMX_TREE_COMPACT='128',
               LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
    run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)
    serial = 0

    def request(op, error=None, **params):
        nonlocal serial
        serial += 1
        reply = call(port, token, f'Wcursors_{serial:012d}', op, **params)
        if error:
            assert not reply['ok'] and reply['error'] == error, (op, reply)
        else:
            assert reply['ok'], (op, reply)
        return reply

    cells = list(range(96))
    with owner(exe, env) as port:
        cursors = [request('open', bias='right' if i % 2 else 'left')['cursor'] for i in range(256)]
        assert len(set(cursors)) == 256
        request('open', error='limit')
        request('edit', cursor=cursors[0], baseRevision=0, remove=0, cells=cells)
        for i, cursor in enumerate(cursors):
            assert request('snapshot', cursor=cursor)['position'] == 96 * (i % 2)
            request('move', cursor=cursor, position=48)

    # A checkpoint holds most of the moves. The final move is in its tail.
    with owner(exe, env) as port:
        request('open', error='limit')
        for cursor in cursors:
            assert request('snapshot', cursor=cursor)['position'] == 48
            request('close', cursor=cursor)
        request('snapshot', cursor=cursors[0], error='unknownCursor')

    with owner(exe, env) as port:
        cursor = request('open')['cursor']
        assert cursor not in cursors
        assert request('snapshot', cursor=cursor)['cells'] == cells
        request('snapshot', cursor=cursors[-1], error='unknownCursor')
    print('PASS 256 cursors, page splits, regrouping, two restarts, release and reuse')


if __name__ == '__main__':
    with TemporaryDirectory() as scratch:
        check(tree(), Path(scratch))
