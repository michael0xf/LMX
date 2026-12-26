"""Recover a root, its links, cursors and receipts after hard process stops."""
from contextlib import contextmanager
from pathlib import Path
import os
from threading import Timer
from subprocess import DEVNULL, PIPE, Popen, run
from tempfile import TemporaryDirectory
import sys

from business.check import call


@contextmanager
def owner(exe, env):
    with Popen([exe], env=env, stdin=DEVNULL, stdout=PIPE) as child:
        try:
            # Windows selectors cannot wait on an anonymous pipe.
            timeout = Timer(60, child.kill)
            timeout.start()
            try:
                line = child.stdout.readline()
            finally:
                timeout.cancel()
            assert line, ('owner stopped during startup', child.wait())
            yield int(line)
        finally:
            if child.poll() is None:
                child.kill()
            child.wait(timeout=10)


def check(exe, path):
    admin, alice, bob, upstream = ('A' * 24, 'E' * 24, 'B' * 24, 'N' * 24)
    env = dict(LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1')
    if os.name == 'nt':
        env['SystemRoot'] = os.environ['SystemRoot']
    with owner(exe, dict(env, LMX_WWM_SERVICE='desk', LMX_WWM_TOKEN=upstream,
                         LMX_WWM_PEERS='root=' + alice)) as desk:
        keys, data = path / 'keys', path / 'data'
        if os.name != 'nt':
            for folder in (keys, data):
                folder.mkdir(mode=0o700)
        env.update(LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=admin,
                   LMX_WWM_PEERS=f'alice={alice},bob={bob}',
                   LMX_WWM_LINKS=f'desk=127.0.0.1:{desk}/{alice}',
                   LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
        run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=30)
        again = run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), capture_output=True, timeout=30)
        assert again.returncode != 0 and not again.stdout
        with owner(exe, env) as root:
            other = run([exe], env=env, capture_output=True, timeout=30)
            assert other.returncode == 6 and not other.stdout, other
            print('PASS repeated initialization refused and second writer excluded')
            assert call(root, admin, 'attach', 'attach', target='desk')['path'] == '0'
            r = call(root, alice, 'openRemote', 'open', path='0')
            assert r['ok']
            remote = r['cursor']
            assert call(root, alice, 'openRoot', 'open', position=0)['ok']
            local = call(root, alice, 'openRoot', 'open', position=0)['cursor']
            b = call(root, bob, 'openWatch', 'open', position=0)['cursor']
            patch = dict(cursor=local, baseRevision=1, remove=0, cells=['first'])
            result = call(root, alice, 'writeRoot', 'edit', **patch)
            assert result['ok'] and result['position'] == 1
            assert call(root, admin, 'addLocal', 'create', cells=['nested'])['path'] == '2'
            nested = call(root, alice, 'openLocal', 'open', path='2')['cursor']
        # Emulate bytes written after the last committed journal record.
        log = data / 'vault.log'
        size = log.stat().st_size
        assert size > 0 and b'nested' not in log.read_bytes()
        if os.name != 'nt':
            (keys / 'vault.next').write_bytes(b'partial marker')
        with log.open('ab') as out:
            out.write(b'uncommitted tail')
        with owner(exe, env) as root:
            assert not (keys / 'vault.next').exists()
            if os.name != 'nt':
                assert log.stat().st_size == size
            assert call(root, alice, 'writeRoot', 'edit', **patch) == result
            assert call(root, alice, 'writeRoot', 'edit', **dict(patch, cells=['other']))['error'] == 'idConflict'
            snap = call(root, bob, 'watch', 'snapshot', cursor=b)
            assert snap['ok'] and snap['position'] == 1 and snap['cells'][0] == 'first'
            assert snap['cells'].count('first') == 1
            assert call(root, alice, 'nested', 'snapshot', cursor=nested)['cells'] == ['nested']
            assert call(root, alice, 'checkRemote', 'snapshot', cursor=remote)['path'] == '1'
            assert call(root, alice, 'shift', 'move', cursor=local, position=0)['ok']
            assert call(root, bob, 'release', 'close', cursor=b)['ok']
            assert call(root, admin, 'drop', 'detach', path='1')['ok']
        with owner(exe, env) as root:
            assert call(root, alice, 'afterMove', 'snapshot', cursor=local)['position'] == 0
            assert call(root, bob, 'closed', 'snapshot', cursor=b)['error'] == 'unknownCursor'
            assert call(root, alice, 'detached', 'snapshot', cursor=remote)['error'] == 'noRoute'
            assert call(root, admin, 'again', 'attach', slot=1, target='desk')['ok']
            assert call(root, alice, 'routedAgain', 'snapshot', cursor=remote)['path'] == '1'
        before = log.read_bytes()
        log.write_bytes(before[:-1])
        lost = run([exe], env=env, capture_output=True, timeout=30)
        assert lost.returncode == 6 and not lost.stdout and log.read_bytes() == before[:-1], lost
        print('PASS committed tail loss refused before opening port')
    print('PASS root restart, exact retry, local and remote cursors, torn tail and detach')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    with TemporaryDirectory() as scratch:
        check(Path(sys.argv[1]).resolve(), Path(scratch))
