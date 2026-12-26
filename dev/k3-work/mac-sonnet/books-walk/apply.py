# apply.py KERNELFOLDER, over 219 (7c4fa9e4ae) after ../books-bc, ../const, ../const-body, ../books-throws. NOT PROVEN yet. walk.lm2 only.
# 1. `length(A\B)` of a Structure reached by a path wrote the NAME OF A FUNCTION into C and read its length (232): it takes the Structure's record in
#    the graph, as `@(A\B)` does. (By LMX_grammar :745 `@A\B` is `(@A)\B`, the same Structure.)
# 2. `type(p)` of a pointer place to an Array (books/s2177/01b.lm2: `@[]int` and `[]int` were equal): a place of the graph tells it by its declaration;
#    a local has no description of the pointer at run time and is refused «not written», as before 219.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                    wrap :int (cast: (int) (frame_operand = 0 && Walk\\state_slot_to_int\\strength(state operands) < 150))
                    if: wrap != 0 && LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    outcome :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: outcome != 0
                        return: outcome
''', '''                    wrap :int (cast: (int) (frame_operand = 0 && Walk\\state_slot_to_int\\strength(state operands) < 150))
                    if: wrap != 0 && LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    # a path that names a Structure is its record in the graph, as `@` of it is written; the word of its last step names no C
                    named_record :@KernelLmx 0
                    if: frame_operand != 0 && Walk\\lmx_text_to_int\\among(name "length") != 0 && Walk\\arena_slot_to_int\\path(arena operands) != 0
                        named_record := Walk\\state_data_to_ref_lmx\\node(state operands 1)
                        # `(@A)\\B`: a path that begins with an address, which the walk's data lookup does not go through
                        if: named_record = 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena operands) "\\\\") != 0
                            leading_step :@@ (cast: (@@) ((cast: (@KernelLmx) operands@))\\storage)
                            if: Printer\\arena_place\\field(arena leading_step) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena leading_step) "@") != 0
                                named_record := Walk\\state_slot_to_ref_lmx\\checking(state operands)
                    outcome :int 0
                    if: named_record != 0
                        kept_callee_of :@KernelLmx state\\bind_callee
                        kept_want_of :@KernelLmx state\\want_name
                        state\\bind_callee := state\\method
                        state\\want_name := Names\\arena_address\\lookup(arena (cast: (@) named_record))
                        outcome := Walk\\state_owner_text_to_int\\graph_node(state named_record text)
                        state\\bind_callee := kept_callee_of
                        state\\want_name := kept_want_of
                    else:
                        outcome := Walk\\state_slot_text_to_int\\node(state operands text)
                    if: outcome != 0
                        return: outcome
''')
lay('walk.lm2', '''                if: held = 0 || Walk\\arena_type_to_int\\array(arena held) != 0
                    return: 0
                cell[0] := met_cell
''', '''                # a pointer place to an Array has the TYPE of the pointer: its declaration tells it, not the Array it points to
                if: held = 0 || (Walk\\arena_type_to_int\\array(arena held) != 0 && Walk\\arena_type_to_int\\pointer(arena held) = 0)
                    return: 0
                cell[0] := met_cell
''')
# a local pointer place to an Array: the value read is the Array, whose TYPE is not the pointer's; no description of the pointer is written yet
lay('walk.lm2', '''                    read_type :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Records" "value" "type_of")
''', '''                    if: Printer\\arena_place\\field(arena operands) = Printer\\field\\atom && Walk\\state_array_name_to_int\\declared(state operands) = 2
                        return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array, as a value, is not written yet.")
                    read_type :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Records" "value" "type_of")
''')
lay('walk.lm2', '''                    out\\type := described_held
                    state\\rule := "type(x) is of the TYPE of the header of a description (layout.lm2: @KernelLmx)"
                    return: 0
''', '''                    out\\type := described_held
                    state\\rule := "type(x) is of the TYPE of the header of a description (layout.lm2: @KernelLmx)"
                    return: 0
                if: Printer\\arena_place\\field(arena asked_slot) = Printer\\field\\atom && Walk\\state_array_name_to_int\\declared(state asked_slot) = 2
                    return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array, as a value, is not written yet.")
''')
print('books-walk laid')
