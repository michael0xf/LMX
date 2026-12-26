"""У4. Torn writes, an unrelated archive page and a full volume in a private tree.

The second executable is an optional POSIX test build (build.sh TOOL DIR test-disk).
It performs a short write and reports ENOSPC without filling the machine's disk.
"""
from contextlib import ExitStack
from http.client import RemoteDisconnected
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

from check_collaboration import same, span
from check_collaboration_link import Run, TOKENS
from check_restart import call


def start(exe, folder, owner):
    server = Run(exe, folder, owner, 117, 0, 0)
    server.env['LMX_TREE_COMPACT'] = '0'
    port = server.start()
    created = call(port, TOKENS['root'], 'create0', 'create', text=server.text(), profile='lmx', pageBytes=8192)
    assert created['ok'] and created['path'] == '0'
    return server, port


def patch(port, server, key, rev, word, path='0'):
    return call(port, TOKENS['agent'], key, 'patch', path=path, baseRevision=rev,
                text=word, **span(server.text(), 'one'))


def verify(port, server, receipt, rev):
    # Replay even the oldest opaque ID, then check the live revision and author.
    assert patch(port, server, 'accepted', 0, 'ONE') == receipt
    word = 'ONE' if rev == 1 else 'NEW'
    same(call(port, TOKENS['alice'], 'current', 'snapshot', path='0'),
         server.text().replace('one', word), rev)
    rows = call(port, TOKENS['alice'], 'authors', 'revisions', path='0')['revisions']
    assert [r['revision'] for r in rows] == list(range(rev, -1, -1)), rows
    assert all(r['author'] == 'agent' for r in rows[:-1]), rows


def refuse(server, filename, reason):
    original = filename.read_bytes()
    assert len(original) > 1
    filename.write_bytes(original[:-1])
    # No port, no silent fallback to a different generation, no repair by
    # cutting committed bytes. Only the fixture knows the original data.
    damaged = {p: p.read_bytes() for p in filename.parent.parent.glob('*/*') if p.is_file()}
    child = run([server.exe], env=server.env, capture_output=True, timeout=45)
    assert child.returncode == 6 and not child.stdout and reason in child.stderr, child
    assert all(p.read_bytes() == buf for p, buf in damaged.items())
    filename.write_bytes(original)


def journal(exe):
    with TemporaryDirectory() as work, ExitStack() as owner:
        folder = Path(work)
        server, port = start(exe, folder, owner)
        accepted = patch(port, server, 'accepted', 0, 'ONE')
        assert accepted['ok']
        owner.close()
        log = folder / 'data/vault.log'
        marker = folder / 'keys/vault.head'
        refuse(server, log, b'incomplete or damaged')
        refuse(server, marker, b'commit marker')
        prefix = log.read_bytes()
        with log.open('ab') as stream:
            stream.write(b'partial')
        port = server.start()
        verify(port, server, accepted, 1)
        owner.close()
        assert log.read_bytes() == prefix
        # Force a checkpoint of the two committed mutations at startup.
        server.env['LMX_TREE_COMPACT'] = '2'
        port = server.start()
        verify(port, server, accepted, 1)
        owner.close()
        snapshot = folder / 'data/vault.alt'
        assert not log.exists()
        refuse(server, snapshot, b'incomplete or damaged')
        port = server.start()
        verify(port, server, accepted, 1)
        print('PASS truncated committed journal, marker and checkpoint refused before listen, '
              'only uncommitted tail discarded, original receipt and text restored')


def external_snapshot(exe):
    """A large document row is a separate mandatory part of its checkpoint."""
    with TemporaryDirectory() as work, ExitStack() as owner:
        folder = Path(work)
        server, port = start(exe, folder, owner)
        begin = span(server.text(), 'one')['beginByte']
        word = 'one'
        for rev in range(22):
            new = ('x' if rev % 2 else 'y') * 4000
            key = f'Wlarge_{rev+1:012d}'
            args = dict(path='0', baseRevision=rev, beginByte=begin, endByte=begin+len(word), text=new)
            result = call(port, TOKENS['agent'], key, 'patch', **args)
            assert result['ok'] and result['revision'] == rev + 1, result
            word = new
        owner.close()
        server.env['LMX_TREE_COMPACT'] = '23'
        server.start()
        owner.close()
        blob, = (folder / 'data').glob('*.?????????')
        assert blob.stat().st_size > 150000
        refuse(server, blob, b'Cannot read a Mix snapshot')
        port = server.start()
        assert call(port, TOKENS['agent'], key, 'patch', **args) == result
        same(call(port, TOKENS['alice'], 'current', 'snapshot', path='0'),
             server.text().replace('one', word), 22)
        print('PASS truncated external checkpoint page refused, full text and exact retry after repair')


def pages(exe):
    with TemporaryDirectory() as work, ExitStack() as owner:
        folder = Path(work)
        server, port = start(exe, folder, owner)
        other = call(port, TOKENS['root'], 'create1', 'create', text=server.text(), profile='lmx', pageBytes=8192)
        assert other['path'] == '1'
        handles = [call(port, TOKENS['alice'], f'open{i}', 'open', path=str(i))['cursor']
                   for i in range(2)]
        for rev in range(128):
            for i, first in enumerate(('AAA', 'BBB')):
                response = patch(port, server, f'Wpage{i}_{rev+1:012d}', rev,
                                 'END' if rev % 2 else first, str(i))
                assert response['ok'] and response['revision'] == rev + 1, response
        owner.close()
        server.env['LMX_TREE_COMPACT'] = '260'
        server.start()
        owner.close()
        first, second = (folder / 'data').glob('*.?????????')
        a, b = first.read_bytes(), second.read_bytes()
        assert len(a) == len(b) and a != b
        # Same owner, same generation, correct length, wrong contents.
        first.write_bytes(b)
        second.write_bytes(a)
        port = server.start()
        for cursor in handles:
            for op, params in [('version', dict(revision=1)), ('revisions', dict(skip=68)),
                               ('restore', dict(baseRevision=128, revision=1))]:
                reply = call(port, TOKENS['alice'], op + cursor, op, cursor=cursor, **params)
                assert reply.get('error') == 'historyUnavailable', reply
                assert 'history page' in reply['message'] and 'text' not in reply
            same(call(port, TOKENS['alice'], 'now' + cursor, 'snapshot', cursor=cursor),
                 server.text().replace('one', 'END'), 128)
        server.log.seek(0)
        assert b'failed verification' in server.log.read()
        owner.close()
        first.write_bytes(a)
        second.write_bytes(b)
        port = server.start()
        for cursor, word in zip(handles, ('AAA', 'BBB')):
            row = call(port, TOKENS['alice'], 'old' + cursor, 'version', cursor=cursor, revision=1)
            assert row['text'] == server.text().replace('one', word)
        print('PASS exchanged equal-size history pages refused on read and restore, '
              'latest revisions intact, both original pages readable after repair')


def disk(exe, instrumented, target):
    with TemporaryDirectory() as work, ExitStack() as owner:
        folder = Path(work)
        server, port = start(exe, folder, owner)
        accepted = patch(port, server, 'accepted', 0, 'ONE')
        assert accepted['ok']
        owner.close()
        log = folder / 'data/vault.log'
        marker = folder / 'keys/vault.head'
        length = log.stat().st_size
        boundary = marker.read_bytes()
        server.exe = instrumented
        server.env.update(MIX_TEST_FULL=target, LMX_TREE_COMPACT='3')
        port = server.start()
        try:
            patch(port, server, 'pending', 1, 'NEW')
        except (RemoteDisconnected, ConnectionResetError):
            pass
        else:
            raise AssertionError('owner replied after a failed write')
        assert server.child.wait(timeout=10) == 6
        server.log.seek(0)
        log_text = server.log.read()
        assert b'Mix storage is full' in log_text, log_text
        owner.close()
        if target == 'journal':
            assert log.stat().st_size == length + 5
        if target == 'marker':
            assert (folder / 'keys/vault.next').stat().st_size == 5
        if target == 'snapshot':
            assert (folder / 'data/vault.alt').stat().st_size == 5
        committed = target == 'snapshot'  # edit committed, new checkpoint unpublished
        assert (marker.read_bytes() != boundary) == committed
        server.exe = exe
        del server.env['MIX_TEST_FULL']
        port = server.start()
        verify(port, server, accepted, 2 if committed else 1)
        outcome = patch(port, server, 'pending', 1, 'NEW')
        assert outcome['ok'] and outcome['revision'] == 2, outcome
        owner.close()
        port = server.start()
        assert patch(port, server, 'pending', 1, 'NEW') == outcome
        verify(port, server, accepted, 2)
        print(f'PASS short {target} write then ENOSPC, no success response, '
              'accepted edit preserved, pending request applied exactly once')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit('usage: python3 -B check_collaboration_damage.py TREE [TEST_DISK_TREE]')
    tree = Path(sys.argv[1]).resolve()
    journal(tree)
    external_snapshot(tree)
    pages(tree)
    if len(sys.argv) == 3:
        for fault in ('journal', 'marker', 'snapshot'):
            disk(tree, Path(sys.argv[2]).resolve(), fault)
    else:
        print('SKIP ENOSPC, supply the test-disk owner as the second executable')
