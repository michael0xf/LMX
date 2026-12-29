#!/usr/bin/env python3
# p1g_interp.py SRC DST (helper, 27 December 2026; opus: the interpreter after the compiler, the silent 0 of a parenthesized call first; one road for the
# expressions of the root). On the joined 228 interpreter with the root candidate p1d:
#   (a) a parenthesized call at the root (a group of one cell) gives the mark to the cell inside it, so that the call's answer is the exit value (the
#       silent 0 of `(Two\run())`: the call inside the group was no root cell, so its answer was never copied);
#   (b) the clear after a root statement keeps the value of every expression and clears only what gives none (declaration, if:, while:, return:, an
#       assignment such as `:=` or `+=`), as the book says (LMX_semantics 17.1 and the list of the assignments);
#   (c) a root's own statement that is an expression and no call (a ternary, a literal, a bare name, a sum) is computed once and its value is the answer,
#       in place of the refusal "a statement of this form is not interpreted yet".
# Each anchor occurs exactly once; line endings are kept.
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


# (a) the mark goes to the cell inside a parenthesized call at the root
MARK_OLD = r"""                        state\root_statement := cells + at
"""
MARK_NEW = r"""                        state\root_statement := cells + at
                        # a parenthesized call or path at the root (a group of one frame whose name is a path or a word): its answer is the exit value, so the mark
                        # goes to the frame inside it; a definition of a Structure with one cell is no such group (helper, 27 December: the mark of every one-cell
                        # group broke the tool's own root, exit 70)
                        if: Printer\arena_place\field(state\arena cells + at) = Printer\field\group && length((cast: (@KernelLmx) (cells + at)@)) = 1U
                            paren_inner :@@ (cast: (@@) (cast: (@KernelLmx) (cells + at)@)\storage)
                            paren_name :@KernelLmx Names\arena_slot\lookup(state\arena paren_inner)
                            if: Printer\arena_place\field(state\arena paren_inner) = Printer\field\frame && paren_name != 0 && length(paren_name) > 0U && (((cast: (@char) paren_name\storage))[0] = '\\' || (((cast: (@char) paren_name\storage))[0] >= 'a' && ((cast: (@char) paren_name\storage))[0] <= 'z') || (((cast: (@char) paren_name\storage))[0] >= 'A' && ((cast: (@char) paren_name\storage))[0] <= 'Z'))
                                state\root_statement := paren_inner
"""
replace_block(MARK_OLD, MARK_NEW)

# (b) the clear after the root's own statement: keep the value of an expression; clear what gives none
AFTER_OLD = r"""                        if: what != Builder\cells\call && (what != Builder\cells\operation || Printer\arena_name_word\equals(state\arena Names\arena_slot\lookup(state\arena cells + at) "\\") = 0)
                            Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
"""
AFTER_NEW = r"""                        # what gives no value: a declaration, `if:`, `while:`, `return:`, and an assignment (`:=`, `+=` and the rest; `x++` and `++x` give their value)
                        gives_none :int (cast: (int) (what = Builder\cells\declaration || what = Builder\cells\word_if || what = Builder\cells\word_while || what = Builder\cells\word_return))
                        assign_word :@KernelLmx Names\arena_slot\lookup(state\arena cells + at)
                        if: what = Builder\cells\operation && assign_word != 0 && length(assign_word) > 1U && ((cast: (@char) assign_word\storage))[length(assign_word) - 1U] = '=' && Printer\arena_name_word\equals(state\arena assign_word "==") = 0 && Printer\arena_name_word\equals(state\arena assign_word "!=") = 0 && Printer\arena_name_word\equals(state\arena assign_word "<=") = 0 && Printer\arena_name_word\equals(state\arena assign_word ">=") = 0
                            gives_none := 1
                        if: gives_none != 0
                            Memory\destination_value_count\fill(state\result 0 sizeof(StaticValue))
"""
replace_block(AFTER_OLD, AFTER_NEW)

# (c) the root's own expression that is no call: computed, its value is the answer
REFUSE_OLD = r"""                return: Interpreter\state_rule_to_int\refuse(state "a statement of this form is not interpreted yet")
"""
REFUSE_NEW = r"""                # the root's own expression that is no call (a ternary, a literal, a bare name, a sum; helper, 27 December; one road): its value is the answer, and the
                # answer of the root (the exit value, LMX_semantics 17.1); a value without a route to int is judged where the exit value is converted
                if: slot = state\root_statement && state\root_statement != 0 && state\frame != 0 && state\frame\rooted != 0
                    expression_flow :int Interpreter\state_slot_to_int\computed(state slot)
                    if: expression_flow != Interpreter\flows\next
                        return: expression_flow
                    Memory\destination_source_count\copy(state\result state\answer sizeof(StaticValue))
                    return: Interpreter\flows\next
                return: Interpreter\state_rule_to_int\refuse(state "a statement of this form is not interpreted yet")
"""
replace_block(REFUSE_OLD, REFUSE_NEW)

out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
