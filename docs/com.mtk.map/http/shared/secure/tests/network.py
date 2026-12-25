"""Black-box tests of fresh L2 processes. Never use an existing key directory."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import random
import select
import shutil
from subprocess import PIPE, Popen, run
import sys
import tempfile

IP = '127.0.0.1'
DENIED = {'ok': False, 'error': 'denied'}
UNKNOWN = {'ok': False, 'error': 'unknown'}


class Cluster:
    def __init__(self, exe, base):
        self.exe = str(Path(exe).resolve())
        self.data = base / 'document'
        self.keys = {i: base / f'keys{i}' for i in range(1, 7)}
        self.owner = None
        self.clients = {}
        for folder in [self.data, *self.keys.values()]:
            folder.mkdir(mode=0o700)
        for actor in self.keys:
            run([self.exe], env=self.env(actor, 'keygen'), check=True, timeout=20)
        for i in self.keys:
            if i <= 5:
                shutil.copy(self.keys[i] / 'public', self.keys[1] / f'{i}.pub')
            if i > 1:
                shutil.copy(self.keys[1] / 'public', self.keys[i] / '1.pub')
        run([self.exe], env=self.env(1, 'init'), check=True, timeout=20)

    def env(self, actor, mode, port=None):
        env = dict(PATH='/usr/bin:/bin', LMX_MIX_IP=IP, LMX_MIX_MODE=mode,
                   LMX_MIX_KEYS=str(self.keys[actor]))
        if mode in ('init', 'owner'):
            env['LMX_MIX_DATA'] = str(self.data)
        if port:
            env['LMX_MIX_PORT'] = str(port)
        return env

    @staticmethod
    def line(proc, timeout=30):
        assert select.select([proc.stdout], [], [], timeout)[0], 'timeout'
        line = proc.stdout.readline()
        assert line, ('exited', proc.poll())
        return line

    def client(self, actor, port):
        return Popen([self.exe], env=self.env(actor, 'client', port), stdin=PIPE, stdout=PIPE)

    @staticmethod
    def stop(proc):
        if proc:
            proc.kill()
            proc.wait(timeout=10)
            if proc.stdin:
                proc.stdin.close()
            proc.stdout.close()

    def close(self):
        self.stop(self.owner)
        self.owner = None
        for proc in self.clients.values():
            self.stop(proc)
        self.clients.clear()

    def restart(self):
        self.close()
        self.owner = Popen([self.exe], env=self.env(1, 'owner'), stdout=PIPE)
        self.port = int(self.line(self.owner))
        for i in self.keys:
            self.clients[i] = self.client(i, self.port)

    def send(self, proc, message, timeout=30):
        raw = message if isinstance(message, str) else json.dumps(message, separators=(',', ':'))
        proc.stdin.write(raw.encode() + b'\n')
        proc.stdin.flush()
        return json.loads(self.line(proc, timeout))

    def call(self, actor, message):
        return self.send(self.clients[actor], message)

    def ok(self, actor, message):
        reply = self.call(actor, message)
        assert reply['ok'], (actor, message['id'], reply)
        return reply


def seed(c):
    assert c.call(6, dict(id='stranger', op='members')) == UNKNOWN
    assert c.call(2, dict(id='nobody', op='members')) == DENIED
    people = c.ok(1, dict(id='start', op='members'))
    assert [p['mask'] for p in people['members']] == [7, 0, 0, 0, 0]
    opened = c.ok(1, dict(id='root', op='open', position=0, bias='left'))
    cur = opened['cursor']
    edit = dict(id='seed', op='edit', cursor=cur, baseRevision=opened['revision'],
                remove=0, cells=['Shared note'])
    first = c.ok(1, edit)
    assert first['cells'] == edit['cells']
    assert c.call(1, edit) == first
    assert c.call(1, dict(edit, remove=1))['error'] == 'idConflict'
    c.restart()
    assert c.call(1, edit) == first
    return cur, first['revision']

def authority(c, root, revision):
    wrong = c.keys[2] / '1.pub'
    shutil.copy(c.keys[6] / 'public', wrong)
    fake = c.client(2, c.port)
    try:
        assert c.send(fake, dict(op='members', id='wrong')) == UNKNOWN
    finally:
        c.stop(fake)
        shutil.copy(c.keys[1] / 'public', wrong)
    assert c.call(1, dict(id='spoof', op='members', actor=1, mask=7)) == DENIED
    assert c.call(1, '{"id":"twice","op":"members","op":"members"}') == DENIED
    assert c.call(1, dict(op='grant', subject=2, mask=7, id='all')) == DENIED
    c.ok(1, dict(op='grant', subject=2, mask=5, id='delegate'))
    for mask in (2, 5, 7):
        assert c.call(2, dict(op='grant', subject=3, mask=mask, id=f'm{mask}')) == DENIED
    c.ok(2, dict(op='grant', subject=3, mask=1, id='leaf'))
    opened = {i: c.ok(i, dict(op='open', id='my_cursor')) for i in (2, 3)}
    old = dict(op='snapshot', id='remember', cursor=opened[3]['cursor'])
    assert c.ok(3, old)['cells'] == opened[3]['cells']
    assert c.call(3, dict(old, id='borrow', cursor=root))['error'] == 'unknownCursor'
    assert c.call(3, dict(op='grant', subject=4, mask=1, id='pass')) == DENIED
    assert c.call(3, dict(op='edit', cursor=old['cursor'], baseRevision=revision,
                          cells=['forbidden'], remove=0, id='edit')) == DENIED
    c.ok(1, dict(op='revoke', subject=2, id='withdraw'))
    for actor in (2, 3):
        assert c.call(actor, dict(op='open', id='my_cursor')) == DENIED
        assert c.call(actor, dict(old, id='new', cursor=opened[actor]['cursor'])) == DENIED
    c.restart()
    assert c.call(3, old) == DENIED
    c.ok(1, dict(op='grant', subject=2, mask=1, id='read_only'))
    assert c.call(2, dict(op='revoke', subject=3, id='former')) == DENIED
    c.ok(1, dict(op='grant', subject=3, mask=2, id='blind'))
    assert c.call(2, dict(op='revoke', subject=3, id='former_again')) == DENIED
    c.ok(1, dict(op='revoke', subject=2, id='withdraw_read'))
    blind = c.ok(3, dict(op='open', id='write'))
    assert 'cells' not in blind and c.call(3, old) == DENIED
    new = c.ok(3, dict(op='edit', cursor=blind['cursor'], baseRevision=revision,
                       cells=['blind'], remove=0, id='blind_edit'))
    assert 'cells' not in new and new['revision'] == revision + 1
    c.ok(1, dict(op='revoke', subject=3, id='again'))
    for actor in range(2, 6):
        c.ok(1, dict(op='grant', subject=actor, mask=3, id=f'rights{actor}'))
    assert c.call(3, old) == DENIED
    assert c.call(3, dict(old, id='invalid'))['error'] == 'unknownCursor'
    assert c.call(3, dict(op='edit', cursor=blind['cursor'], id='no'))['error'] == 'unknownCursor'
    return revision + 1


def race(c, revision, rounds):
    rng = random.Random(20261225)
    ids = list(range(1, 6))
    cursors = {i: c.ok(i, dict(id='race', op='open', bias='left'))['cursor'] for i in ids}
    cells = c.ok(1, dict(id='initial', op='snapshot'))['cells']
    with ThreadPoolExecutor(len(ids)) as pool:
        for n in range(rounds):
            here = rng.randrange(len(cells) + 1)
            rng.shuffle(ids)
            for i in ids:
                c.ok(i, dict(id=f'p{n}', op='move', cursor=cursors[i], position=here))
            jobs = {i: dict(id=f'e{n}', op='edit', cursor=cursors[i], baseRevision=revision,
                            remove=rng.randint(0, min(1, len(cells) - here)),
                            cells=[f'{i}-{n}-{rng.getrandbits(32)}']) for i in ids}
            replies = dict(zip(ids, pool.map(lambda i: c.call(i, jobs[i]), ids)))
            winner, = [i for i in ids if replies[i]['ok']]
            revision += 1
            job = jobs[winner]
            cells[here:here+job['remove']] = job['cells']
            for i in ids:
                answer = replies[i]
                assert answer['revision'] == revision
                if i != winner:
                    assert answer['error'] == 'staleRevision'
                assert c.call(i, jobs[i]) == answer
            loser = next(i for i in ids if i != winner)
            retry = dict(jobs[loser], id=f'r{n}', baseRevision=revision, remove=0)
            position = c.ok(loser, dict(id=f'b{n}', op='snapshot', cursor=cursors[loser]))['position']
            cells[position:position] = retry['cells']
            revision += 1
            assert c.ok(loser, retry)['cells'] == cells
    c.restart()
    for i in ids:
        assert c.call(i, jobs[i]) == replies[i]
        snap = c.ok(i, dict(id='finish', op='snapshot', cursor=cursors[i]))
        assert snap['cells'] == cells and snap['revision'] == revision
    print(f'PASS {rounds} races, {5*rounds} simultaneous attempts, {rounds} fresh retries, '
          f'five matching snapshots at revision {revision}')

def disk(c):
    c.close()
    log = (c.data / 'vault.log').read_bytes()
    assert b'Shared note' not in log and b'blind_edit' not in log
    for folder in c.keys.values():
        assert (folder / 'secret').read_bytes() not in log
    pin = c.keys[1] / '3.pub'
    shutil.copy(c.keys[6] / 'public', pin)
    rejected = run([c.exe], env=c.env(1, 'owner'), capture_output=True, timeout=20)
    assert rejected.returncode == 3 and not rejected.stdout


def main():
    import interrupt
    with tempfile.TemporaryDirectory() as d:
        c = Cluster(sys.argv[1], Path(d))
        try:
            c.restart()
            cursor, rev = seed(c)
            if len(sys.argv) == 3:
                driver = Path(__file__).resolve().parents[4] / 'lmx_commander/native/tests/shared.py'
                run([sys.executable, '-B', driver, str(Path(sys.argv[2]).resolve()), c.exe,
                     c.keys[1], c.keys[2], IP, str(c.port), '2'], check=True, timeout=240)
            rev = authority(c, cursor, rev)
            print('PASS six clients, delegation, withdrawal, reissue, receipts and write-only ticket')
            rev = interrupt.check(c, cursor, rev)
            print('PASS H/A/Q/R interruption and damage, lost reply, replay and recovery')
            race(c, rev, 50)
            disk(c)
            print('PASS roster substitution refused on restart')
        finally:
            c.close()


if __name__ == '__main__':
    main()
