#!/usr/bin/env python3
"""Plan 73 over 233D: a TYPE written as a path through `\\` (`p :@\\ReadList`) is read as the word.

The reader builds `@\\Later` as the Frame `@` over the Frame `\\` with the one step `Later`. The one reader of a
chain of `@` over a word (Builder arena_slot_depth_to_ref_lmx) takes such a path for its step.

usage: python3 apply.py <tree holding lmx-dev/kernel-3>
"""
import os
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
path = os.path.join(root, 'lmx-dev', 'kernel-3', 'kernel', 'builder.lm2')
with open(path, encoding='utf-8') as f:
    lines = f.read().split('\n')

start = [i for i, line in enumerate(lines) if line.strip() == 'arena_slot_depth_to_ref_lmx:']
assert len(start) == 1, 'the reader of a chain of @: %d places' % len(start)
test = 'if: label = 0 || Printer\\arena_name_word\\equals(arena label "@") = 0 || Printer\\arena_place\\field(arena at) != Printer\\field\\frame'
at = next(i for i in range(start[0], start[0] + 30) if lines[i].strip() == test)
pad = len(lines[at]) - len(lines[at].lstrip(' '))
body = '''# a path through `\\` of one step under the marks is its step (plan 73): `@\\Later` is `@Later`
if: depth@ != 0U && label != 0 && Printer\\arena_name_word\\equals(arena label "\\\\") != 0 && Printer\\arena_place\\field(arena at) = Printer\\field\\frame
    through :@KernelLmx (cast: (@KernelLmx) at@)
    if: length(through) = 1U
        at := (cast: (@@) through\\storage)
        if: Records\\value\\type_of((cast: (@byte) at@)) != Types\\arena_to_ref_lmx\\name(arena)
            return: 0
        return: Names\\arena_slot\\lookup(arena at)'''
lines[at:at] = [' ' * pad + line for line in body.split('\n')]
with open(path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('plan73: applied to %s' % path)
