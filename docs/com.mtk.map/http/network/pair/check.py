"""Two foreground utilities with isolated PTYs and new, private test keys."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import pty
import re
import select
import socket
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
import time

IP = '127.0.0.1'


class Screen:
    def __init__(self, process, fd):
        self.process = process
        self.fd = fd
        self.out = b''

    def expect(self, pattern):
        end = time.monotonic() + 15
        while True:
            match = re.search(pattern, self.out)
            if match:
                self.out = self.out[match.end():]
                return match
            assert select.select([self.fd], [], [], max(0, end-time.monotonic()))[0], pattern
            try:
                data = os.read(self.fd, 4096)
            except OSError as error:
                raise AssertionError((pattern, self.out)) from error
            assert data, pattern
            self.out += data

    def answer(self, value):
        os.write(self.fd, value+b'\n')

    def exited(self, status):
        assert self.process.wait(timeout=10) == status, (self.out, self.process.returncode)


@contextmanager
def run(exe, *args):
    master, slave = pty.openpty()
    try:
        with sp.Popen([exe, *args], stdin=slave, stdout=slave, stderr=slave) as child:
            try:
                os.close(slave)
                slave = -1
                yield Screen(child, master)
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        if slave >= 0:
            os.close(slave)
        os.close(master)


def pair(exe, server, guest, slot='2', fail='', ip=IP):
    with run(exe, 'offer', server, ip, '0', slot) as owner:
        port = owner.expect(rb'Listening \S+ (\d+)').group(1)
        with run(exe, 'join', guest, ip, port) as client:
            if fail == 'pin':
                owner.expect(b'Peer changed')
            elif fail == 'duplicate':
                owner.expect(b'already occupies another slot')
            else:
                code = owner.expect(rb'Pair code ([0-9a-f]{12})').group(1)
                client.expect(b'Enter the code')
                client.answer(code if fail != 'code' else bytes([code[0] ^ 1])+code[1:])
                if fail == 'code':
                    client.expect(b'Code mismatch')
                else:
                    client.expect(b'Code matches')
                    client.answer(b'NO' if fail == 'client' else b'YES')
                    if fail != 'client':
                        owner.expect(b'Type YES')
                        owner.answer(b'NO' if fail == 'owner' else b'YES')
            if not fail:
                owner.expect(b'Both machines pinned')
                client.expect(b'Both machines pinned')
            owner.exited(int(bool(fail)))
            client.exited(int(bool(fail)))


def check(exe, base):
    a, b, c = base/'owner', base/'guest', base/'other'
    assert sp.run([exe, 'offer', a, IP, '0'], input=b'YES\n', capture_output=True,
                  timeout=10).returncode == 1
    # A partial exchange must never reach a code prompt or create a pin.
    with run(exe, 'offer', a, IP, '0') as owner:
        port = int(owner.expect(rb'Listening \S+ (\d+)').group(1))
        with socket.create_connection((IP, port), timeout=3) as other:
            other.sendall(b'short')
        owner.exited(1)
    for fail in ('code', 'client', 'owner'):
        pair(exe, a, b, fail=fail)
        assert not a.exists() and not b.exists()
    with run(exe, 'offer', a, IP, '0') as owner:
        port = owner.expect(rb'Listening \S+ (\d+)').group(1)
        with run(exe, 'join', base/'missing'/'child', IP, port) as client:
            code = owner.expect(rb'Pair code ([0-9a-f]{12})').group(1)
            client.expect(b'Enter the code')
            client.answer(code)
            client.expect(b'Code matches')
            client.answer(b'YES')
            owner.expect(b'Type YES')
            owner.answer(b'YES')
            owner.exited(1)
            client.exited(1)
    assert not (a/'2.pub').exists()
    print('PASS terminal only, short exchange, code mismatch and cancellation on either side')
    pair(exe, a, b)
    expected = {p: p.read_bytes() for d in (a, b) for p in d.iterdir()}
    assert expected[a/'1.pub'] == expected[b/'1.pub'] == expected[a/'public']
    assert expected[a/'2.pub'] == expected[b/'public']
    assert all(p.stat().st_mode & 0o777 == 0o600 for p in expected)
    pair(exe, a, b)
    pair(exe, a, c, fail='pin')
    pair(exe, a, b, slot='3', fail='duplicate')
    assert not c.exists() and not (a/'3.pub').exists()
    assert expected == {p: p.read_bytes() for d in (a, b) for p in d.iterdir()}
    print('PASS two-way pins, strict permissions, same pair, changed peer and duplicate slot')
    return a, b


def verify_tree(exe, a, b):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from check_restart import owner
    env = dict(LMX_TREE_MODE='node', LMX_WWM_BIND=IP, LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_TREE_ROLES='or---', LMX_TREE_CHANNEL=str(a))
    with owner(exe, env) as port:
        cfg = dict(LMX_TREE_MODE='panel', LMX_TREE_IP=IP, LMX_TREE_PORT=str(port),
                   LMX_TREE_CHANNEL=str(b))
        result = sp.run([exe], env=cfg, input=b'{"id":"check","op":"snapshot","path":""}\n',
                        capture_output=True, timeout=20, check=True)
        reply = json.loads(result.stdout)
        assert reply['ok'] and reply['cells'] == [], reply
    print('PASS paired directories serve a real Mix snapshot over the protected channel')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2, 3):
        raise SystemExit('usage: python3 -B pair/check.py MIX_PAIR [TREE_OWNER_AND_CLIENT]')
    with TemporaryDirectory() as scratch:
        paths = check(Path(sys.argv[1]).resolve(), Path(scratch))
        if len(sys.argv) == 3:
            verify_tree(Path(sys.argv[2]).resolve(), *paths)
