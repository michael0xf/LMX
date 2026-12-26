# 6-literal-field.py (225, block 6, apart from the five): the question «is this cell a literal of the program» is asked of the KIND of the cell (Printer\field\literal), in one place for all who ask.
# (1) state_cell_to_int_text\written (mac-sonnet, 224 char-group): a written text is the record's literal field; the C of the cell is no longer written and read for a quote, and its spelling is not read.
# (2) state_slot_literal_to_int\actual (the literal route of a call and of a throw): the same question is put to the place (1), once. The written identifier of sys.name is a name, and it needs no question.
# Proven on 34ffc4039 + the five225 blocks: the judge char_group_text PASS, signature_literal, signature_inline, signature_aliases PASS, throw_caught 1, throw_read 0, strings_* as expected (both roads).
# Usage: python 6-literal-field.py PATH/TO/a/folder/that/holds/walk.lm2
import os, sys

H_OLD = r'''                probe :@LowerText LowerOut\to_ref_text\new()
                if: probe = 0
                    return: 0
                kept_callee :@KernelLmx state\callee
                kept_wanted :@KernelLmx state\wanted
                outcome :int Walk\state_slot_text_to_int\node(state cell probe)
                state\callee := kept_callee
                state\wanted := kept_wanted
                text_is :int (cast: (int) (outcome = 0 && probe\used >= 2U && ((cast: (@char) probe\bytes))[0] = '"'))
                LowerOut\text_to_int\release(probe)
                return: text_is
'''
H_NEW = r'''                return: (cast: (int) (Printer\arena_place\field(arena cell) = Printer\field\literal))
'''

M_OLD = r'''                    probe :@LowerText LowerOut\to_ref_text\new()
                    if: probe = 0
                        return: 2
                    probed :int Walk\state_slot_text_to_int\node(state slot probe)
                    quoted :int (cast: (int) (probed = 0 && probe\used >= 2U && ((cast: (@char) probe\bytes))[0] = '"'))
                    LowerOut\text_to_int\release(probe)
                    if: probed != 0
                        return: probed
                    if: quoted = 0
                        return: -1
'''
M_NEW = r'''                    # the question is put to the record, in the one place of the written text (state_cell_to_int_text\written); the written identifier of sys.name is a name, and it is a written text here
                    quoted :int 0
                    if: sys_given != 0
                        quoted := 1
                    else:
                        quoted := Walk\state_cell_to_int_text\written(state slot)
                    if: quoted = 0
                        return: -1
'''

path = os.path.join(sys.argv[1], 'walk.lm2')
text = open(path, encoding='utf-8', newline='').read()
if H_NEW in text and M_NEW in text:
    print('already applied; nothing changed')
    sys.exit(0)
for name, old, new in (('his place', H_OLD, H_NEW), ('actual route', M_OLD, M_NEW)):
    count = text.count(old)
    assert count == 1, f'{name}: old text occurs {count} times, expected 1'
    text = text.replace(old, new)
open(path, 'w', encoding='utf-8', newline='').write(text)
print('applied 2 of 2 blocks to ' + sys.argv[1])
