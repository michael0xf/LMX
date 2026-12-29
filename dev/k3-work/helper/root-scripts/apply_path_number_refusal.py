#!/usr/bin/env python3
# apply_path_number_refusal.py TREE (helper, 28 December 2026; opus: "01b `Tree\(1 + 2)\value`: refused before the writing begins, where the TYPE of the step
# is known: a number is no pointer; the words: «a computation in a path must yield a pointer when its result continues navigation» (LMX_grammar :1140)").
# The text writer of a path (state_slot_text_to_int\path) writes only the path that goes on from a computed step (node of onward); before it asked the TYPE of
# the step, so a number step (`(1 + 2)`) was walked and written at length without an end (the gdb stacks of 27 December: the writer's state/piece/cells cycle).
# The TYPE of the step is asked the way the TYPE form of the path asks it (the step's place, the group's inner cell, the stack of the state restored); a step
# whose TYPE is a number is refused in words before the writing begins. One place, found exactly once in TREE (else nothing is written).
import os
import shutil
import sys

TREE = sys.argv[1]
WALK = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'walk.lm2')
if not os.path.isfile(WALK):
    print('apply_path_number_refusal: no walk: ' + WALK, file=sys.stderr)
    sys.exit(2)

raw = open(WALK, 'rb').read().decode('utf-8')
parts = raw.split('\n')
last = parts.pop()
content, eol = [], []
for p in parts:
    if p.endswith('\r'):
        content.append(p[:-1])
        eol.append('\r\n')
    else:
        content.append(p)
        eol.append('\n')
if last != '':
    content.append(last)
    eol.append('')

ANCHOR = '                    return: Walk\\state_slot_text_to_int\\node(state onward text)'
NEW = r"""                    # a computed step whose TYPE is a number is no pointer: the path cannot go on from it (LMX_grammar :1140; helper, 28 December; refused before the writing)
                    checked_held :@WalkType Walk\state_to_ref_type\cell(state)
                    checked_place :@@ (cast: (@@) holder\storage) + computed_at
                    if: Printer\arena_place\field(state\arena checked_place) = Printer\field\group
                        checked_place := (cast: (@@) (cast: (@KernelLmx) checked_place@)\storage)
                    checked_outcome :int Walk\state_slot_out_to_int\type(state checked_place checked_held)
                    checked_type :@KernelLmx checked_held\type
                    state\top := state\top - 1U
                    if: checked_outcome != 0
                        return: checked_outcome
                    if: checked_type != 0 && Walk\arena_type_to_int\number(state\arena checked_type) != 0
                        return: Walk\state_rule_to_int\refuse(state "a computation in a path must yield a pointer when its result continues navigation (LMX_grammar :1140)")
                    return: Walk\state_slot_text_to_int\node(state onward text)"""

# experiments (28 December, the generation-1 refusal): PREF_VARIANT=e1 leaves the TYPE call out (a constant 0 instead); e2 leaves the pop of the stack out
VARIANT = os.environ.get('PREF_VARIANT', 'full')
if VARIANT == 'e1':
    before = NEW
    NEW = NEW.replace(r'checked_outcome :int Walk\state_slot_out_to_int\type(state checked_place checked_held)', 'checked_outcome :int 0')
    assert NEW != before, 'e1: the TYPE call is not found'
elif VARIANT == 'e2':
    before = NEW
    NEW = NEW.replace(r'                    state\top := state\top - 1U' + '\n', '')
    assert NEW != before, 'e2: the pop is not found'
hits =[i for i, t in enumerate(content) if t == ANCHOR]
if len(hits) != 1:
    print('apply_path_number_refusal: the anchor is found %d times (must be once)' % len(hits), file=sys.stderr)
    sys.exit(2)
i = hits[0]
ending = eol[i] or '\n'
new = NEW.split('\n')
content[i:i + 1] = new
eol[i:i + 1] = [ending] * len(new)

out = ''.join(c + e for c, e in zip(content, eol))
work = WALK + '.pathref.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, WALK)
print('apply_path_number_refusal: the computed step of a path whose TYPE is a number is refused before the writing (walk.lm2)')
