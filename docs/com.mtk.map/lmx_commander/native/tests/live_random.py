"""Seeded F4 exercise with two Commander terminals and a separate text client."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from random import Random
from time import monotonic

from live import BACK, F7, F8, REDO, UNDO, UP, view
from machine_console import Terminal
from check_collaboration import EDITORS, KEYS, same, session
from check_collaboration_agent import agent
from check_editor import DOWN, END, ESC, F2, press


def exercise(s, ask, terms, rng, rounds):
    values = list('123')
    revision = 0
    counts = Counter()
    roles = dict.fromkeys(EDITORS, 'edit')
    draft = proposal = None

    def text(tokens):
        return '\n'.join(f'{name} :int {value}' for name, value in zip('abc', tokens))

    def verify(action):
        counts[action] += 1
        step = sum(counts.values())
        expected = {}
        for name in terms:
            tokens = list(values)
            dirty = draft is not None and draft[0] == name
            if dirty:
                tokens[draft[1]] = draft[2]
            expected[name] = (text(tokens).splitlines(), dirty)

        def matches(name, frame):
            lines, dirty = expected[name]
            header = frame.partition('\n')[0]
            return (f'Rev {revision} ' in header and f'Role {roles[name]}' in header
                    and ('*' in header) == dirty
                    and frame.splitlines()[1:4] == lines
                    and ('Proposal agent' in frame) == (proposal is not None)
                    and (proposal is None or f'"{proposal}"' in frame)
                    and (action != 'blocked' or not dirty or 'Cannot edit' in frame)
                    and 'Offline' not in frame and 'Waiting for owner' not in frame)

        # Drain both terminals while either editor is catching up. A full
        # PTY can otherwise block one peer in the middle of a redraw.
        until = monotonic() + 30
        while True:
            screens = {name: term.frame() for name, term in terms.items()}
            if all(matches(name, frame) for name, frame in screens.items()):
                break
            if monotonic() > until:
                raise AssertionError((step, action, expected, revision, roles, draft, proposal, screens))
            for term in terms.values():
                term.read_output(.01)
        # The save request can still be queued behind a presence check when
        # the keyboard call returns. Compare the owner after both redraws.
        same(s.request('root', 'snapshot', path='0'), text(values), revision)

    def role(name, level):
        s.request('root', 'setRole', path='0', subject=name, role=level)
        if name in roles:
            roles[name] = level
        verify(f'{name}-{level}')

    def publish(action, row, replacement):
        nonlocal revision
        values[row] = replacement
        revision += 1
        verify(action)

    for cycle in range(rounds):
        # Shuffle independent sequences to exercise different interleavings
        # without making random choices depend on packet or redraw timing.
        actions = ['undo', 'read', 'accept', 'reject', 'direct']
        rng.shuffle(actions)
        for action in actions:
            name = rng.choice(EDITORS)
            term = terms[name]
            row = rng.randrange(len(values))
            old = values[row]
            new = rng.choice('123456789'.replace(old, ''))
            # Only the final digit of the selected line changes.
            prefix = ''.join(text(values).splitlines(keepends=True)[:row])
            begin = len(prefix.encode()) + len('a :int ')
            patch = dict(path='0', baseRevision=revision, beginByte=begin, endByte=begin + 1, text=new)
            if action in ('undo', 'read'):
                term.send(UP * 2 + DOWN * row + END + BACK + new)
                draft = name, row, new
                verify('type')
                if action == 'read':
                    role(name, 'read')
                    term.send(F2)
                    verify('blocked')
                    role(name, 'edit')
                term.send(F2)
                draft = None
                publish('save', row, new)
                if action == 'undo':
                    term.send(UNDO)
                    publish('undo', row, old)
                    term.send(REDO)
                    publish('redo', row, new)
            elif action == 'direct':
                role('agent', 'edit')
                ask('patch', **patch)
                publish('patch', row, new)
                role('agent', 'none')
                ask('patch', path='0', baseRevision=revision, beginByte=begin, endByte=begin + 1,
                    text=old, error='denied')
                verify('denied')
                role('agent', 'suggest')
            else:
                ask('propose', **patch)
                proposal = new
                verify('propose')
                proposal = None
                if action == 'accept':
                    term.send(F7)
                    publish('accept', row, new)
                else:
                    term.send(F8)
                    verify('reject')
        print(f'round {cycle + 1}, steps {sum(counts.values())}, revision {revision}', flush=True)
    print('PASS two Commander screens and owner after every step', dict(sorted(counts.items())))


def check(exe, tree, seed, rounds, terminal=Terminal):
    print(f'seed={seed} rounds={rounds}', flush=True)
    with session(tree, LMX_WWM_ROLES='alice=edit,bob=edit,agent=suggest') as s:
        s.request('root', 'create', profile='lmx', text='a :int 1\nb :int 2\nc :int 3', pageBytes=12)
        with view(exe, tree, s.port, KEYS['alice'], terminal) as a, view(exe, tree, s.port, KEYS['bob'], terminal) as b:
            with agent(tree, s) as ask:
                exercise(s, ask, dict(alice=a, bob=b), Random(seed), rounds)
            for term in (a, b):
                press(term, ESC, 'F4 Edit document')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('commander', type=Path)
    parser.add_argument('tree', type=Path)
    parser.add_argument('--seed', type=int, default=221)
    parser.add_argument('--rounds', type=int, default=12)
    args = parser.parse_args()
    if not __debug__ or args.rounds < 1:
        parser.error('enable assertions and use a positive number of rounds')
    check(args.commander.resolve(), args.tree.resolve(), args.seed, args.rounds)
