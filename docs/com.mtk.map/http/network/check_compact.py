"""Exercise the default interval. Optionally start with a pre-checkpoint owner."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

from check_restart import call, owner


def check(new, old, path):
    keys, data = path / 'keys', path / 'data'
    token = 'W' * 24
    env = dict(LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=token,
               LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    else:
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    run([old], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)
    log, alt = data / 'vault.log', data / 'vault.alt'
    with owner(old, env) as root:
        opened = call(root, token, 'start', 'open')
        key = opened['cursor']
        first = None
        for i in range(254):
            changed = call(root, token, f'change{i}', 'edit', cursor=key,
                           baseRevision=i, remove=0, cells=[i])
            assert changed['ok'] and changed['position'] == i + 1, changed
            if not i:
                first = changed
    assert log.is_file() and not alt.exists()
    before = log.stat().st_size
    with owner(new, env) as root:
        assert not alt.exists()
        assert call(root, token, 'start', 'open') == opened
        assert call(root, token, 'read', 'snapshot', cursor=key)['cells'] == list(range(254))
        assert not alt.exists()
        assert call(root, token, 'complete', 'move', cursor=key, position=7)['ok']
        assert not log.exists()
    after = alt.stat().st_size
    with owner(new, env) as root:
        snap = call(root, token, 'read', 'snapshot', cursor=key)
        assert snap['position'] == 7 and snap['cells'] == list(range(254)), snap
        assert call(root, token, 'change0', 'edit', cursor=key,
                    baseRevision=0, remove=0, cells=[0]) == first
        assert call(root, token, 'start', 'open') == opened
    print(f'PASS 255 rows ({before} bytes) → snapshot on change 256 ({after} bytes), exact retry')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit('usage: python3 -B check_compact.py NEW_OWNER [OLD_OWNER]')
    with TemporaryDirectory() as scratch:
        check(Path(sys.argv[1]).resolve(), Path(sys.argv[-1]).resolve(), Path(scratch))
