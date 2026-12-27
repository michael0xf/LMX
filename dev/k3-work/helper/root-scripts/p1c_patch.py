#!/usr/bin/env python3
# p1c_patch.py SRC DST (helper, 27 December 2026; opus, the last step of item 1 for 228: "clear it AFTER each root statement that is not an expression").
# p1b clears the exit value before each statement of the root's own block and copies a call's own answer. But a statement that is an `if:`, a `while:`,
# a declaration or a store, once it is done, supplies no value, whatever a nested call wrote into state\result. So after such a statement of the root's
# own block the value is cleared again. The loop is state_structure_to_int\statements, which runs the block `code` with state\running_block := code; the
# root's own block is the one that is state\running_method. It edits SRC (the p1b candidate) into DST and keeps each line's ending; the old block must
# occur exactly once.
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


OLD = r"""                    if: flow != Interpreter\flows\next
                        return: flow
                    at := at + 1U
"""

NEW = r"""                    if: flow != Interpreter\flows\next
                        return: flow
                    # the exit value of a root is the value of its last statement that is an expression nobody took (LMX_semantics 17.1; docs/DECISIONS.md#root-exit-value):
                    # a statement of the root's own block that is not a call or a path (an `if:`, a `while:`, a declaration, a store) supplies none once it is done,
                    # whatever a nested call wrote into state\result (helper, 27 December; opus: clear it after each root statement that is not an expression)
                    if: state\frame != 0 && state\frame\rooted != 0 && code = state\running_method
                        after_what :int Builder\list_place_to_int\cell(state\list cells + at)
                        if: after_what != Builder\cells\call && (after_what != Builder\cells\operation || Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena cells + at) "\\") = 0)
                            Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
                    at := at + 1U
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
