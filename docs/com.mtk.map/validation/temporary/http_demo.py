# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Two loopback processes. One request and one correlated reverse POST.
The fixture is a finite read-only map. The real document port is owner.lmx.
"""
from collections import defaultdict, deque
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from multiprocessing import get_context
from pathlib import Path
import re
import sys
from engine import Engine

DATA = Path(__file__).resolve().parents[2] / 'http'
BASE = '/lmx'
ROUTE = '/mix/%2Fcell'
MEDIA = 'application/lmx'
LIMIT = 16384


def decode(engine, raw):
    """Project one small closed envelope from the native Reader's graph."""
    children = defaultdict(list)
    for i, parent, idx, kind, _, ref, name, _, value in engine.read(raw):
        if ref or idx != len(children[parent]):
            raise ValueError('not the envelope tree')
        children[parent].append((i, kind, name, value))

    def fields(parent, depth):
        if depth > 5:
            raise ValueError('envelope depth')
        result = {}
        for i, kind, name, _ in children[parent]:
            if kind != 'frame' or not name or name in result or not children[i]:
                raise ValueError('expected unique fields')
            if len(children[i]) == 1 and children[i][0][1] == 'literal':
                child, _, _, text = children[i][0]
                if children[child] or not re.fullmatch(r'"[^"\\\x00-\x1f]*"', text):
                    raise ValueError('the fixture only accepts plain string literals')
                result[name] = text[1:-1]
            else:
                result[name] = fields(i, depth + 1)
        return result

    record = fields(0, 0)
    if set(record) != {'message'} or not isinstance(record['message'], dict):
        raise ValueError('one message')
    return record['message']


class Receive(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        server = self.server
        run = server.engine.run
        lengths = self.headers.get_all('Content-Length', [])
        value = lengths[0] if lengths else ''
        digits = value.lstrip('0') or '0'
        valid = bool(re.fullmatch('[0-9]+', value))
        size = int(digits) if valid and len(digits) < 6 else LIMIT + 1
        media = self.headers.get_all('Content-Type', []) == [MEDIA]
        code, = run(7, self.command == 'POST', len(lengths), 'Transfer-Encoding' in self.headers,
                    media, -1 if not valid else int(size > LIMIT))
        if code == 0:
            # Strip the mount prefix exactly once. Preserve the spelling of %2F.
            path = self.path
            valid = path.startswith('/') and '?' not in path and '#' not in path
            bound = path == BASE + server.route
            code, = run(8, valid, bound, 1, 1, 1)
            if code == 202:
                raw = self.rfile.read(size)
                try:
                    if len(raw) != size:
                        raise ValueError('incomplete body')
                    msg = decode(server.engine, raw)
                    if msg.get('to') != {'route': server.route}:
                        raise ValueError('different destination')
                    if not isinstance(msg.get('id'), str) or not msg['id']:
                        raise ValueError('missing id')
                    if server.route == ROUTE:
                        if set(msg) != {'id', 'to', 'replyTo', 'expression'}:
                            raise ValueError('request fields')
                        if msg['replyTo'] != {'route': '/reply'}:
                            raise ValueError('unknown return binding')
                        expr = msg['expression']
                        if not isinstance(expr, dict) or set(expr) != {'snapshot'}:
                            raise ValueError('operation')
                        body = expr['snapshot']
                        if not isinstance(body, dict) or set(body) != {'path'} or not isinstance(body['path'], str):
                            raise ValueError('snapshot path')
                        server.engine.canonical(body['path'])
                    elif msg.get('correlation') != server.pending:
                        raise ValueError('no matching request')
                    server.inbox.append((bytes(raw), msg))
                except (ValueError, UnicodeError):
                    code = 400
        self.send_response(code)
        if code == 405:
            self.send_header('Allow', 'POST')
        self.send_header('Content-Length', '0')
        self.end_headers()

    do_GET = do_PUT = do_DELETE = do_HEAD = do_PATCH = do_OPTIONS = do_POST


def endpoint(engine, route):
    server = HTTPServer(('127.0.0.1', 0), Receive)
    server.timeout = 12
    server.route, server.engine, server.inbox = route, engine, deque()
    return server


def send(port, route, data, method='POST', media=MEDIA):
    client = HTTPConnection('127.0.0.1', port, timeout=12)
    try:
        client.request(method, BASE + route, data, {'Content-Type': media})
        response = client.getresponse()
        assert not response.read()
        return response.status
    finally:
        client.close()


def service(folder, return_port, pipe):
    with Engine(folder) as engine, endpoint(engine, ROUTE) as server:
        pipe.send(server.server_port)
        for _ in range(9):
            server.handle_request()
            if not server.inbox:
                continue
            raw, request = server.inbox.popleft()
            pipe.send(raw)
            # An explicit test barrier proves that 202 precedes the owner turn.
            if not pipe.poll(12) or pipe.recv() != 'turn':
                raise RuntimeError('no owner turn')
            address = engine.canonical(request['expression']['snapshot']['path'])
            owner = engine.owner(address, [('3', 'root'), ('3.17', 'books')])
            cells = {'3.17.4.0.2': ('7', 'Микс')}
            status, = engine.run(9, owner == 'books', address in cells, 0, 0, 7)
            # The only return peer is supplied by the launcher, never by input.
            correlation = request['id']
            if status == 0:
                revision, text = cells[address]
                body = f'result:\n            path: "{address}"\n            revision: "{revision}"\n            text: "{text}"'
            else:
                reason = 'missing' if status == 2 else 'denied'
                body = f'failure:\n            path: "{address}"\n            reason: "{reason}"'
            reply = ('message:\n    id: "out-42"\n    to:\n        route: "/reply"\n'
                     f'    correlation: "{correlation}"\n    expression:\n        ' + body + '\n').encode()
            pipe.send(send(return_port, '/reply', reply))
            return
        raise RuntimeError('no valid request')


def exchange(folder, missing=False):
    context = get_context('spawn')
    parent, child = context.Pipe()
    req = (DATA / 'request.lmx').read_bytes()
    if missing:
        req = req.replace(b'read-42', b'read-43').replace(b'.0002"', b'.0009"')
    with Engine(folder) as engine, endpoint(engine, '/reply') as receiver:
        receiver.pending = decode(engine, req)['id']
        proc = context.Process(target=service, args=(folder, receiver.server_port, child))
        proc.start()
        child.close()
        try:
            assert parent.poll(15)
            port = parent.recv()
            assert send(port, ROUTE, req, 'GET') == 405
            assert send(port, ROUTE, req, media='text/plain') == 415
            assert send(port, ROUTE, b'x' * (LIMIT + 1)) == 413
            assert send(port, '/mix//cell', req) == 404
            assert send(port, ROUTE + '?a', req) == 400
            assert send(port, ROUTE, req.replace(b'%2Fcell', b'%2fcell')) == 400
            assert send(port, ROUTE, req.replace(b'003.017', b'3..17')) == 400
            assert send(port, ROUTE, req.replace(b'    to:', b'    id: "again"\n    to:')) == 400
            assert send(port, ROUTE, req) == 202
            assert parent.poll(8) and parent.recv() == req and not receiver.inbox
            parent.send('turn')
            receiver.handle_request()
            assert parent.poll(8) and parent.recv() == 202
            raw, result = receiver.inbox.popleft()
            assert not receiver.inbox
            if missing:
                assert raw == (DATA / 'failure.lmx').read_bytes()
                assert result['expression']['failure'] == {'path': '3.17.4.0.9', 'reason': 'missing'}
            else:
                assert raw == (DATA / 'reply.lmx').read_bytes()
            print('202, then', result['correlation'], result['expression'])
            proc.join(10)
            assert proc.exitcode == 0
        finally:
            if proc.is_alive():
                proc.terminate()
                proc.join()
            parent.close()


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    exchange(sys.argv[1])
    exchange(sys.argv[1], True)
