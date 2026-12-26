"""Repeatable model check against a real Mix HTTP owner. No server files are read."""
import argparse
from collections import Counter
from contextlib import ExitStack
from dataclasses import dataclass
import json
import os
from pathlib import Path
import random
from subprocess import run
from tempfile import TemporaryDirectory
from zlib import crc32

from check_collaboration import EDITORS, session, span
from test_keys import system_env


@dataclass(frozen=True)
class Change:
    line: int
    old: str
    new: str

    def inverse(self):
        return Change(self.line, self.new, self.old)


class Scenario:
    """The reference document contains three named strings, never pages or byte patches.

    Each edit replaces the complete value of one string. Changes on the same
    line conflict, others commute even when they change the byte count above it.
    Both editors and the agent may write to any line.
    """

    def __init__(self, server, seed):
        self.s = server
        self.rng = random.Random(seed)
        self.lines = ['startA', 'startB', 'startC']
        self.revision = 0
        self.done = {who: [] for who in EDITORS}
        self.undone = {who: [] for who in EDITORS}
        self.role = 'suggest'
        self.revoked = None
        self.pending = None
        self.draft = None
        self.counts = Counter()
        self.trace = []

    def text(self):
        a, b, c = self.lines
        return f'a :[]char "{a}{{note}}"\nb :[]char "{b}"\nc :[]char "{c}"'

    def publish(self, change, who=None):
        assert self.lines[change.line] == change.old
        self.lines[change.line] = change.new
        self.revision += 1
        if who:
            self.done[who].append(change)
            self.undone[who].clear()
        if self.pending and self.pending.line == change.line:
            self.stale = True

    def write(self, who, op, change, delayed=False):
        self.attempt = change
        patch = dict(baseRevision=self.revision - int(delayed), text=change.new,
                     **span(self.text(), change.old))
        if who in EDITORS:
            if delayed or self.revoked == who:
                error = 'staleRevision' if delayed else 'denied'
                self.s.editor(who, op, error=error, **patch)
                self.draft = who, change
                return error
            self.s.editor(who, op, **patch)
            self.publish(change, who)
            return 'edit'
        denied = self.role == 'read' or (op == 'patch' and self.role != 'edit')
        result = self.s.request('agent', op, path=self.s.path,
                                error='denied' if denied else None, **patch)
        if denied:
            return 'denied-' + op
        if op == 'patch':
            self.publish(change)
        else:
            self.pending = change
            self.proposal = result['proposalId']
            self.stale = False
        return op

    def decide(self, who, accept):
        op = 'accept' if accept else 'reject'
        params = dict(proposalId=self.proposal, baseRevision=self.revision)
        if accept and self.stale:
            self.s.editor(who, op, error='staleProposal', **params)
            return 'staleProposal'
        self.s.editor(who, op, **params)
        offer, self.pending = self.pending, None
        if accept:
            self.publish(offer, who)
        return op

    def reverse(self, who, redo):
        previous, following = self.done[who], self.undone[who]
        if redo:
            previous, following = following, previous
        op = 'redo' if redo else 'undo'
        params = dict(baseRevision=self.revision)
        if not previous:
            error = 'nothingToRedo' if redo else 'nothingToUndo'
            self.s.editor(who, op, error=error, **params)
            return error
        target = previous[-1]
        current = self.lines[target.line]
        if current != target.new:
            issue = self.s.editor(who, op, error='overlap', **params)
            assert issue['current'] == current, (target, current, issue)
            assert (issue['before'], issue['after']) == (target.old, target.new), issue
            return 'overlap'
        self.s.editor(who, op, **params)
        inverse = previous.pop().inverse()
        following.append(inverse)
        self.publish(inverse)
        return op

    def step(self, number):
        # Keep the refused text on the editor side until access returns.
        if self.revoked and self.draft:
            self.s.request('root', 'setRole', path=self.s.path, subject=self.revoked, role='edit')
            who, self.revoked = self.revoked, None
            return 'root', 'grant-' + who
        if self.draft:
            who, change = self.draft
            self.draft = None
            return who, 'retry-' + self.write(who, 'edit', change)
        choose = self.rng.choice
        who = choose(EDITORS)
        line = self.rng.randrange(3)
        value = f'v{number:04d}' + choose('xyаб') * self.rng.randint(1, 12)
        change = Change(line, self.lines[line], value)
        if self.revoked:
            return self.revoked, self.write(self.revoked, 'edit', change)
        n = self.rng.randrange(100)
        if n < 6:
            self.revoked = who
            self.s.request('root', 'setRole', path=self.s.path, subject=who, role='read')
            return 'root', 'revoke-' + who
        if n < 15:
            self.role = choose([x for x in ('read', 'suggest', 'edit') if x != self.role])
            self.s.request('root', 'setRole', path=self.s.path, subject='agent', role=self.role)
            if self.pending and self.role == 'read':
                self.stale = True
            return 'root', 'role-' + self.role
        if self.pending and (n < 52 or self.stale):
            return who, self.decide(who, self.rng.randrange(3) != 0)
        if n < 36 and not self.pending:
            return 'agent', self.write('agent', 'propose', change)
        if n < 49:
            return 'agent', self.write('agent', 'patch', change)
        if n < 69:
            return who, self.reverse(who, redo=n >= 62)
        if self.revision and n >= 95:
            return who, self.write(who, 'edit', change, delayed=True)
        return who, self.write(who, 'edit', change)

    def verify(self, expected):
        self.s.verify(expected, self.revision)
        # The agent can read the whole small model through the fragment API.
        size = len(expected.encode())
        actual = self.s.request('agent', 'fragment', path=self.s.path, beginByte=0, endByte=size)
        assert actual['text'] == expected and actual['revision'] == self.revision, actual
        assert actual['bytes'] == actual['endByte'] == size and actual['beginByte'] == 0, actual
        who = self.revoked or 'alice'
        frame = self.s.editor(who, 'presence', baseRevision=self.revision, caret=0)
        assert frame['mask'] == (1 if self.revoked else 3), frame
        if self.revoked:
            assert 'proposal' not in frame, frame
            other = 'bob' if who == 'alice' else 'alice'
            frame = self.s.editor(other, 'presence', baseRevision=self.revision, caret=0)
            assert frame['mask'] == 3, frame
        offer = frame.get('proposal')
        if self.pending:
            assert offer and offer['proposalId'] == self.proposal and offer['stale'] is self.stale, frame
            assert offer['before'] == self.pending.old and offer['after'] == self.pending.new, offer
            if not self.stale:
                assert all(offer[k] == v for k, v in span(expected, self.pending.old).items()), offer
        else:
            assert not offer, offer

    def checkpoint(self, reconnect):
        # Keep the clients, their local drafts, cursor ids and request sequence.
        # Only the owner process changes. No extra edit affects the random trace.
        saved = self.trace[-1]
        print(f'Restarting owner at step={len(self.trace)} revision={self.revision} '
              f'agent={self.role} revoked={self.revoked} pending={self.pending} draft={self.draft}',
              flush=True)
        self.s.port = reconnect().port
        self.verify(self.text())
        assert self.draft == saved[-1]
        for who in EDITORS:
            frame = self.s.editor(who, 'presence', baseRevision=self.revision, caret=0)
            assert frame['mask'] == (1 if who == self.revoked else 3), frame
            people = {row['name']: row['mask'] for row in frame['people']}
            assert people['agent'] == {'read': 1, 'suggest': 9, 'edit': 3}[self.role], frame
        print('PASS restarted owner, original cursor ids, roles, proposals and text', flush=True)

    def run(self, steps, reconnect=None):
        self.s.create(self.text(), page_bytes=49)
        for number in range(1, steps + 1):
            try:
                self.attempt = None
                actor, event = self.step(number)
                expected = self.text()
                self.verify(expected)
                self.counts[event] += 1
                self.trace.append((actor, event, self.attempt, self.role, self.revoked, self.revision,
                                   expected, self.pending, bool(self.pending and self.stale), self.draft))
                if number % 100 == 0:
                    print(f'step={number}/{steps} revision={self.revision}', flush=True)
                if reconnect and number == steps // 2:
                    self.checkpoint(reconnect)
            except Exception as problem:
                raise AssertionError(f'step={number} revision={self.revision} role={self.role} '
                                     f'pending={self.pending} draft={self.draft}') from problem
        # The short checksum is for display only. Replay compares every step.
        digest = crc32(json.dumps(self.trace, default=vars).encode())
        print(f'PASS {steps} steps, revision={self.revision} trace={digest:08x}',
              dict(sorted(self.counts.items())), flush=True)
        return self.trace


def main():
    if not __debug__:
        raise SystemExit('enable assertions')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tree', type=Path)
    cli.add_argument('--seed', type=int, default=751)
    cli.add_argument('--steps', type=int, default=360)
    cli.add_argument('--replay', action='store_true', help='repeat on a fresh owner and compare traces')
    cli.add_argument('--restart', action='store_true', help='restart the journaled owner halfway through')
    args = cli.parse_args()
    # Two snapshots and at most one operation receipt per step, plus setup.
    if not 1 <= args.steps <= 1200:
        cli.error('use 1 to 1200 steps to stay within one owner receipt ledger')
    if args.restart and args.steps < 2:
        cli.error('--restart needs at least two steps')
    print(f'R5 seed={args.seed} steps={args.steps} restart={args.restart}', flush=True)

    def once():
        tree = args.tree.resolve()
        roles = 'agent=suggest,alice=edit,bob=edit'
        if not args.restart:
            with session(tree, LMX_WWM_ROLES=roles) as s:
                return Scenario(s, args.seed).run(args.steps)
        with TemporaryDirectory() as temp, ExitStack() as owner:
            keys, data = Path(temp) / 'keys', Path(temp) / 'data'
            if os.name != 'nt':
                for directory in (keys, data):
                    directory.mkdir(mode=0o700)
            journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
            run([tree], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
                check=True, timeout=30)

            def connect():
                owner.close()
                return owner.enter_context(session(tree, LMX_WWM_ROLES=roles, **journal))

            return Scenario(connect(), args.seed).run(args.steps, connect)

    trace = once()
    if args.replay:
        assert once() == trace, 'replay divergence'
        print('PASS identical replay')


if __name__ == '__main__':
    main()
