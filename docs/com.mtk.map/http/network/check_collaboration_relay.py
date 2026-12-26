"""Loopback-only WWM test relay. Faults affect complete local test requests."""
from collections import Counter, deque
from contextlib import contextmanager
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
import random
import re
import sys
from threading import Thread
from time import sleep

KINDS = ('delay', 'drop_request', 'drop_reply', 'duplicate', 'drop_and_pause')
# Only durable operations have byte-for-byte receipts. Heartbeats and reads
# may legitimately observe different cursor positions on a later attempt.
DURABLE = {'open', 'create', 'edit', 'patch', 'propose', 'accept', 'reject',
           'undo', 'redo', 'restore', 'setRole'}


class LocalRelay(HTTPServer):
    def __init__(self, target, seed, random_faults):
        super().__init__(('127.0.0.1', 0), Forward)
        self.port = self.server_port
        self.target = target
        self.offline = False
        self.random_faults = random_faults
        self.rng = random.Random(seed)
        self.stats = Counter()
        self.events = deque(maxlen=2048)
        self.forced = deque()
        self.lost = {}
        self.failure = None

    def fail_next(self, kind, op=None):
        """Apply one forced fault to the next matching operation."""
        assert kind in KINDS, kind
        self.forced.append((kind, op))

    def choose(self, op):
        if self.offline:
            return 'offline'
        if self.forced and self.forced[0][1] in (None, op):
            return self.forced.popleft()[0]
        if self.random_faults:
            n = self.rng.randrange(100)
            if n < 24:
                return KINDS[n // 6]
        return 'pass'

    def handle_error(self, request, client_address):
        self.failure = sys.exc_info()[1]

    def check(self):
        if self.failure is not None:
            raise self.failure


class Forward(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def log_message(self, *args):
        pass

    def forward(self, data):
        link = HTTPConnection('127.0.0.1', self.server.target, timeout=20)
        try:
            link.request('POST', '/wwm', data, {'Content-Type': 'application/lmx',
                                                'Authorization': self.headers['Authorization']})
            response = link.getresponse()
            return response.status, response.read()
        finally:
            link.close()

    def do_POST(self):
        self.close_connection = True
        assert self.path == '/wwm'
        wire = self.server
        body = self.rfile.read(int(self.headers['Content-Length']))
        key = re.search(rb'\n    id: "([^"]+)"', body)[1].decode('ascii')
        op = re.search(rb'\\"op\\"\s*:\s*\\"(\w+)\\"', body)[1].decode('ascii')
        kind = wire.choose(op)
        wire.stats[kind] += 1
        wire.events.append((kind, op, key))
        if kind in ('offline', 'drop_request'):
            return
        if kind == 'delay':
            sleep(wire.rng.uniform(.005, .055))
        try:
            answer = self.forward(body)
            if kind == 'duplicate':
                second = self.forward(body)
                if op in DURABLE:
                    assert second == answer, ('receipt differs on duplicate', op, key)
                    wire.stats['duplicate_write'] += 1
        except OSError:
            wire.stats['upstream_closed'] += 1
            return
        if op in DURABLE:
            if key in wire.lost:
                assert wire.lost.pop(key) == (body, answer), ('receipt differs after loss', op, key)
                wire.stats['same_receipt'] += 1
            if kind in ('drop_reply', 'drop_and_pause'):
                wire.lost[key] = (body, answer)
        if kind == 'drop_and_pause':
            wire.offline = True
        if kind in ('drop_reply', 'drop_and_pause'):
            return
        status, response = answer
        try:
            self.send_response(status)
            self.send_header('Content-Type', 'application/lmx')
            self.send_header('Content-Length', str(len(response)))
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(response)
        except OSError:
            wire.stats['downstream_closed'] += 1


@contextmanager
def relay(port, seed=35, random_faults=False):
    """Set wire.offline to disconnect, or wire.target to follow a restarted owner."""
    with LocalRelay(port, seed, random_faults) as wire:
        thread = Thread(target=wire.serve_forever, args=(.05,), daemon=True)
        thread.start()
        try:
            yield wire
        finally:
            wire.shutdown()
            thread.join()
            wire.check()
