#!/usr/bin/env python3
"""make_walk2b.py (helper, 22 December 2026): step 2b of WALK-ONE-QUESTION, the second taker in helper's order: `occurrence` (16.0
million repeats in a row, the count of the members of a holder that bear a name). It is cumulative with step 2a: its input is the
walk.lm2 of walk2a (which has the record taker state_asked_to_int\\disabled and the loop of before on the record).

Per member `here` of the holder, one record is filled (the member asked once): disabled, the name, and the kind in the condition on
the modifier are read from it. The inner members (the cells of a modifier's Structure) are filled one record each, only where the
loop reaches them; a member that is the holder's own cell reuses the record of `here`. The answers are the same: the same cells, the
same order, the same guards.

usage: make_walk2b.py WALK2A_WALK OUT_WALK
"""
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def replace_once(text, old, new, label):
    found = text.count(old)
    if found != 1:
        sys.exit('%s: expected one match, found %d: %r' % (label, found, old[:90]))
    return text.replace(old, new)


REPLACEMENTS = [
    (r'''                here :@@ cells + at
                if: Walk\state_slot_to_int\disabled(state here) != 0
                    at := at + 1U
                    continue
                named :@KernelLmx Names\arena_slot\lookup(arena here)
''', r'''                here :@@ cells + at
                here_asked :c.CellAsked sys.c\zero(c.CellAsked)
                Graph\cell_asked\fill(arena here @here_asked)
                if: Walk\state_asked_to_int\disabled(state @here_asked) != 0
                    at := at + 1U
                    continue
                named :@KernelLmx here_asked\name
'''),
    (r'''                if: named != 0 && Printer\arena_place\field(arena here) = Printer\field\frame && Modifiers\arena_name_to_int\modifier(arena named) != 0
''', r'''                if: named != 0 && here_asked\kind = Printer\field\frame && Modifiers\arena_name_to_int\modifier(arena named) != 0
'''),
    (r'''                while: inner_at < inner_length
                    cell :@@ here
                    if: modifier != 0
                        cell := (cast: (@@) owner\storage) + inner_at
                        owner_at := inner_at
                    called :@KernelLmx Names\arena_slot\lookup(arena cell)
''', r'''                while: inner_at < inner_length
                    cell :@@ here
                    cell_asked :c.CellAsked sys.c\zero(c.CellAsked)
                    cell_ref :@CellAsked @here_asked
                    if: modifier != 0
                        cell := (cast: (@@) owner\storage) + inner_at
                        owner_at := inner_at
                        Graph\cell_asked\fill(arena cell @cell_asked)
                        cell_ref := @cell_asked
                    called :@KernelLmx cell_ref\name
'''),
    (r'''                        if: frames = 2
                            kind :int Printer\arena_place\field(arena cell)
''', r'''                        if: frames = 2
                            kind :int cell_ref\kind
'''),
    (r'''                            if: Printer\arena_place\field(arena cell) = Printer\field\frame
''', r'''                            if: cell_ref\kind = Printer\field\frame
'''),
]


def main():
    source, out = sys.argv[1], sys.argv[2]
    walk = load(source)
    for index, (old, new) in enumerate(REPLACEMENTS, 1):
        walk = replace_once(walk, old, new, 'walk2b replacement %d' % index)
    with open(out, 'wb') as f:
        f.write(walk.encode('utf-8'))
    print('written: %s' % out)


if __name__ == '__main__':
    main()
