"""Exercise the real wwm listener on loopback via a recording relay."""
from contextlib import contextmanager
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from subprocess import Popen, PIPE
from tempfile import TemporaryDirectory
from threading import Thread
import sys

from check_restart import owner
from test_keys import client_exe, line, make_keys, system_env
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'shared/secure/tests'))
from network import Cluster


TARGET = '127.0.0.2' if sys.platform.startswith('linux') else '127.0.0.1'


class Channel(Cluster):
    """Reuse the request/response driver without initializing a separate Mix vault."""
    line = staticmethod(line)

    def __init__(self, exe, tmp):
        folders = make_keys(exe, tmp)
        # Actor 6 knows the root, but the root has no pin for that actor.
        (folders['root'] / '5.pub').unlink()
        self.keys = {1: folders['root'], 2: folders['alice'], 3: folders['bob'],
                     4: folders['desk'], 6: folders['rogue']}
        self.clients = {}
        self.owner = None


def post(port, body, ip=TARGET):
    http = HTTPConnection(ip, port, timeout=15)
    try:
        http.request('POST', '/wwm', body, {'Content-Type': 'application/lmx',
                                          'Authorization': 'Bearer v1'})
        response = http.getresponse()
        return response.status, response.read()
    finally:
        http.close()


class Relay(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def do_POST(self):
        packet = self.rfile.read(int(self.headers['Content-Length']))
        if packet[:1] == self.server.truncate:
            self.server.truncate = None
            packet = packet[:-1]
        status, data = post(self.server.target, packet)
        self.server.frames.append((bytes(self.headers), packet, data))
        if data[:1] == self.server.truncate:
            if self.server.skip:
                self.server.skip -= 1
            else:
                self.server.truncate = None
                data = data[:-1]
        self.send_response(status)
        self.send_header('Connection', 'close')
        self.send_header('Content-Type', 'application/lmx')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@contextmanager
def record(port):
    with HTTPServer(('127.0.0.1', 0), Relay) as relay:
        relay.target, relay.frames = port, []
        relay.truncate, relay.skip = None, 0
        thread = Thread(target=relay.serve_forever, daemon=True)
        thread.start()
        try:
            yield relay
        finally:
            relay.shutdown()
            thread.join()


def test(exe, tmp):
    c = Channel(exe, tmp)
    token = 'only-used-for-local-configuration'
    env = dict(system_env(), LMX_WWM_BIND=TARGET, LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_TREE_ROLES='oww--', LMX_WWM_TOKEN=token, LMX_TREE_CHANNEL=str(c.keys[1]))
    with owner(exe, env) as port, record(port) as relay:
        try:
            for i in (2, 3, 6):
                config = dict(system_env(), LMX_TREE_PORT=str(relay.server_port), LMX_TREE_MODE='panel',
                              LMX_TREE_CHANNEL=str(c.keys[i]))
                c.clients[i] = Popen([client_exe(exe)], env=config, stdin=PIPE, stdout=PIPE)
            opened = c.call(2, dict(id='first', op='open', position=0))
            assert opened['ok'], (opened, [(p[:1], r[:8]) for _, p, r in relay.frames])
            cursor = opened['cursor']
            edit = dict(id='write', op='edit', cursor=cursor, cells=['UNIQUE_CONTENT'],
                        baseRevision=0, remove=0)
            for kind in (b'H', b'A', b'Q', b'R'):
                relay.truncate = kind
                assert not c.call(2, edit)['ok']
                assert relay.truncate is None
            receipt = c.call(2, edit)
            assert receipt['ok'], receipt
            assert c.call(2, edit) == receipt
            assert not c.call(2, dict(edit, cells=['different']))['ok']
            assert not c.call(3, dict(id='read', op='snapshot', cursor=cursor))['ok']
            result = c.call(3, dict(id='other', op='snapshot', path=''))
            assert result['cells'] == edit['cells'], result
            assert not c.call(6, dict(id='foreign', op='snapshot', path=''))['ok']
            assert post(port, b'message:\n    id: "test"\n')[0] == 403
            packets = relay.frames
            assert [(p[:1], r[:1]) for _, p, r in packets[:2]] == [(b'H', b'A'), (b'Q', b'R')]
            for _, frame, _ in packets[:2]:
                assert post(port, frame)[0] == 403
                assert post(port, frame[:-1])[0] == 403
            wire = b''.join(b''.join(row) for row in packets)
            for private in [b'UNIQUE_CONTENT', token.encode(), b'baseRevision',
                            *((k/'secret').read_bytes() for k in c.keys.values())]:
                assert private not in wire
            print('PASS H/A/Q/R, two editors, retry, replay, truncation, foreign key and capture')
        finally:
            c.close()
    forwarded(exe, c)


def forwarded(exe, c):
    # This time the recorder sits between two real owners. The first R
    # carries the editor's A. The second carries the receipt of its edit.
    # The common fixture already supplies desk's three pins and to-desk.pub.
    node = dict(system_env(), LMX_TREE_MODE='node', LMX_WWM_TREE='1')
    desk = dict(node, LMX_WWM_BIND=TARGET, LMX_WWM_SERVICE='desk',
                LMX_TREE_ROLES='ofw--', LMX_TREE_CHANNEL=str(c.keys[4]))

    def start(actor, port, ip='127.0.0.1'):
        env = dict(system_env(), LMX_TREE_CHANNEL=str(c.keys[actor]), LMX_TREE_IP=ip,
                   LMX_TREE_MODE='admin' if actor == 1 else 'panel', LMX_TREE_PORT=str(port))
        return Popen([client_exe(exe)], env=env, stdin=PIPE, stdout=PIPE)

    with owner(exe, desk) as target, record(target) as wire:
        root = dict(node, LMX_WWM_SERVICE='root', LMX_TREE_ROLES='ow---',
                    LMX_TREE_CHANNEL=str(c.keys[1]), LMX_WWM_LINKS=f'desk=127.0.0.1:{wire.server_port}')
        with owner(exe, root) as port:
            try:
                # A different service at the root address cannot replace the pinned root.
                c.clients[2] = start(2, target, TARGET)
                assert not c.call(2, dict(id='otherRoot', op='snapshot'))['ok']
                c.close()
                for actor in (1, 2):
                    c.clients[actor] = start(actor, port)
                assert c.ok(1, dict(id='attachDesk', op='attach', target='desk'))['path'] == '0'
                cursor = c.ok(2, dict(id='openDesk', op='open', path='0'))['cursor']
                assert cursor.startswith('desk/')
                edit = dict(id='write', op='edit', cursor=cursor, remove=0,
                            baseRevision=0, cells=['RELAYED_CONTENT'])
                wire.truncate, wire.skip = b'R', 1
                assert not c.call(2, edit)['ok'] and wire.truncate is None
                view = c.ok(2, dict(id='beforeRetry', op='snapshot', cursor=cursor))
                assert view['revision'] == 1 and view['cells'] == edit['cells'], view
                receipt = c.ok(2, edit)
                assert receipt['revision'] == 1 and c.ok(2, edit) == receipt
                view = c.ok(2, dict(id='afterRetry', op='snapshot', cursor=cursor))
                assert view['revision'] == 1 and view['cells'] == edit['cells'], view
                blocked = c.call(1, dict(id='blocked', op='snapshot', path='0'))
                assert not blocked['ok'] and 'cells' not in blocked
                capture = b''.join(b''.join(row) for row in wire.frames)
                for item in (b'RELAYED_CONTENT', b'baseRevision', b'beforeRetry',
                             *((folder/'secret').read_bytes() for folder in c.keys.values())):
                    assert item not in capture
                print('PASS wrong root, lost forwarded receipt, exactly one edit and sealed second hop')
            finally:
                c.close()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as directory:
        test(Path(sys.argv[1]).resolve(), Path(directory))
