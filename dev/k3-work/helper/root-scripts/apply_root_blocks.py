#!/usr/bin/env python3
# apply_root_blocks.py TREE (helper, 28 December 2026; opus, 229: "the exit value in the root's last block"). Runs on the kernel of TREE as it stands on
# join228 (lmx-dev/kernel-3/kernel/walk.lm2 with the REWRITE edits, layout.lm2) once 228 is out; the anchors are checked, a second run finds none and exits 2.
#
# The rule (LMX_semantics 17.1, the rows of 229 in scripts.tsv): the exit value of the root is the value of its last cell when that cell is an expression;
# when the last cell is a block, the value is the value of the block's last cell, and the block writes its own `return:`.
#   - an `if:` that is the last cell of the root's body, or the `if:` before a last `else:`, passes the root's flag into its body (state\ret_block);
#   - an `else:` that is the last cell passes the flag into its body (the body is written by cells, which reads the flag at its entry);
#   - a loop (while, for, each, until) passes nothing down (rows: block_call_while 0);
#   - inside a body that holds the flag, the last cell is the flagged cell by the same rules as the root's last cell (one function, not a copy:
#     the rules are moved out of cells, unchanged, into the method state_last_ret_to_int\mark; the root's behaviour is the same);
#   - a fallback `return: 0` of the root stays at its end.
#
# The function is a Structure with one method, as the kernel writes them (state_slot_indent_text_to_int\cells is the same form): its call is
# Walk\state_last_ret_to_int\mark(...). A call is made from the root's loop and from the if/while body loop.
#
# Edits (each anchor is one line that must occur exactly once in its file, else nothing is written and the script exits 2):
#   L. layout.lm2: the flag ret_block of WalkState, beside ret_word and ret_done;
#   H. walk.lm2: the Structure state_last_ret_to_int with its method mark (the rules of the root's last cell, moved from cells, with `here` for the
#      root's flag and `count` for the body's length; it sets the flag word for an expression and returns the flag of a block);
#   C1. cells: the flag of the body is read at its entry (ret_inside), and the body holds it when it is the root's body or a flagged block (chain_here);
#   C2. cells: the rule block is replaced by one call of the method, and the flag of the block is set for the statement written next;
#   S.  statement_told: the block flag is kept and put back beside the root's flag (the second writing of a line that has failing calls);
#   I1. the if/while writer reads the flag of its own block (if_block_here) at its start;
#   I2. its body loop: the same call and flag as cells, for each body cell; the flag word is put away after each statement.

import os
import sys

TREE = sys.argv[1]
WALK = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'walk.lm2')
LAYOUT = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel', 'layout.lm2')
for p in (WALK, LAYOUT):
    if not os.path.isfile(p):
        print('apply_root_blocks: no file: ' + p, file=sys.stderr)
        sys.exit(2)


def load(path):
    raw = open(path, 'rb').read().decode('utf-8')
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
    return content, eol


def save(path, content, eol):
    out = ''.join(c + e for c, e in zip(content, eol))
    work = path + '.blocks.tmp'
    open(work, 'wb').write(out.encode('utf-8'))
    os.replace(work, path)


def find_once(content, line, label):
    hits = [i for i, c in enumerate(content) if c == line]
    if len(hits) != 1:
        print('apply_root_blocks: %s: the line is found %d times (must be once): %s' % (label, len(hits), line.strip()[:110]), file=sys.stderr)
        sys.exit(2)
    return hits[0]


def insert_after(content, eol, i, new_lines):
    ending = eol[i] or '\n'
    content[i + 1:i + 1] = new_lines
    eol[i + 1:i + 1] = [ending] * len(new_lines)


def insert_before(content, eol, i, new_lines):
    ending = eol[i] or '\n'
    content[i:i] = new_lines
    eol[i:i] = [ending] * len(new_lines)


# ---- L: layout.lm2
lay_c, lay_e = load(LAYOUT)
i = find_once(lay_c, '            ret_word :int, ret_done :int', 'layout ret_word')
lay_c[i] = '            ret_word :int, ret_done :int, ret_block :int'

# ---- walk.lm2
w_c, w_e = load(WALK)

# H: the rule block of cells, cut out and moved into the method (its lines dedented by eight, then indented by four for the method's body)
start_rule = None
for j, c in enumerate(w_c):
    if c == '                        last_name :@KernelLmx Names\\arena_slot\\lookup(arena inner + at)' and w_c[j - 1] == (
            '                    if: root_code != 0 && at + 1U = length(body) && Printer\\arena_place\\field(arena inner + at) = Printer\\field\\frame'):
        assert start_rule is None
        start_rule = j - 1
assert start_rule is not None, 'the first rule of the root is not found'
ends = [j for j, c in enumerate(w_c) if j > start_rule and c.startswith('                    # `context: x :int 5` in a body declares a place')]
assert len(ends) == 1, ends
end_rule = ends[0]
rule_lines = w_c[start_rule:end_rule]
assert len(rule_lines) == 41, len(rule_lines)
for l in rule_lines:
    assert l != '' and l.startswith(' ' * 20), repr(l[:40])
PREFIX = 'root_code != 0 && at + 1U = length(body) &&'
assert sum(l.count(PREFIX) for l in rule_lines) == 7
assert all('root_code' not in l.replace(PREFIX, '') for l in rule_lines)
moved = []
for l in rule_lines:
    # the rules were at twenty spaces in cells; the method's body is at sixteen: dedent by four, then the root's prefix becomes the flag of the body
    t = l[4:]
    t = t.replace(PREFIX, 'rules_here != 0 && at + 1U = count &&')
    assert 'body' not in t, t[:100]
    assert t != '' and t.startswith(' ' * 16), repr(t[:40])
    moved.append(t)

# one method says whether a head is a loop or a control word that gives no value (book, the table of control words: `for`, `each`, `while`, `until`
# give none; opus, 28 December, 229: the same question asked by every list in these rules). The two lists of the moved rules are replaced by its call.
OLD_RULE_1 = 'Walk\\lmx_text_to_int\\among(last_name "return if while else break continue until include end import os throws throw catch") = 0'
NEW_RULE_1 = 'Walk\\state_loop_head_to_int\\gives_none(last_name) = 0'
OLD_RULE_2 = 'Walk\\lmx_text_to_int\\among(bare_word "return if while else break continue until include end import os throws throw catch redo retry") = 0'
NEW_RULE_2 = 'Walk\\state_loop_head_to_int\\gives_none(bare_word) = 0'
joined_moved = '\n'.join(moved)
assert joined_moved.count(OLD_RULE_1) == 1, joined_moved.count(OLD_RULE_1)
assert joined_moved.count(OLD_RULE_2) == 1, joined_moved.count(OLD_RULE_2)
moved = [m.replace(OLD_RULE_1, NEW_RULE_1).replace(OLD_RULE_2, NEW_RULE_2) for m in moved]

HELPER = [
    '        state_loop_head_to_int:',
    '            name :@KernelLmx',
    '            return: int',
    '            # a head that is a loop or a control word gives no value: a loop that ends the root leaves the exit value to the fallback return: 0 (book, the table of control words; opus, 28 December, 229)',
    '            gives_none:',
    '                if: name = 0',
    '                    return: 0',
    '                if: Walk\\lmx_text_to_int\\among(name "return if while else break continue until include end import os throws throw catch redo retry for each") != 0',
    '                    return: 1',
    '                return: 0',
    '        ---',
    '        state_last_ret_to_int:',
    '            state :@WalkState',
    '            inner :@@',
    '            at :size_t',
    '            count :size_t',
    '            here :int',
    '            return: int',
    '            # the flags of the root\'s exit value for the cell at `at` of a body of `count` cells (helper, 28 December; opus, 229). A block that is the last cell of',
    '            # the body, or the `if:` before a last `else:`, is no value: it hands the root\'s flag to its own body as its return value (the body reads the flag at its',
    '            # entry); a last cell that is an expression of a kind the root writes as its value gets the flag word (state\\ret_word, consumed by expression). `here` is 1 where',
    '            # the body is the root\'s, or the body of a block that holds the root\'s flag. The rules below are those of the root\'s last cell, moved here unchanged.',
    '            mark:',
    '                arena :@KernelArena state\\arena',
    '                named_if :int (cast: (int) (Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + at) "if") != 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + at) "else") != 0))',
    '                block_flag :int 0',
    '                if: here != 0 && named_if != 0 && (at + 1U = count || (at + 2U = count && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inner + at + 1U) "else") != 0))',
    '                    block_flag := 1',
    '                rules_here :int (cast: (int) (here != 0 && named_if = 0))',
] + moved + [
    '                return: block_flag',
    '        ---',
]
i_helper = find_once(w_c, '        state_slot_indent_text_to_int:', 'helper anchor')
insert_before(w_c, w_e, i_helper, HELPER)

# C1: the body reads its flag at its entry, before any nested writing; chain_here is the flag of its own cells
i_look = find_once(w_c, '                # the code of the root answers a value: its last expression, or 0 where it ends with none', 'looking comment')
insert_before(w_c, w_e, i_look, [
    '                # the flag of a block that the root\'s last cell holds: the body of the block reads it here, before any nested writing (helper, 28 December; opus, 229)',
    '                ret_inside :int state\\ret_block',
    '                state\\ret_block := 0',
])
i_rc = find_once(w_c, '                root_code :int (cast: (int) (state\\r0 != 0 && body = state\\method && state\\method = state\\code_root))', 'root_code line')
insert_after(w_c, w_e, i_rc, [
    '                chain_here :int (cast: (int) (root_code != 0 || ret_inside != 0))',
])

# C2: the rule block of cells becomes one call; the flag of the cell is set just before its statement is written
i_rule_now = None
for j, c in enumerate(w_c):
    if c == rule_lines[0] and w_c[j + 1] == rule_lines[1]:
        assert i_rule_now is None
        i_rule_now = j
assert i_rule_now is not None
assert w_c[i_rule_now:i_rule_now + len(rule_lines)] == rule_lines
w_c[i_rule_now:i_rule_now + len(rule_lines)] = [
    '                    root_cell_block :int Walk\\state_last_ret_to_int\\mark(state inner at length(body) chain_here)',
]
eol_cut = w_e[i_rule_now]
w_e[i_rule_now:i_rule_now + len(rule_lines)] = [eol_cut]
i_out = find_once(w_c, '                    outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent text)', 'cells outcome')
insert_before(w_c, w_e, i_out, ['                    state\\ret_block := root_cell_block'])

# S: statement_told keeps and puts back the block flag with the root's flag
i_kept = find_once(w_c, '                kept_return :int state\\ret_word', 'kept_return')
insert_after(w_c, w_e, i_kept, ['                kept_block :int state\\ret_block'])
i_rest = find_once(w_c, '                state\\ret_word := kept_return', 'restore kept_return')
insert_after(w_c, w_e, i_rest, ['                state\\ret_block := kept_block'])

# I1 and I2: the if/while writer reads its flag at its start and runs its body cells as the cells do
i_if = find_once(w_c, '                if: said = Builder\\cells\\word_if || said = Builder\\cells\\word_while', 'if writer head')
insert_after(w_c, w_e, i_if, [
    '                    if_block_here :int state\\ret_block',
    '                    state\\ret_block := 0',
])
i_piece = find_once(w_c, '                        outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent + deeper text)', 'if body piece')
w_c[i_piece:i_piece + 1] = [
    '                        if_cell_block :int Walk\\state_last_ret_to_int\\mark(state inner at length(body) if_block_here)',
    '                        state\\ret_block := if_cell_block',
    '                        outcome :int Walk\\state_slot_indent_text_to_int_piece\\statement(state inner + at indent + deeper text)',
    '                        state\\ret_word := 0',
]
w_e[i_piece:i_piece + 1] = [w_e[i_piece], w_e[i_piece], w_e[i_piece], w_e[i_piece]]

# ---- checks before writing: the counts below are the ones the design requires
joined = '\n'.join(w_c)
assert joined.count('        state_last_ret_to_int:') == 1
assert joined.count('        state_loop_head_to_int:') == 1
assert joined.count('Walk\\state_loop_head_to_int\\gives_none(') == 2, joined.count('Walk\\state_loop_head_to_int\\gives_none(')
assert joined.count('Walk\\state_last_ret_to_int\\mark(') == 2, joined.count('Walk\\state_last_ret_to_int\\mark(')  # the root loop and the if/while body loop
assert joined.count('ret_inside :int state\\ret_block') == 1
assert joined.count('kept_block :int state\\ret_block') == 1
assert joined.count('state\\ret_block := kept_block') == 1
assert len(w_c) == len(w_e)
assert len(lay_c) == len(lay_e)

save(LAYOUT, lay_c, lay_e)
save(WALK, w_c, w_e)
print('apply_root_blocks: layout.lm2 (ret_block) and walk.lm2 (state_last_ret_to_int:mark, cells, statement_told, if/while writer) written')
