"""Exercise the real wwm listener on a separate loopback IP via a recording relay."""
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from subprocess import Popen, PIPE
from tempfile import TemporaryDirectory
from threading import Thread
import sys

from check_restart import owner
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'shared/secure/tests'))
from network import Cluster


def post(port, body, ip='127.0.0.2'):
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
        status, data = post(self.server.target, packet)
        self.server.frames.append((bytes(self.headers), packet, data))
        if data[:1] == self.server.truncate:
            self.server.truncate = None
            data = data[:-1]
        self.send_response(status)
        self.send_header('Connection', 'close')
        self.send_header('Content-Type', 'application/lmx')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def test(exe, tmp):
    c = Cluster(exe, tmp)
    token = 'only-used-for-local-configuration'
    env = dict(LMX_WWM_BIND='127.0.0.2', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_TREE_ROLES='oww--', LMX_WWM_TOKEN=token, LMX_TREE_CHANNEL=str(c.keys[1]))
    with owner(exe, env) as port, HTTPServer(('127.0.0.1', 0), Relay) as relay:
        relay.target, relay.frames = port, []
        relay.truncate = None
        thread = Thread(target=relay.serve_forever, daemon=True)
        thread.start()
        try:
            for i in (2, 3, 6):
                config = dict(LMX_TREE_PORT=str(relay.server_port), LMX_TREE_MODE='panel',
                              LMX_TREE_CHANNEL=str(c.keys[i]))
                c.clients[i] = Popen([exe], env=config, stdin=PIPE, stdout=PIPE)
            opened = c.call(2, dict(id='first', op='open', position=0))
            assert opened['ok'], (opened, [(p[:1], r[:8]) for _, p, r in relay.frames])
            cursor = opened['cursor']
            edit = dict(id='write', op='edit', cursor=cursor, cells=['UNIQUE_CONTENT'],
                        baseRevision=0, remove=0)
            for kind in (b'A', b'R'):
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
            relay.shutdown()
            thread.join()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as directory:
        test(Path(sys.argv[1]).resolve(), Path(directory))
