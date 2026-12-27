#!/usr/bin/env python3
# p1h_walk.py SRC DST (helper, 27 December 2026; opus: the route to int is asked where the TYPE of the root's last expression is known, as a declaration asks it;
# where there is no route, `return: ` is not written and the exit value is 0; a literal double, a text and a call giving a double all go by that one question).
# On the joined 228 walk (join227):
#   (a) the root's last cell gets the flag (`return: `) when it is an expression: a literal, a bare word, a parenthesized frame, an operation written as a
#       Structure named by its head, an operator frame (the sets are those of p1f: no assignment, no keyword, no declaration);
#   (b) the statement writer sends such a cell that is no frame, or an operator frame, through the expression writer, once, with its line break;
#   (c) the expression writer asks the route into the TYPE int of the expression (Walk\state_route_into_to_int\routed_into, the declaration's question): with no
#       route, the flag is dropped and the line is written as a statement (exit 0).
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


def insert_before(anchor_line, new_text):
    hits = [i for i, line in enumerate(content) if line == anchor_line]
    assert len(hits) == 1, (len(hits), anchor_line[:90])
    i = hits[0]
    ending = eol[i] or '\n'
    new = new_text.rstrip('\n').split('\n')
    content[i:i] = new
    eol[i:i] = [ending] * len(new)


def insert_between(first_line, second_line, new_text):
    pairs = [i for i in range(len(content) - 1) if content[i] == first_line and content[i + 1] == second_line]
    assert len(pairs) == 1, ('pair', len(pairs))
    at = pairs[0] + 1
    ending = eol[at] or '\n'
    new = new_text.rstrip('\n').split('\n')
    content[at:at] = new
    eol[at:at] = [ending] * len(new)


# (a) the flag for the last cell of the root that is an expression of another kind than a call or a path
SETTER_ANCHOR = r"""                    # `context: x :int 5` in a body declares a place of the body as `x :int 5` does: the word gives it the permission of dynamic writing (LMX_semantics 17.3.3). A"""
SETTER_NEW = r"""                    # the last cell of the root that is an expression of another kind than a call or a path (helper, 27 December; opus: one road): a literal, a bare word that is
                    # no keyword, a parenthesized frame, an operation written as a Structure named by its head, an operator frame; the route into int is asked where the
                    # TYPE is known (the expression writer)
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
                        # an operation is a Structure named by its operator (`c ? a : b` is one group of three fields, named `?`): the group's own name
                        # the conditional is the operation of usage 4 (the writer picks it by that usage: `use = 4` gives the conditional `c ? a : b`, LMX_grammar :779)
                        if: length(paren_held) = 3U && Operations\list_node_to_int\usage(state\ops (cast: (@KernelLmx) (inner + at)@)) = 4
                            state\ret_word := 1
                    if: root_code != 0 && at + 1U = length(body) && Printer\arena_place\field(arena inner + at) = Printer\field\frame
                        operator_word :@KernelLmx Names\arena_slot\lookup(arena inner + at)
                        if: operator_word != 0 && Walk\lmx_text_to_int\among(operator_word "? + - * / % == != < > <= >= && || ! & | ^ << >>") != 0
                            state\ret_word := 1
"""
insert_before(SETTER_ANCHOR, SETTER_NEW)

# (b) the statement writer: a cell that is no frame, or an operator frame, holding the flag goes through the expression writer, once
WRITER_FIRST = r"""                    return: Walk\state_slot_indent_text_to_int_piece_leave\written(state slot indent text)"""
WRITER_SECOND = r"""                if: field = Printer\field\atom"""
WRITER_NEW = r"""                # the last expression of the root when it is no frame, or an operator frame (helper, 27 December; opus: one road): the expression writer asks the route
                # into int and writes `return: ` and the expression, and the line break follows it here, as it does for a call of a C door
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
insert_between(WRITER_FIRST, WRITER_SECOND, WRITER_NEW)

# (c) the expression writer: the route from the TYPE of the expression into int (the declaration's question); without one, no `return: `
ROUTE_ANCHOR = r"""                if: wants_return != 0 && !(state\callee != 0 && state\callee\parent != 0 && Walk\state_group_to_int\declares_result(state Walk\method_group_to_ref_lmx\of(state state\callee)) = 0)"""
ROUTE_NEW = r"""                # the exit value of the root goes to a place of int: whether the route from this TYPE to int exists is asked as a declaration asks it (opus, 27 December);
                # where there is none, `return: ` is not written, the line stays a statement, and the exit value is 0 (the same question, not a rule of its own)
                route_arena :@KernelArena state\arena
                # a TYPE routes to itself in the table: when the expression's TYPE is int already, no question is asked (the conditional, an operation, gives its TYPE
                # by `type` above, while the question on its value found no value of the kind it looks for)
                if: wants_return != 0 && cell\type != Types\arena_to_ref_lmx\integer(route_arena) && Walk\state_route_into_to_int\routed_into(state Types\arena_to_ref_lmx\integer(route_arena) slot) = 0
                    wants_return := 0
                    # a literal or a bare word has no effect as a statement: nothing is written for it, and the root's own answer is its fallback `return: 0`
                    if: Printer\arena_place\field(route_arena slot) = Printer\field\literal || Printer\arena_place\field(route_arena slot) = Printer\field\atom
                        return: 0
"""
insert_before(ROUTE_ANCHOR, ROUTE_NEW)

out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
