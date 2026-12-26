"""Linux. One stalled H at a neighbour must not block another Mix panel."""
from contextlib import ExitStack
from http.client import parse_headers
import json
from pathlib import Path
import re
import select
import shutil
import socket
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from check import Secure, line


def send(panel, ident, op, **fields):
    packet = json.dumps(dict(id=ident, op=op, **fields)).encode() + b'\n'
    panel.stdin.write(packet)
    panel.stdin.flush()


def call(panel, ident, op, timeout=30, **fields):
    send(panel, ident, op, **fields)
    assert select.select([panel.stdout], [], [], timeout)[0], (ident, 'blocked', timeout)
    result = json.loads(line(panel))
    assert result['ok'], (ident, result)
    return result


def hello(connection):
    # This endpoint has no keys and sends no data. Start timing only once
    # the root actually sent the complete encrypted hello to this branch.
    connection.settimeout(5)
    with connection.makefile('rb') as data:
        assert data.readline(128) == b'POST /wwm HTTP/1.1\r\n'
        headers = parse_headers(data)
        assert int(headers['Content-Length']) == 56
        assert re.fullmatch(rb'H[A-Za-z0-9_-]{55}', data.read(56))
    return monotonic()


def test(exe, tmp):
    folders = {name: tmp / name for name in ('root', 'desk', 'slow', 'alice', 'bob')}
    for folder in folders.values():
        folder.mkdir(mode=0o700)
        sp.run([exe], env=dict(LMX_MIX_MODE='keygen', LMX_MIX_KEYS=str(folder)),
               check=True, timeout=45)

    def pin(who, slot, peer):
        shutil.copy(folders[peer]/'public', folders[who]/f'{slot}.pub')

    for who in ('root', 'alice', 'bob'):
        pin(who, 1, 'root')
        pin(who, 'to-desk', 'desk')
        pin(who, 'to-slow', 'slow')
    for slot, who in enumerate(('alice', 'bob'), 2):
        pin('root', slot, who)
    for slot, who in enumerate(('desk', 'root', 'alice', 'bob'), 1):
        pin('desk', slot, who)

    with ExitStack() as stack:
        def start(who, mode, **config):
            env = dict(LMX_TREE_MODE=mode, LMX_TREE_CHANNEL=str(folders[who]), **config)
            proc = sp.Popen([exe], cwd=folders[who], env=env, stdin=sp.PIPE, stdout=sp.PIPE)
            stack.callback(Secure.stop, proc)
            return proc

        slow = stack.enter_context(socket.socket())
        slow.bind(('127.0.0.3', 0))
        slow.listen()
        slow.settimeout(10)
        desk = start('desk', 'node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='desk',
                     LMX_TREE_ROLES='ofww-', LMX_WWM_BIND='127.0.0.2')
        links = f'desk=127.0.0.2:{int(line(desk))},slow=127.0.0.3:{slow.getsockname()[1]}'
        root = start('root', 'node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='root',
                     LMX_TREE_ROLES='oww--', LMX_WWM_BIND='127.0.0.1', LMX_WWM_LINKS=links)
        port = str(int(line(root)))
        admin = start('root', 'admin', LMX_TREE_PORT=port)
        for path, target in enumerate(('desk', 'slow')):
            assert call(admin, target, 'attach', target=target)['path'] == str(path)
        alice = start('alice', 'panel', LMX_TREE_PORT=port)
        bob = start('bob', 'panel', LMX_TREE_PORT=port)
        cursor = call(bob, 'openDesk', 'open', path='0')['cursor']
        assert cursor.startswith('desk/')
        assert call(alice, 'ready', 'snapshot', path='0')['cells'] == []

        send(alice, 'stalled', 'snapshot', path='1')
        with slow.accept()[0] as conn:
            begin = hello(conn)
            saved = call(bob, 'liveEdit', 'edit', timeout=2, cursor=cursor,
                         remove=0, baseRevision=0, cells=['during'])
            assert saved['revision'] == 1
            assert call(bob, 'liveRead', 'snapshot', timeout=2, cursor=cursor)['cells'] == ['during']
            elapsed = monotonic() - begin
            assert elapsed < 2, ('desk waited for slow', elapsed)
            assert not select.select([alice.stdout, conn], [], [], 3 - elapsed)[0], 'early reply or close'
            result = json.loads(Secure.line(alice, timeout=7))
            assert not result['ok'] and 'cells' not in result
            wait = monotonic() - begin
            assert 3 <= wait < 10, wait
            print(f'PASS desk edit and read in {elapsed:.3f}s, slow failed in {wait:.3f}s', flush=True)

        send(alice, 'drop', 'snapshot', path='1')
        with slow.accept()[0] as conn:
            hello(conn)
            alice.kill()
            alice.wait(timeout=5)
            assert call(bob, 'afterDrop', 'snapshot', timeout=2, path='0')['cells'] == ['during']
            assert select.select([conn], [], [], 10)[0], 'stalled connection was not released'
            assert conn.recv(1) == b''
        assert call(bob, 'stillLive', 'snapshot', timeout=2, cursor=cursor)['revision'] == 1
        print('PASS client exit during H, pending connection released and desk cursor still live')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as work:
        test(Path(sys.argv[1]).resolve(), Path(work))
