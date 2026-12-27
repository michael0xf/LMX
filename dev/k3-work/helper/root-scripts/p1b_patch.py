#!/usr/bin/env python3
# p1b_patch.py SRC DST (helper, 27 December 2026; opus, LMX_semantics 17.1 and docs/DECISIONS.md#root-exit-value): the exit value of a root is the value of the
# last statement the root executed, where that statement is an expression whose value nobody took; a condition, an assignment, a declaration or a transfer
# supplies none, and then the exit value is 0. So: before each statement of the root's own block (a direct cell of the method that runs the root) the exit
# value is none; the statement's own answer is copied only when the statement is a call (or a path) of that block. Whatever runs inside an `if:` or a
# `while:` and in a method called on the way is forgotten by itself: those cells are not the root's own. It edits SRC (the 227 interpreter, told patch)
# into DST and keeps each line's ending; each old block must occur exactly once.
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


OLD_HEAD = r"""            statement:
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
"""

NEW_HEAD = r"""            statement:
                arena :@KernelArena state\arena
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                # the exit value of a root is decided by its own statements (LMX_semantics 17.1; helper, 27 December): this cell is one of the root's own, where the
                # running block is the method that runs the root; before it runs, the exit value is none. Cells inside an `if:` or a call are not the root's own
                root_own :int 0
                root_block :@KernelLmx state\running_block
                if: state\frame != 0 && state\frame\rooted != 0 && root_block != 0 && root_block = state\running_method
                    root_cells :@@ (cast: (@@) root_block\storage)
                    root_at :size_t 0U
                    while: root_at < length(root_block)
                        if: root_cells + root_at = slot
                            root_own := 1
                        root_at := root_at + 1U
                if: root_own != 0
                    Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
"""

OLD_COPY = r"""                if: (what = Builder\cells\call || (what = Builder\cells\operation && Printer\arena_name_word\equals(arena word "\\") != 0)) && state\frame != 0 && state\frame\rooted != 0
                    said :int called()
"""

NEW_COPY = r"""                if: (what = Builder\cells\call || (what = Builder\cells\operation && Printer\arena_name_word\equals(arena word "\\") != 0)) && state\frame != 0 && state\frame\rooted != 0 && root_own != 0
                    said :int called()
"""

replace_block(OLD_HEAD, NEW_HEAD)
replace_block(OLD_COPY, NEW_COPY)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
