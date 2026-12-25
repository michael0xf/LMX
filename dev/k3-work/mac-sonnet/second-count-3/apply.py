# apply.py KERNELFOLDER, interpreter.lm2, over 214 (or 213 with ../../mac/interp213 and ../second-count): more rows of the second count. NOT PROVEN yet.
# 1. A declaration takes a floating value into an integer TYPE as a store does: `third :int Identity\identity(x)` with x 2.5 is 2.
# 2. An input whose TYPE is written `type(x)` takes the TYPE of x (LMX_semantics, computed declaration types): type_of_name, e071.
# 3. `@@` is a pointer to any pointer: it takes a pointer to a pointer of any TYPE, as the compiled program does (lmx_places).
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    return: 0
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)''', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: value\\floating = 3 || (value\\type != 0 && ConversionTable\\admits\\allowed(arena value\\type type) = 0)
                        return: 0
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                        Interpreter\\state_value_to_int\\logical(state value)
                    else:
                        Interpreter\\state_value_type_to_int\\truncated(state value type)
                    ---
                return: Types\\arena_type_negative_magnitude_to_ref_byte\\kept(arena type value\\negative value\\magnitude)''')
lay('interpreter.lm2', '''                if: generic = 0
                    kind := Interpreter\\state_word_to_ref_lmx\\typed(state head)
''', '''                if: generic = 0
                    # `type(x)`, or a pointer to it, is written at the TYPE's cell, whose name says it; the head alone does not
                    written_type :@@ (cast: (@@) holder\\storage) + 1U
                    of_word :@KernelLmx Names\\arena_slot\\lookup(state\\arena written_type)
                    if: Printer\\arena_place\\field(state\\arena written_type) = Printer\\field\\frame && of_word != 0 && (Printer\\arena_name_word\\equals(state\\arena of_word "type") != 0 || Printer\\arena_name_word\\equals(state\\arena of_word "@") != 0)
                        kind := Interpreter\\state_slot_to_ref_lmx\\spelled(state written_type)
                    if: kind = 0
                        kind := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                    ---
                    # an input `name :[]T` is an Array of T of its own, where the head's word gives the value's pointer (sys.priority's operand)
                    if: Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\name(state\\arena) && length(head) > 2U && ((cast: (@char) head\\storage))[0] = '[' && ((cast: (@char) head\\storage))[1] = ']'
                        element_of :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(state\\arena (cast: (@char) head\\storage) + 2U length(head) - 2U))
                        if: element_of != 0
                            kind := Builder\\arena_element_count_to_ref_lmx\\array(state\\arena element_of 1U 0)
                        ---
''')
lay('interpreter.lm2', '''                any :@KernelLmx Types\\arena_to_ref_lmx\\pointer(state\\arena)
                if: place = any || given = any
                    return: 1
''', '''                any :@KernelLmx Types\\arena_to_ref_lmx\\pointer(state\\arena)
                if: place = any || given = any
                    return: 1
                # `@@`, a pointer to any pointer, takes a pointer to a pointer of whatever TYPE
                if: (cast: (@KernelLmx) (((cast: (@KernelTypeFields) place\\storage))\\target)@) = any && Interpreter\\state_type_to_int\\pointered(state (cast: (@KernelLmx) (((cast: (@KernelTypeFields) given\\storage))\\target)@)) != 0
                    return: 1
''')
# 4. `sys.priority(name)`, as `sys.translate(S)`: the arena of the current Thread goes to the first input, as the translator writes it (sys_priority)
lay('interpreter.lm2', '''Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0''', '''Walk\\lmx_text_to_int\\among(sys_name "translate thread priority") != 0''')
print('second-count-3 laid')
