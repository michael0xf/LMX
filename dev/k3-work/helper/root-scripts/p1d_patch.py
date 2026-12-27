#!/usr/bin/env python3
# p1d_patch.py SRC_INTERP SRC_LAYOUT DST_INTERP DST_LAYOUT (helper, 27 December 2026; opus, the simpler rule of item 1 for 228: "in the loop, where you know it").
# p1b and p1c walked all the root's cells for every statement (a root of a thousand lines cost a thousand times a thousand). This version has no walk.
# The statements loop of state_structure_to_int\statements decides in ONE place: before a statement of the root's own block (a rooted frame whose running
# block is the running method) the exit value is none and the statement's cell becomes the mark state\root_statement; the statement form copies a call's
# answer only when its cell is that mark; after the statement the exit value is cleared again unless the statement is a call or a path, and the mark is
# taken away. A block or an actual inside a statement is another cell, so it never has the mark. The mark is one field of the state (layout.lm2).
# Input: the 227 interpreter (the told patch on d52cb02c7) and the d52cb02c7 layout. Each old block must occur exactly once; line endings are kept.
import sys

SRC_I, SRC_L, DST_I, DST_L = sys.argv[1:5]


def edit(path_in, path_out, pairs):
    raw = open(path_in, 'rb').read().decode('utf-8')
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

    for old_text, new_text in pairs:
        replace_block(old_text, new_text)
    out = ''.join(c + e for c, e in zip(content, eol))
    open(path_out, 'wb').write(out.encode('utf-8'))
    print('written', path_out, 'lines', len(content))


# 1. the statements loop: before the statement, the mark and the clear
BEFORE_OLD = r"""                    what :int Builder\list_place_to_int\cell(state\list cells + at)
                    flow :int Interpreter\flows\next
"""
BEFORE_NEW = r"""                    what :int Builder\list_place_to_int\cell(state\list cells + at)
                    # the root's own statement (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value): before it runs, the exit value is none, and its cell is the mark
                    # that the statement form asks before it copies a call's answer; a block or an actual inside it is another cell and never has the mark
                    if: state\frame != 0 && state\frame\rooted != 0 && code = state\running_method
                        Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
                        state\root_statement := cells + at
                    flow :int Interpreter\flows\next
"""

# 2. the statements loop: after the statement, the clear unless it is a call or a path; the mark is taken away
AFTER_OLD = r"""                    if: flow != Interpreter\flows\next
                        return: flow
                    at := at + 1U
"""
AFTER_NEW = r"""                    if: flow != Interpreter\flows\next
                        return: flow
                    # after the root's own statement that is not a call or a path (an `if:`, a `while:`, a declaration, a store), the exit value is none again,
                    # whatever a nested call wrote into state\result; the mark goes
                    if: state\frame != 0 && state\frame\rooted != 0 && code = state\running_method
                        if: what != Builder\cells\call && (what != Builder\cells\operation || Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena cells + at) "\\") = 0)
                            Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
                        state\root_statement := 0
                    at := at + 1U
"""

# 3. the statement form: a call's answer is copied as the root's exit value only for the mark (the root's own statement)
COPY_OLD = r"""                if: (what = Builder\cells\call || (what = Builder\cells\operation && Printer\arena_name_word\equals(arena word "\\") != 0)) && state\frame != 0 && state\frame\rooted != 0
                    said :int called()
"""
COPY_NEW = r"""                # a call that is the root's own statement keeps its answer as the root's result (helper, 27 December: the mark, not a walk of the cells)
                if: (what = Builder\cells\call || (what = Builder\cells\operation && Printer\arena_name_word\equals(arena word "\\") != 0)) && state\root_statement != 0 && slot = state\root_statement
                    said :int called()
"""

edit(SRC_I, DST_I, [(BEFORE_OLD, BEFORE_NEW), (AFTER_OLD, AFTER_NEW), (COPY_OLD, COPY_NEW)])

# 4. the state: the mark, one field beside `supplied`
LAYOUT_OLD = r"""            supplied :@StaticValue
"""
LAYOUT_NEW = r"""            supplied :@StaticValue
            # the cell of the root's own statement that runs now (helper, 27 December; the mark that the statement form asks before it copies a call's answer as
            # the root's exit value); 0 when no root statement runs; set by the statements loop only
            root_statement :@@
"""
edit(SRC_L, DST_L, [(LAYOUT_OLD, LAYOUT_NEW)])
