# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over opus's join224 kernel, 1c7256c40). walk.lm2.
# `[]char: from := "ACGT"` (a string as the value of a member of a group under an Array-of-char head) was written to C as a bare text, `KernelLmx * from = "ACGT"`:
# compiled code answered 0 or did not build. A written text takes the road of a declaration now, which makes the Array with its own length (opus).
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                    if: length(opening_pair) = 2U && Printer\\arena_place\\field(arena (cast: (@@) opening_pair\\storage) + 1U) != Printer\\field\\square
                        return: Walk\\state_slot_indent_text_to_int\\block_declares(state slot indent text)
''', '''                    if: length(opening_pair) = 2U && Printer\\arena_place\\field(arena (cast: (@@) opening_pair\\storage) + 1U) != Printer\\field\\square && Walk\\state_cell_to_int_text\\written(state (cast: (@@) opening_pair\\storage) + 1U) = 0
                        return: Walk\\state_slot_indent_text_to_int\\block_declares(state slot indent text)
''')
lay('walk.lm2', '''                    if: Printer\\arena_place\\field(arena parts + 1U) != Printer\\field\\square
                        return: Walk\\state_form_to_int\\note(state "square" "The value of each named item of this square block must itself be a square block [...]; this value is not one.")
''', '''                    written_text :int Walk\\state_cell_to_int_text\\written(state parts + 1U)
                    if: written_text = 0 && Printer\\arena_place\\field(arena parts + 1U) != Printer\\field\\square
                        return: Walk\\state_form_to_int\\note(state "square" "The value of each named item of this square block must itself be a square block [...]; this value is not one.")
''')
lay('walk.lm2', '''                    state\\array_kind := kind
                    state\\array_name := declared
                    state\\array_square := parts + 1U
                    made :int Walk\\state_slot_indent_text_to_int\\array_local(state slot indent text)
''', '''                    state\\array_kind := kind
                    state\\array_name := declared
                    made :int 0
                    if: written_text != 0
                        # a written text is the value itself: the road of a declaration `name :[]char "..."`
                        made := Walk\\state_slot_indent_text_to_int\\array_local(state parts + 1U indent text)
                    else:
                        state\\array_square := parts + 1U
                        made := Walk\\state_slot_indent_text_to_int\\array_local(state slot indent text)
''')
# 1 where the cell is a written text `"..."` and the TYPE of the group's head is an Array of char
lay('walk.lm2', '''        state_pointer_value_to_int:
            state :@WalkState
''', '''        state_cell_to_int_text:
            state :@WalkState
            cell :@@
            return: int
            written:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena cell) != Printer\\field\\record && Printer\\arena_place\\field(arena cell) != Printer\\field\\literal
                    return: 0
                probe :@LowerText LowerOut\\to_ref_text\\new()
                if: probe = 0
                    return: 0
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                outcome :int Walk\\state_slot_text_to_int\\node(state cell probe)
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                text_is :int (cast: (int) (outcome = 0 && probe\\used >= 2U && ((cast: (@char) probe\\bytes))[0] = '"'))
                LowerOut\\text_to_int\\release(probe)
                return: text_is
        ---
        state_pointer_value_to_int:
            state :@WalkState
''')
print('char-group laid')
