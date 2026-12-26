"""Recover a root, its links, cursors and receipts after hard process stops."""
from contextlib import contextmanager, nullcontext
from pathlib import Path
import os
from threading import Timer
from subprocess import DEVNULL, PIPE, Popen, TimeoutExpired, run
from tempfile import TemporaryDirectory, TemporaryFile
import sys

from http.client import HTTPConnection
import json


def call(port, token, key, op, *, denied=False, **fields):
    args = json.dumps(dict(op=op, **fields), separators=(',', ':'))
    literal = json.dumps(args).replace('{', r'\173')
    message = (f'message:\n    id: "{key}"\n    expression:\n'
               f'        wwm:\n            paramsJson: {literal}\n')
    link = HTTPConnection('127.0.0.1', port, timeout=15)
    try:
        link.request('POST', '/wwm', message, {'Content-Type': 'application/lmx',
                                               'Authorization': 'Bearer ' + token})
        reply = link.getresponse()
        body = reply.read().decode()
        if denied:
            assert reply.status == 403 and 'cells' not in body
            return
        assert reply.status == 200, (op, reply.status, body)
        prefix = (f'message:\n    correlation: "{key}"\n    expression:\n'
                  f'        result:\n            json: ')
        assert body.startswith(prefix)
        return json.loads(json.loads(body[len(prefix):].replace(r'\173', '{')))
    finally:
        link.close()


@contextmanager
def owner(exe, env, *, trace=None):
    # Never let a full stderr pipe stop an owner. Record its state before
    # teardown can replace a real exit code with the test's own kill signal.
    with (TemporaryFile() if trace else nullcontext()) as log, \
            Popen([exe], env=env, stdin=DEVNULL, stdout=PIPE, stderr=log) as child:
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
            if trace and child.poll() is not None:
                raise AssertionError(('owner exited during test', child.returncode))
        except BaseException:
            if trace and child.poll() is None:
                try:
                    child.wait(timeout=0.5)
                except TimeoutExpired:
                    pass
            raise
        finally:
            status = child.poll()
            if child.poll() is None:
                child.kill()
            child.wait(timeout=10)
            if trace:
                state = 'running' if status is None else f'exit {status}'
                size = log.seek(0, os.SEEK_END)
                log.seek(max(0, size - 4096))
                tail = log.read().decode('utf-8', 'replace').splitlines()[-6:]
                print(f'Owner {trace} before cleanup = {state}, stderr tail = {tail!r}',
                      file=sys.stderr, flush=True)


def check(exe, path, compact):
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
        if compact:
            env['LMX_TREE_COMPACT'] = '5'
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
        log = data / ('vault.alt' if compact else 'vault.log')
        if compact:
            assert not (data / 'vault.log').exists()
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
        if compact:
            # Second generation switch and no remaining tail. A closed
            # cursor must not be resurrected or its id recycled.
            assert not log.exists()
            log = data / 'vault.log'
            with owner(exe, env) as root:
                assert call(root, alice, 'writeRoot', 'edit', **patch) == result
                assert call(root, bob, 'checkClosed', 'snapshot', cursor=b)['error'] == 'unknownCursor'
                assert call(root, alice, 'afterBoth', 'snapshot', cursor=nested)['cells'] == ['nested']
                assert call(root, alice, 'remoteAfterBoth', 'snapshot', cursor=remote)['path'] == '1'
                after = call(root, bob, 'later', 'open', position=0, bias='left')['cursor']
                assert after not in (local, b, nested)
                change = dict(cursor=local, baseRevision=5, remove=0, cells=[{'document': True}, None])
                more = call(root, alice, 'againEdit', 'edit', **change)
                assert more['ok'], more
            env['LMX_TREE_COMPACT'] = '1'
            # The old tail triggers one checkpoint before listening.
            with owner(exe, env) as root:
                assert call(root, alice, 'againEdit', 'edit', **change) == more
                assert not log.exists()
            log = data / 'vault.alt'
            env['LMX_TREE_COMPACT'] = '0'
            with owner(exe, env) as root:
                snap = call(root, bob, 'leftBias', 'snapshot', cursor=after)
                assert snap['position'] == 0 and snap['cells'][:2] == change['cells'], snap
                assert call(root, alice, 'rightBias', 'snapshot', cursor=local)['position'] == 2
                assert call(root, alice, 'shiftedLocal', 'snapshot', cursor=nested)['path'] == '4'
                assert call(root, alice, 'shiftedRemote', 'snapshot', cursor=remote)['path'] == '3'
            print('PASS live snapshots in both slots, tail, receipts, cursor bias and startup compaction')
        before = log.read_bytes()
        log.write_bytes(before[:-1])
        lost = run([exe], env=env, capture_output=True, timeout=30)
        assert lost.returncode == 6 and not lost.stdout and log.read_bytes() == before[:-1], lost
        print('PASS committed tail loss refused before opening port')
    print('PASS root restart, exact retry, local and remote cursors, torn tail and detach')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    for compact in (False, True):
        with TemporaryDirectory() as scratch:
            check(Path(sys.argv[1]).resolve(), Path(scratch), compact)
