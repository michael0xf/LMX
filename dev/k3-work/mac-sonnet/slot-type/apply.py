# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over kernel 224, a705e6c4e). walk.lm2, interpreter.lm2.
# `type(S\x)` as a value reads the TYPE of the record that now stands in the slot (opus: LMX_semantics :2210; a raw view `@[]@` may have put another
# record there, from another method or Thread): the word before the record, at run. It was refused for a field that is no Array. Where a TYPE is needed to
# translate, the field's declared TYPE stands as before.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                if: given = 0 || Walk\\arena_type_to_int\\array(arena given) = 0 || Walk\\arena_type_to_int\\pointer(arena given) != 0
                    return: Walk\\state_form_to_int\\note(state "the TYPE of a value that is no Array, as a value" 0)
''', '''                if: given = 0 || ((Walk\\arena_type_to_int\\array(arena given) = 0 || Walk\\arena_type_to_int\\pointer(arena given) != 0) && Walk\\arena_slot_to_int\\stored(arena asked_slot) = 0)
                    return: Walk\\state_form_to_int\\note(state "the TYPE of a value that is no Array, as a value" 0)
''')
lay('walk.lm2', '''                    of_local :int Walk\\state_slot_text_to_int_type\\local_pointer(state operands text)
                    if: of_local != -1
                        return: of_local
                    read_type :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Records" "value" "type_of")
''', '''                    of_local :int Walk\\state_slot_text_to_int_type\\local_pointer(state operands text)
                    if: of_local != -1
                        return: of_local
                    # a field that is no Array: the record stands in the slot, its address is that of the field
                    of_field :int 0
                    if: Walk\\arena_slot_to_int\\stored(arena operands) != 0
                        if: Walk\\state_size_to_int\\grown(state 1U) != 0
                            return: Walk\\state_form_to_int\\note(state "depth" "Internal limit: the translator's table for depth has no room here (not a form of the language).")
                        at_field :@WalkType Walk\\state_to_ref_type\\cell(state)
                        field_callee :@KernelLmx state\\callee
                        typed :int Walk\\state_slot_out_to_int\\type(state operands at_field)
                        field_type :@KernelLmx at_field\\type
                        state\\top := state\\top - 1U
                        state\\callee := field_callee
                        if: typed = 0 && field_type != 0 && (Walk\\arena_type_to_int\\array(arena field_type) = 0 || Walk\\arena_type_to_int\\pointer(arena field_type) != 0)
                            of_field := 1
                    read_type :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Records" "value" "type_of")
''')
lay('walk.lm2', '''                    state\\callee := kept_to
                    described_written :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: described_written != 0
                        return: described_written
                    if: LowerOut\\text_word_to_int\\add(text "))") != 0
''', '''                    state\\callee := kept_to
                    if: of_field != 0 && LowerOut\\text_word_to_int\\add(text "@(") != 0
                        return: 2
                    described_written :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: described_written != 0
                        return: described_written
                    if: of_field != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    if: LowerOut\\text_word_to_int\\add(text "))") != 0
''')
# 1 where the cell is a path whose last step is a name: a field that stands in a record of its own
lay('walk.lm2', '''        state_pointer_value_to_int:
            state :@WalkState
''', '''        arena_slot_to_int_field:
            arena :@KernelArena
            slot :@@
            return: int
            stored:
                if: Walk\\arena_slot_to_int\\path(arena slot) = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "\\\\") = 0
                    return: 0
                steps :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(steps) < 2U
                    return: 0
                last :@@ (cast: (@@) steps\\storage) + (length(steps) - 1U)
                return: (cast: (int) (Printer\\arena_place\\field(arena last) = Printer\\field\\atom))
        ---
        state_pointer_value_to_int:
            state :@WalkState
''')
# the interpreter did not know the group head of a raw view, `@[]@: a := @x, b := @y`: where the Builder gives no TYPE, the pointer to an open Array of
# addresses is made here
lay('interpreter.lm2', '''                read :@KernelLmx Builder\\arena_head_status_to_ref_lmx\\classify(arena word @status 0 0 0)
                if: status != 0 || read = 0 || Interpreter\\state_type_to_int\\pointered(state read) = 0
''', '''                read :@KernelLmx Builder\\arena_head_status_to_ref_lmx\\classify(arena word @status 0 0 0)
                if: status = 0 && read = 0
                    # a composite head the Builder knows no TYPE for is a raw view: the pointer to an open Array of addresses
                    viewed :@KernelLmx Builder\\arena_element_count_to_ref_lmx\\array(arena Types\\arena_to_ref_lmx\\pointer(arena) 1U 0)
                    if: viewed != 0
                        read := Builder\\arena_type_count\\pointers(arena viewed 1U 0)
                if: status != 0 || read = 0 || Interpreter\\state_type_to_int\\pointered(state read) = 0
''')
s = open(os.path.join(sys.argv[1], 'walk.lm2'), encoding='utf-8', newline='').read()
s = s.replace('Walk\\arena_slot_to_int\\stored(', 'Walk\\arena_slot_to_int_field\\stored(')
open(os.path.join(sys.argv[1], 'walk.lm2'), 'w', encoding='utf-8', newline='').write(s)
print('slot-type laid')
