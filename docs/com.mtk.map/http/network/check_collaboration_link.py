"""C1. Four real text clients, one journaled owner and a failing loopback relay.

Use --seed 35 (also 84 and 117) --steps 1000, or --seconds 3600 for the soak.
Only edit operations consume receipts after the initial create and two opens.
RSS uses /proc on Linux and optional psutil elsewhere.
"""
import argparse
from collections import Counter
from contextlib import ExitStack, contextmanager, nullcontext
import json
import os
from pathlib import Path
from random import Random
from subprocess import DEVNULL, PIPE, Popen, run
import sys
from tempfile import TemporaryDirectory, TemporaryFile
from time import monotonic, sleep
from zlib import crc32

from check_collaboration import KEYS, EDITORS, same, span
from check_collaboration_relay import DURABLE, relay
from check_restart import call
from test_keys import client_exe, line, system_env


AGENTS = ('agent', 'agent2')
ACTORS = EDITORS + AGENTS
TOKENS = dict(KEYS, agent2='H' * 24)


def rss_kib(pid):
    if sys.platform.startswith('linux'):
        rows = Path(f'/proc/{pid}/status').read_text().splitlines()
        return int(next(row for row in rows if row.startswith('VmRSS:')).split()[1])
    try:
        import psutil
    except ImportError:
        return None
    return psutil.Process(pid).memory_info().rss // 1024


def oom_kills():
    # /proc/vmstat covers the whole host. An increase there alone cannot
    # establish which process was killed. Prefer a cgroup-local counter.
    for path in ('/sys/fs/cgroup/memory.events', '/proc/vmstat'):
        try:
            for row in Path(path).read_text().splitlines():
                if row.startswith('oom_kill '):
                    return path, int(row.split()[1])
        except OSError:
            continue
    return None


@contextmanager
def process(exe, env, stderr=None):
    with Popen([exe], env=env, stdin=DEVNULL if env['LMX_TREE_MODE'] == 'node' else PIPE,
               stdout=PIPE, stderr=stderr) as child:
        try:
            yield child
        finally:
            if child.poll() is None:
                child.kill()
            child.wait(timeout=15)


class Run:
    def __init__(self, exe, folder, owner, seed, steps, seconds, age=0):
        self.age = age
        self.exe = exe
        self.owner = owner
        self.seed = seed
        self.steps = steps
        self.seconds = seconds
        self.random = Random(seed)
        self.serial = self.epoch = self.trace = self.receipts = 0
        self.history = []
        self.values = ['one', 'two', 'three', 'four']
        self.clients = {}
        self.cursors = {}
        self.counts = Counter()
        self.samples = []
        self.started = monotonic()
        keys, data = folder / 'keys', folder / 'data'
        if not age and os.name != 'nt':
            for directory in (keys, data):
                directory.mkdir(mode=0o700)
        journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
        if not age:
            run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
                check=True, timeout=30)
        self.env = dict(system_env(), **journal, LMX_TREE_MODE='node', LMX_WWM_TREE='1',
                        LMX_WWM_LOCAL='1', LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=TOKENS['root'],
                        LMX_WWM_PEERS=','.join(f'{k}={TOKENS[k]}' for k in ACTORS),
                        LMX_WWM_ROLES='alice=edit,bob=edit,agent=edit,agent2=read')

    def sample(self, phase):
        elapsed = monotonic() - self.started
        rss = rss_kib(self.child.pid)
        if self.seconds and rss is None:
            raise RuntimeError('RSS unavailable. Install psutil for --seconds on this platform.')
        self.samples.append((elapsed, self.epoch, rss, self.receipts))
        print(f't={elapsed:.1f}s {phase} epoch={self.epoch} rev={self.age + len(self.history)} '
              f'rss_KiB={rss} requests={self.serial} durable_ops={self.receipts}', flush=True)
        return rss

    def start(self):
        self.owner.close()
        self.oom = oom_kills()
        self.log = self.owner.enter_context(TemporaryFile())
        self.child = self.owner.enter_context(process(self.exe, self.env, self.log))
        self.epoch += 1
        try:
            return int(line(self.child))
        except Exception:
            self.health('startup')
            raise

    def health(self, request):
        status = self.child.poll()
        if status is not None:
            self.log.seek(0)
            detail = self.log.read().decode(errors='replace')[-1000:]
            raise AssertionError(f'owner stopped during {request}, pid={self.child.pid} '
                                 f'exit={status} stderr={detail!r} '
                                 f'oom_kill_start={self.oom} oom_kill_end={oom_kills()}')

    def text(self):
        return '\n'.join(f'{label} :[]char "{value}"' for label, value in zip('abcd', self.values))

    def connect(self, stack):
        port = self.start()
        self.original = self.text()
        if self.age:
            self.path = '0'
            current = call(port, TOKENS['root'], 'aged', 'snapshot', path=self.path)
            same(current, self.text(), self.age)
        else:
            created = call(port, TOKENS['root'], 'initial', 'create', profile='lmx',
                           pageBytes=55, text=self.text())
            same(created, self.text(), 0)
            self.path = created['path']
        # The grant is in the document, not in the startup options. It must
        # survive every restart while both agents retain distinct permissions.
        grant = call(port, TOKENS['root'], 'grant', 'setRole', path=self.path,
                     subject='agent2', role='suggest')
        assert grant['ok'] and grant['mask'] == 9, grant
        self.receipts = 1 if self.age else 2
        self.wire = stack.enter_context(relay(port, seed=self.seed, random_faults=True))
        for who in ACTORS:
            mode = 'agent' if who in AGENTS else 'panel'
            settings = dict(system_env(), LMX_TREE_MODE=mode, LMX_WWM_LOCAL='1',
                            LMX_TREE_IP='127.0.0.1', LMX_TREE_PORT=str(self.wire.port),
                            LMX_TREE_TOKEN=TOKENS[who])
            self.clients[who] = stack.enter_context(process(client_exe(self.exe), settings))
        for who in EDITORS:
            opened = self.ask(who, 'open')
            same(opened, self.text(), self.age)
            self.cursors[who] = opened['cursor']
        self.verify()
        self.rights()
        self.started = monotonic()
        self.sample('ready')
        sizes = {who: rss_kib(proc.pid) for who, proc in self.clients.items()}
        print(f'client RSS_KiB={sizes} owner oom_kill_start={self.oom}', flush=True)
        if client_exe(self.exe) != self.exe and sys.platform.startswith('linux'):
            assert max(sizes.values()) <= 64 * 1024, ('client RSS exceeds 64 MiB', sizes)

    def ask(self, who, op, **fields):
        """Retain the exact input until the owner confirms it, even across a restart."""
        self.serial += 1
        key = f'Wsoak_{self.serial:012d}'
        if who in self.cursors:
            fields['cursor'] = self.cursors[who]
        else:
            fields['path'] = self.path
        packet = json.dumps(dict(id=key, op=op, **fields), ensure_ascii=False).encode() + b'\n'
        client = self.clients[who]
        for attempt in range(16):
            client.stdin.write(packet)
            client.stdin.flush()
            result = json.loads(line(client))
            self.wire.check()
            if result['ok']:
                assert key not in self.wire.lost, (op, key)
                self.receipts += int(op in DURABLE)
                return result
            error = result.get('error')
            self.health((who, key, op, error))
            assert error in ('outcomeUnknown', 'offline'), (who, key, op, result)
            self.counts[error] += 1
            if self.wire.offline:
                assert key in self.wire.lost, (op, key)
                self.sample('lost-' + op)
                self.wire.target = self.start()
                self.wire.offline = False
                self.counts['restart'] += 1
                self.sample('reopened')
        raise AssertionError(('retry budget exhausted', who, key, op, result,
                              self.child.poll(), self.wire.stats))

    def rights(self):
        frame = self.ask('alice', 'presence', baseRevision=self.age+len(self.history), caret=0)
        masks = {row['name']: row['mask'] for row in frame['people']}
        assert masks == dict(alice=3, bob=3, agent=3, agent2=9), frame

    def verify(self):
        text, rev = self.text(), self.age+len(self.history)
        size = len(text.encode())
        for who in ACTORS:
            if who in EDITORS:
                presence = self.ask(who, 'presence', baseRevision=rev, caret=0)
                assert presence['revision'] == rev and presence['mask'] == 3, presence
            else:
                notice = self.ask(who, 'watch', since=max(0, rev-1))
                assert notice['revision'] == rev and notice['changed'] is bool(rev), notice
                if self.history:
                    assert notice['lastAuthor'] == self.history[-1][0], notice
            part = self.ask(who, 'fragment', beginByte=0, endByte=size)
            assert part['revision'] == rev and part['bytes'] == size, part
            assert part['text'] == text, (who, text, part)
        assert not self.wire.lost, tuple(self.wire.lost)

    def change(self, number, who, restart):
        index = self.random.randrange(4)
        new = f'{who}{number:04d}' + self.random.choice('xyаб') * self.random.randint(1, 14)
        patch = dict(baseRevision=self.age+number-1, text=new, **span(self.text(), self.values[index]))
        signer = who
        if who == 'agent2':
            offered = self.ask(who, 'propose', **patch)
            signer = self.random.choice(EDITORS)
            op = 'accept'
            params = dict(baseRevision=self.age+number-1, proposalId=offered['proposalId'])
        else:
            op = 'patch' if who in AGENTS else 'edit'
            params = patch
        # Guarantee all four network conditions even in the shortest smoke run.
        if number <= 4:
            self.wire.fail_next(('drop_request', 'delay', 'duplicate', 'drop_reply')[number-1], op)
        if restart:
            self.wire.fail_next('drop_and_pause', op)
        confirmed = self.wire.stats['same_receipt']
        result = self.ask(signer, op, **params)
        assert result['revision'] == self.age+number, (number, who, result)
        if restart:
            assert self.wire.stats['same_receipt'] > confirmed
        self.counts[op] += 1
        self.counts[who] += 1
        self.history.append((who, signer))
        self.values[index] = new
        self.verify()
        if restart:
            self.rights()
            print(f'PASS restart at edit={number}, same receipt, roles 3/3/3/9, all texts', flush=True)
        self.trace = crc32(json.dumps([number, who, signer, self.text()]).encode(), self.trace)

    def audit(self):
        # Every acknowledged operation must have exactly one signed revision.
        n = len(self.history)
        for skip in range(0, n+1, 100):
            page = self.ask('alice', 'revisions', skip=skip, limit=100)
            assert page['revision'] == self.age+n
            rows = page['revisions']
            assert len(rows) == min(100, self.age + n + 1 - skip), (skip, rows)
            for i, row in enumerate(rows):
                rev = n - skip - i
                assert row['revision'] == self.age + rev, row
                if rev > 0:
                    assert (row['author'], row['editor']) == self.history[rev-1], row
                elif self.age + rev:
                    assert row['author'] == row['editor'] == 'agent', row
        if self.age:
            first = self.ask('agent', 'version', revision=0)
            assert first['text'] == self.original, first
            print(f'PASS same document aged={self.age} through {self.age+n}, revision 0 intact', flush=True)

    def soak_tail(self, quiet):
        # Keep the last owner alive. Reads and heartbeats continue after writes
        # stop so legitimate growth of the edit journal is measured separately.
        end = monotonic() + quiet
        interval = min(5, quiet / 6)
        first, last = [s for s in self.samples if s[1] == self.epoch][0], self.samples[-1]
        print(f'Final owner before read-only interval: elapsed_s={last[0]-first[0]:.1f} '
              f'growth_KiB={last[2]-first[2]} additional_receipts={last[3]-first[3]}',
              flush=True)
        self.sample('read-only')
        readings = []
        while monotonic() < end:
            sleep(max(0, min(interval, end - monotonic())))
            self.verify()
            readings.append(self.sample('read-only'))
        growth = readings[-1] - readings[0]
        print(f'RSS read-only samples={len(readings)} growth_KiB={growth} '
              f'peak_KiB={max(readings)} tolerance_KiB=1024', flush=True)
        assert growth <= 1024, ('read-only RSS increase', readings)

    def play(self):
        steps = self.steps
        # No restart in the final quarter. RSS samples from different processes
        # are reported as separate epochs, never as one continuous memory curve.
        stops = self.random.sample(range(5, steps * 3 // 4 + 1), min(6, 1 + steps // 300))
        print(f'owner restarts at edits {sorted(stops)}', flush=True)
        quiet = min(90, self.seconds * .1)
        pace = (self.seconds - quiet) / steps
        for number in range(1, steps + 1):
            if number % 4 == 1:
                group = self.random.sample(ACTORS, 4)
            if pace:
                sleep(max(0, self.started + pace * (number-1) - monotonic()))
            self.change(number, group[(number-1) % 4], number in stops)
            if number % 100 == 0 or monotonic() - self.started - self.samples[-1][0] >= 30:
                self.sample('active')
        self.audit()
        self.sample('audited')
        print('client final RSS_KiB', {who: rss_kib(proc.pid) for who, proc in self.clients.items()},
              flush=True)
        if self.seconds:
            sleep(max(0, self.started + self.seconds - quiet - monotonic()))
            self.soak_tail(quiet)
        assert self.counts['restart'] == len(stops)
        assert self.receipts == 4 - bool(self.age) + steps + self.counts['agent2']
        assert self.wire.stats['duplicate_write'] and self.wire.stats['same_receipt']
        assert not self.wire.lost and not self.wire.forced
        print(f'PASS seed={self.seed} edits={steps} trace={self.trace:08x} '
              f'seconds={monotonic()-self.started:.1f}', dict(self.counts), dict(self.wire.stats),
              flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tree', type=Path)
    cli.add_argument('--aged', type=Path, help='disposable copy of the T2 100000-edit journal, modified in place')
    cli.add_argument('--age', type=int, default=100000, help='number of T2 revisions, even')
    cli.add_argument('--seed', type=int, default=35)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument('--steps', type=int)
    mode.add_argument('--seconds', type=int)
    args = cli.parse_args()
    if not __debug__:
        cli.error('enable assertions')
    if args.seconds is not None and args.seconds < 10:
        cli.error('use at least 10 seconds')
    seconds = args.seconds or 0
    steps = args.steps if args.steps is not None else (min(2400, max(8, seconds)) if seconds else 1000)
    if not 8 <= steps <= 100000:
        cli.error('use 8 to 100000 edits')
    print(f'C1 seed={args.seed} steps={steps} minimum seconds={seconds}', flush=True)
    fixture = nullcontext(args.aged.resolve()) if args.aged else TemporaryDirectory()
    with fixture as folder, ExitStack() as stack:
        owner = stack.enter_context(ExitStack())
        test = Run(args.tree.resolve(), Path(folder), owner, args.seed, steps, seconds, args.age if args.aged else 0)
        test.connect(stack)
        test.play()


if __name__ == '__main__':
    main()
