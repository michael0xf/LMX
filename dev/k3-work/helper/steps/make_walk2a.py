#!/usr/bin/env python3
"""make_walk2a.py (helper, 22 December 2026): step 2a of WALK-ONE-QUESTION (dev/k3-actors/fable/WALK-ONE-QUESTION-20261222.md,
section 4, step 2): the first taker, `disabled` (22.6 million repeats in a row by helper's count), takes the record of the cell
(CellAsked, filled by Graph\\cell_asked\\fill of step 1), and the loop of `before` (the one that asks every cell of a container)
fills the record once per cell instead of asking the cell again.

It is cumulative with step 1: its tree is BASE + walk1's layout.lm2, graph.lm2, printer.lm2 + this walk.lm2 (the step's
folder holds all four files, copied from walk1).

  walk.lm2  group state_asked_to_int (new, before state_slot_to_int): disabled takes the record: the kind and the name are
            read from it, the composite names are followed as before; it asks nothing of the cell
            state_slot_to_int\\disabled: now a wrapper: fills a record of the slot and calls state_asked_to_int\\disabled
            (the callers not yet changed keep their form and their answers)
            state_container_cell_size_to_int\\before: the loop fills one record per cell and asks the kind and the name from it

usage: make_walk2a.py PRISTINE_WALK OUT_WALK
  PRISTINE_WALK  walk.lm2 of BASE as git has it (LF)
  OUT_WALK       the file to write (LF)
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


GROUP = r'''    # the question of a cell that its record has answered (step 2a of WALK-ONE-QUESTION): the taker takes the record that
    # Graph\cell_asked\fill filled for the cell, and asks nothing of the cell; state_slot_to_int\disabled wraps it for the callers
    # that have no record yet
    state_asked_to_int:
        state :@WalkState
        asked :@CellAsked
        return: int
        # whether the cell of the record is disabled: by its kind, or by the first byte of its name (the `#` the translator skips)
        disabled:
            arena :@KernelArena state\arena
            field :int asked\kind
            if: field = Printer\field\disabled_group || field = Printer\field\disabled_square || field = Printer\field\disabled_mark
                return: 1
            name :@KernelLmx asked\name
            while: name != 0 && Printer\arena_name\composite(arena name) != 0
                name := Names\arena_slot\lookup(arena (cast: (@@) name\storage))
            if: name = 0 || length(name) = 0U
                return: 0
            return: (cast: (int) (((cast: (@char) name\storage))@ = '#'))
    ---
'''

OLD_DISABLED = r'''        disabled:
            arena :@KernelArena state\arena
            field :int Printer\arena_place\field(arena slot)
            if: field = Printer\field\disabled_group || field = Printer\field\disabled_square || field = Printer\field\disabled_mark
                return: 1
            name :@KernelLmx Names\arena_slot\lookup(arena slot)
            while: name != 0 && Printer\arena_name\composite(arena name) != 0
                name := Names\arena_slot\lookup(arena (cast: (@@) name\storage))
            if: name = 0 || length(name) = 0U
                return: 0
            return: (cast: (int) (((cast: (@char) name\storage))@ = '#'))
'''

NEW_DISABLED = r'''        disabled:
            arena :@KernelArena state\arena
            asked :c.CellAsked sys.c\zero(c.CellAsked)
            Graph\cell_asked\fill(arena slot @asked)
            return: Walk\state_asked_to_int\disabled(state @asked)
'''

OLD_LOOP_HEAD = r'''                here :@@ (slots + i)
                if: Walk\state_slot_to_int\disabled(state here) != 0
                    i := i + 1U
                    continue
                field :int Printer\arena_place\field(arena here)
'''

NEW_LOOP_HEAD = r'''                here :@@ (slots + i)
                asked :c.CellAsked sys.c\zero(c.CellAsked)
                Graph\cell_asked\fill(arena here @asked)
                if: Walk\state_asked_to_int\disabled(state @asked) != 0
                    i := i + 1U
                    continue
                field :int asked\kind
'''

OLD_WANT_NAME = r'''                        state\want_name := Names\arena_slot\lookup(arena here)
'''

NEW_WANT_NAME = r'''                        state\want_name := asked\name
'''


def main():
    pristine, out = sys.argv[1], sys.argv[2]
    walk = load(pristine)
    walk = replace_once(walk, '    state_slot_to_int:\n        state :@WalkState\n        slot :@@\n',
                        GROUP + '    state_slot_to_int:\n        state :@WalkState\n        slot :@@\n', 'walk: group')
    walk = replace_once(walk, OLD_DISABLED, NEW_DISABLED, 'walk: disabled wrapper')
    walk = replace_once(walk, OLD_LOOP_HEAD, NEW_LOOP_HEAD, 'walk: before loop head')
    walk = replace_once(walk, OLD_WANT_NAME, NEW_WANT_NAME, 'walk: want_name')
    with open(out, 'wb') as f:
        f.write(walk.encode('utf-8'))
    print('written: %s' % out)


if __name__ == '__main__':
    main()
