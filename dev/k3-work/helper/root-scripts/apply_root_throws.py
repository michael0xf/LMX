#!/usr/bin/env python3
# apply_root_throws.py TREE (helper, 28 December 2026; opus, 228: "the last root call of a method with throws: is written without return: the route question
# of the value finds no route into int for a call with failures, so wants_return is cancelled and the fallback return: 0 is not written either").
# Runs AFTER apply_root_exit.py (it changes the route line that p1h of that script puts into expression): for a call whose method declares its result in its
# group (`return:` at the group's level, state_group_to_ref_lmx\result), the question is answered by that declared TYPE: int is the TYPE of the call, no question
# is asked (the TYPE that the value's own question gives is not int for a call with failures). Any other declared TYPE keeps the question as it was (a double
# routes to no int, so the root returns 0 by its fallback). One line of walk.lm2 is replaced, found exactly once (else nothing is written).
import os
import shutil
import sys

TREE = sys.argv[1]
WALK = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'walk.lm2')
if not os.path.isfile(WALK):
    print('apply_root_throws: no walk: ' + WALK, file=sys.stderr)
    sys.exit(2)

ANCHOR = ('                if: wants_return != 0 && cell\\type != Types\\arena_to_ref_lmx\\integer(route_arena) '
          '&& Walk\\state_route_into_to_int\\routed_into(state Types\\arena_to_ref_lmx\\integer(route_arena) slot) = 0')

NEW = [
    '                # a call answers the question of the route by the TYPE its method declares (helper, 28 December; opus: for a call with failures the TYPE found by the',
    '                # question of the value is not int, and the route is refused): when the group of the callee declares a result that is int, no question is asked',
    '                route_done :int 0',
    '                if: wants_return != 0 && state\\callee != 0 && state\\callee\\parent != 0 && Walk\\state_group_to_int\\declares_result(state Walk\\method_group_to_ref_lmx\\of(state state\\callee)) != 0',
    '                    declared_route :@KernelLmx Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state state\\callee))',
    '                    if: declared_route = Types\\arena_to_ref_lmx\\integer(route_arena)',
    '                        route_done := 1',
    '                if: wants_return != 0 && route_done = 0 && cell\\type != Types\\arena_to_ref_lmx\\integer(route_arena) && Walk\\state_route_into_to_int\\routed_into(state Types\\arena_to_ref_lmx\\integer(route_arena) slot) = 0',
]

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

hits = [i for i, t in enumerate(content) if t == ANCHOR]
if len(hits) != 1:
    print('apply_root_throws: the route line is found %d times (must be once)' % len(hits), file=sys.stderr)
    sys.exit(2)
i = hits[0]
ending = eol[i] or '\n'
content[i:i + 1] = NEW
eol[i:i + 1] = [ending] * len(NEW)

out = ''.join(c + e for c, e in zip(content, eol))
work = WALK + '.throws.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, WALK)
print('apply_root_throws: the route question of a call answers by its declared int (walk.lm2, line %d)' % (i + 1))
