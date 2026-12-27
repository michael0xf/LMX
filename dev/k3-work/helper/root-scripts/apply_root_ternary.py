#!/usr/bin/env python3
# apply_root_ternary.py TREE (helper, 27 December 2026; opus: a script of its own over a tree where apply_root_exit.py lies; the two places only).
# The conditional `c ? a : b` at the root is a frame whose operation has usage 4: framed writes it by that usage (`chosen`), and it has no name of its own, so the
# flag of the root's last expression (state\ret_word) was never set for it, and the line was written as a statement (exit 0 where 2 is the value of the
# chosen branch). Two places, each found exactly once in the walk of the tree (else the step stops and nothing is written):
#   (a) the cells loop: the last cell of the root that is a frame with usage 4 gets the flag, as the other expressions do;
#   (b) the statement writer: a frame of usage 4 holding the flag goes through the expression writer, as an operator frame does.
# The route into int of the conditional is the identity of its TYPE (cell\type = integer), which apply_root_exit.py already has.
import os
import shutil
import sys

TREE = sys.argv[1]
WALK = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'walk.lm2')
if not os.path.isfile(WALK):
    print('apply_root_ternary: no walk: ' + WALK, file=sys.stderr)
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


def insert_before_once(anchor_line, new_text):
    hits = [i for i, line in enumerate(content) if line == anchor_line]
    if len(hits) != 1:
        print('apply_root_ternary: the anchor is found %d times (must be once): %s' % (len(hits), anchor_line[:100]), file=sys.stderr)
        sys.exit(2)
    i = hits[0]
    ending = eol[i] or '\n'
    new = new_text.rstrip('\n').split('\n')
    content[i:i] = new
    eol[i:i] = [ending] * len(new)


def replace_line_once(old_line, new_line):
    hits = [i for i, line in enumerate(content) if line == old_line]
    if len(hits) != 1:
        print('apply_root_ternary: the line is found %d times (must be once): %s' % (len(hits), old_line[:100]), file=sys.stderr)
        sys.exit(2)
    content[hits[0]] = new_line


# (a) the flag for the conditional, before the anchor of the expression block (the same anchor apply_root_exit.py uses)
SETTER_ANCHOR = r"""                    # `context: x :int 5` in a body declares a place of the body as `x :int 5` does: the word gives it the permission of dynamic writing (LMX_semantics 17.3.3). A"""
SETTER_NEW = r"""                    # a frame whose operation has usage 4 is the conditional: framed writes it by that usage (`chosen`), not by its name (helper, 27 December)
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\frame && Operations\list_node_to_int\usage(state\ops (cast: (@KernelLmx) (inner + at)@)) = 4
                        state\ret_word := 1"""
insert_before_once(SETTER_ANCHOR, SETTER_NEW)

# (b) the writer condition of the statement form: a frame of usage 4 goes through the expression writer, as an operator frame does
WRITER_OLD = r"""                if: state\ret_word != 0 && (field != Printer\field\frame || (name != 0 && Walk\lmx_text_to_int\among(name "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0))"""
WRITER_NEW = r"""                if: state\ret_word != 0 && (field != Printer\field\frame || (name != 0 && Walk\lmx_text_to_int\among(name "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0) || Operations\list_node_to_int\usage(state\ops (cast: (@KernelLmx) slot@)) = 4)"""
replace_line_once(WRITER_OLD, WRITER_NEW)

out = ''.join(c + e for c, e in zip(content, eol))
work = WALK + '.ternary.tmp'
open(work, 'wb').write(out.encode('utf-8'))
shutil.move(work, WALK)
print('apply_root_ternary: the conditional gets the flag by its usage 4 (two places, each found once)')
