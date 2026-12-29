#!/usr/bin/env python3
# p1_patch.py SRC DST (helper, 27 December 2026; opus, item 1 for 228: the value of a call inside a condition at the root becomes the exit code of the
# script). The rule `the last evaluated expression of a root gives the file its exit value` copied every call evaluated in the rooted frame, a call nested
# in a condition included. The candidate copies it only for a call that is a statement of the running block (a direct cell of state\running_block).
# It edits SRC (the interpreter with the conditional patch) into DST and keeps each line's ending; the old block must occur exactly once.
import sys

SRC, DST = sys.argv[1], sys.argv[2]
raw = open(SRC, 'rb').read().decode('utf-8')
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


def replace_block(old_text, new_text):
    old = old_text.rstrip('\n').split('\n')
    new = new_text.rstrip('\n').split('\n')
    n = len(old)
    hits = [i for i in range(len(content) - n + 1) if content[i:i + n] == old]
    assert len(hits) == 1, (len(hits), old[0][:90])
    i = hits[0]
    ending = eol[i] or '\n'
    content[i:i + n] = new
    eol[i:i + n] = [ending] * len(new)


OLD = """                # the last evaluated expression of a root gives the file its exit value (html/LMX_semantics 17.1): a call written there keeps its answer as the root's result
                if: (what = Builder\\cells\\call || (what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena word "\\\\") != 0)) && state\\frame != 0 && state\\frame\\rooted != 0
                    said :int called()
"""

NEW = """                # the last evaluated expression of a root gives the file its exit value (html/LMX_semantics 17.1): a call that is a statement of the root keeps its answer as the root's
                # result; a call nested in a condition or another expression does not (helper, 27 December: `if: Sum\\\\run(100) = 5050` gave its 5050 as the exit code)
                statement_of_root :int 0
                running_here :@KernelLmx state\\running_block
                if: running_here != 0 && running_here = state\\running_method
                    running_cells :@@ (cast: (@@) running_here\\storage)
                    running_at :size_t 0U
                    while: running_at < length(running_here)
                        if: running_cells + running_at = slot
                            statement_of_root := 1
                        running_at := running_at + 1U
                if: (what = Builder\\cells\\call || (what = Builder\\cells\\operation && Printer\\arena_name_word\\equals(arena word "\\\\") != 0)) && state\\frame != 0 && state\\frame\\rooted != 0 && statement_of_root != 0
                    said :int called()
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
