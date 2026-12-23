#!/usr/bin/env python3
# walk_marks.py IN_C OUT_C (helper, 23 December 2026; a test tool for the rule-3 report, not the translator).
#
# Applied to the output of walk_exits2.py. The walk writers that write PARTS of their form into the text are marked where they
# write them (Fable, 23 December: the same word «taken», at the lines where the part goes into the text):
#   typed: writes no text of its own (it decides; door_inside, a slot writer, is already counted): no mark.
#   block (the declarations of a block, `label :head value`): the member cell (slot members+at), the name cell of the declaration
#          frame (storage[0] of its pair, when the member is a frame) and the head of the TYPE (the cell `above`), at the lines
#          where the label and the head are written. The value goes to expre and into_value_text, slot writers already counted.
#   named_path (the path of a call): writes the composite C name of the callee, one word, at one line; the cell of the call is
#          handed to it (slot; the other calls pass 0). Its atom children (the segments of the path) are written by that word:
#          one statement before the word, marking every atom child of the call's frame.
# Each mark is a call of ct_exit_key with rc 0 and the writer id of the function. ct_exit_key is declared before the first patched function.
import re
import sys

BLOCK = 'l_Walk_state_slot_indent_text_to_int_block_fbca0edb0d1c009a'
NAMED = 'l_Walk_state_slot_text_to_int_named_path_b0802a92fb16d363'

def writer_id(names, base):
    if base not in names:
        raise SystemExit('MARK NOT FOUND: the writer %s is not a counted writer (its C name changed); the count stops' % base)
    return names.index(base)

def patch(lines, base, inserts, wid):
    """inserts: list of (anchor line, [new lines before it]). Returns (lines, number of marks inserted, raw definition index)."""
    raw_def = None
    for i, line in enumerate(lines):
        if line.startswith('static int %s_raw(' % base) and not line.endswith(';'):
            raw_def = i
            break
    if raw_def is None:
        raise SystemExit('MARK NOT FOUND: the function %s is not in the counted C (its C name changed); the count stops' % base)
    start = raw_def + 1
    while lines[start].strip() != '{':
        start += 1
    end = start + 1
    while lines[end] != '}':
        end += 1
    body = lines[start:end + 1]
    marks = 0
    out_body = []
    for k, l in enumerate(body):
        for anchor, new in inserts:
            if l == anchor:
                out_body += [n.replace('@ID@', str(wid)) for n in new]
                marks += len(new)
        out_body.append(l)
    for anchor, new in inserts:
        found = [l for l in body if l == anchor].__len__()
        if found == 0:
            raise SystemExit('MARK NOT FOUND: the write %r is not in the function %s; the count stops (nothing was counted)'
                             % (anchor.strip()[:80], base))
        if found > 1:
            raise SystemExit('MARK NOT UNIQUE: the write %r occurs %d times in the function %s; the count stops'
                             % (anchor.strip()[:80], found, base))
    return lines[:start] + out_body + lines[end + 1:], marks, raw_def

def main(src_path, out_path):
    lines = open(src_path, encoding='utf-8', errors='replace').read().split('\n')
    table_at = None
    for i, line in enumerate(lines):
        if line.startswith('static const char * ct_writer_name['):
            table_at = i
            break
    if table_at is None:
        raise SystemExit('no ct_writer_name table: run walk_exits2 first')
    names = []
    for line in lines[table_at + 1:]:
        if line.strip() == '};':
            break
        m = re.match(r'\s*"(.*)",$', line)
        if m:
            names.append(m.group(1))
    block_inserts = [
        ('    l_LowerOut_text_lmx_to_int_add_121ed117202e96d0(text, label);', [
            '    ct_exit_key(0, members + at, 0, @ID@, 0, 0);',
            '    if (l_Printer_arena_place_field_3beeca4ea3bc28f8(arena, members + at) == 13) ct_exit_key(0, (void **) ((KernelLmx *) ((members + at)[0]))->storage, 0, @ID@, 0, 0);',
        ]),
        ('    l_LowerOut_text_lmx_to_int_add_121ed117202e96d0(text, head);', [
            '    ct_exit_key(0, above, 0, @ID@, 0, 0);',
        ]),
    ]
    named_inserts = [
        ('    int added = l_LowerOut_text_word_to_int_add_e8703680d23238af(text, c_name);', [
            '    if (slot != 0 && *slot != 0 && (((KernelLmx *) *slot)->length) > 0) { KernelLmx * ct_path = (KernelLmx *) *slot; size_t ct_k; for (ct_k = 0; ct_k < ct_path->length; ct_k++) if (l_Printer_arena_place_field_3beeca4ea3bc28f8(arena, ((void **) ct_path->storage) + ct_k) == 0) ct_exit_key(0, ((void **) ct_path->storage) + ct_k, 0, @ID@, 0, 0); }',
        ]),
    ]
    wb = writer_id(names, BLOCK)
    wn = writer_id(names, NAMED)
    lines, m_named, raw_named = patch(lines, NAMED, named_inserts, wn)
    lines, m_block, raw_block = patch(lines, BLOCK, block_inserts, wb)
    first = min(raw_named, raw_block)
    out = lines[:first] + ['static void ct_exit_key(WalkState * state, void ** key, int rc, int id, char * before, int by_node);'] + lines[first:]
    open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    sys.stderr.write('marks: named_path %d statement(s) (writer id %d); block %d (writer id %d)\n' % (m_named, wn, m_block, wb))

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: walk_marks.py IN_C OUT_C')
    main(sys.argv[1], sys.argv[2])
