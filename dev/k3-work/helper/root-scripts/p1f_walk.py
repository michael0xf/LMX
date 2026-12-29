#!/usr/bin/env python3
# p1f_walk.py SRC DST (helper, 27 December 2026; opus: the exit value of the root is the value of its last expression, one road for an expression, not one
# branch per form; the compiler first: the parentheses and the ternary that were silently 0, then the literal and the name). The translator asked for the
# `return: ` of the root's last cell only for a frame (a call or a path). Now also for a parenthesized frame (a group of one frame), a literal and a bare name
# that is no keyword; and the statement writer writes such a cell through the expression writer, once, with its line break, as the door call does.
# It edits SRC (the joined 228 walk, tools/lmx_dev base join227) into DST and keeps each line's ending; each anchor occurs exactly once.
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


def insert_before(anchor_line, new_text):
    # the line that equals anchor_line exactly, once; the new lines go before it, with its line ending
    hits = [i for i, line in enumerate(content) if line == anchor_line]
    assert len(hits) == 1, (len(hits), anchor_line[:90])
    i = hits[0]
    ending = eol[i] or '\n'
    new = new_text.rstrip('\n').split('\n')
    content[i:i] = new
    eol[i:i] = [ending] * len(new)


# 1. the setter: the last cell of the root gets the flag when it is an expression of another kind than a frame
SETTER_ANCHOR = r"""                    # `context: x :int 5` in a body declares a place of the body as `x :int 5` does: the word gives it the permission of dynamic writing (LMX_semantics 17.3.3). A"""
SETTER_NEW = r"""                    # the last cell of the root that is an expression of another kind than a call or a path: a parenthesized frame, a literal, a bare word that is no keyword
                    # (helper, 27 December; opus: one road for an expression) takes the same `return: ` as a call does
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\literal
                        state\ret_word := 1
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\atom
                        bare_word :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                        if: bare_word != 0 && Walk\lmx_text_to_int\among(bare_word "return if while else break continue until include end import os throws throw catch redo retry") = 0
                            state\ret_word := 1
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\group
                        paren_held :@KernelLmx (cast: (@KernelLmx) (inner + at)@)
                        if: length(paren_held) = 1U && Printer\arena_place\field(arena (cast: (@@) paren_held\storage)) = Printer\field\frame
                            state\ret_word := 1
                    # an operation written as a Structure named by its head (a ternary, a sum): the head word is the operator
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\group && length((cast: (@KernelLmx) (inner + at)@)) >= 2U
                        op_head :@@ (cast: (@@) (cast: (@KernelLmx) (inner + at)@)\storage)
                        op_word :@KernelLmx Names\arena_slot\lookup(arena op_head)
                        if: op_word != 0 && Walk\lmx_text_to_int\among(op_word "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0
                            state\ret_word := 1
                    # an operator of an expression (a ternary `?`, a sum, a comparison, a logic operator): a frame of its own word, no assignment
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\frame
                        operator_word :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                        if: operator_word != 0 && Walk\lmx_text_to_int\among(operator_word "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0
                            state\ret_word := 1
"""
insert_before(SETTER_ANCHOR, SETTER_NEW)

# 2. the statement writer: a cell that is no frame and holds the flag goes through the expression writer, with its indent and its line break
WRITER_FIRST = r"""                    return: Walk\state_slot_indent_text_to_int_piece_leave\written(state slot indent text)"""
WRITER_SECOND = r"""                if: field = Printer\field\atom"""
WRITER_NEW = r"""                # a text at the root has no route to int, and a double has none either (the table refuses a declaration `n :int d` with d :double: probe_decl_double),
                # so the exit value is 0 (book 17.1; helper, 27 December)
                if: state\ret_word != 0 && (field = Printer\field\literal || field = Printer\field\atom) && name != 0 && length(name) >= 2U && ((cast: (@char) name\storage))[0] = '"'
                    LowerOut\text_count_to_int\spaces(text indent)
                    if: LowerOut\text_word_to_int\add(text "return: 0\n") != 0
                        return: 2
                    return: 0
                # a number with a point, a double (the same no route to int, probe_decl_double)
                if: state\ret_word != 0 && (field = Printer\field\literal || field = Printer\field\atom) && name != 0 && length(name) >= 2U && ((cast: (@char) name\storage))[0] >= '0' && ((cast: (@char) name\storage))[0] <= '9'
                    dotted_at :size_t 0U
                    dotted :int 0
                    while: dotted_at < length(name)
                        if: ((cast: (@char) name\storage))[dotted_at] = '.'
                            dotted := 1
                        dotted_at := dotted_at + 1U
                    if: dotted != 0
                        LowerOut\text_count_to_int\spaces(text indent)
                        if: LowerOut\text_word_to_int\add(text "return: 0\n") != 0
                            return: 2
                        return: 0
                # the last expression of the root when it is no frame, or an operator frame (helper, 27 December; opus: one road): the expression writer writes
                # `return: ` and the expression, and the line break follows it here, as it does for a call of a C door
                if: state\ret_word != 0 && (field != Printer\field\frame || (name != 0 && Walk\lmx_text_to_int\among(name "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0))
                    LowerOut\text_count_to_int\spaces(text indent)
                    state\statement_node := slot
                    rooted_value :int Walk\state_slot_indent_text_to_int\expression(state slot indent text)
                    state\statement_node := 0
                    if: rooted_value != 0
                        return: rooted_value
                    if: LowerOut\text_char_to_int\put(text '\n') != 0
                        return: 2
                    return: 0
"""
# the two lines must stand one after the other, once: the new block goes between them
pairs = [i for i in range(len(content) - 1) if content[i] == WRITER_FIRST and content[i + 1] == WRITER_SECOND]
assert len(pairs) == 1, ('writer pair', len(pairs))
at = pairs[0] + 1
ending = eol[at] or '\n'
new = WRITER_NEW.rstrip('\n').split('\n')
content[at:at] = new
eol[at:at] = [ending] * len(new)

out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
