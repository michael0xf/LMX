# apply.py KERNELFOLDER, interpreter.lm2, over 213 with ../second-count: more rows of the second count.
# 1. a TYPE written `type(x)`, in a declaration or in `return:`, is the TYPE of x, not evaluated (LMX_semantics, computed declaration types): type_of_name, e071.
# 2. `return: @(E)`: E computed once into a cell of the result's TYPE, whose address is the result (LMX_semantics, returned local storage): returned_value,
#    losses_return_expression.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''                if: word = 0 || walking = 0
                    return: 0
                # `lmx` is a pointer to any Structure''', '''                if: word = 0 || walking = 0
                    return: 0
                # `type(x)` as a TYPE head is the Frame of the call: the TYPE of x
                if: Records\\value\\type_of((cast: (@byte) word)) = Types\\arena_to_ref_lmx\\structure(state\\arena) && length(word) = 1U
                    call_name :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) word))
                    if: call_name != 0 && Printer\\arena_name_word\\equals(state\\arena call_name "type") != 0
                        return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) word\\storage))
                    ---
                # `lmx` is a pointer to any Structure''')
lay('interpreter.lm2', '''                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena word "@") = 0
                    return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
''', '''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "type") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage))
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena word "@") = 0
                    return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
''')
lay('interpreter.lm2', '''                given_cells :@@ (cast: (@@) holder\\storage)
''', '''                given_cells :@@ (cast: (@@) holder\\storage)
                # `return: @(E)`, E an operation: computed once into a cell of the result's TYPE, and the address of that cell is the result
                if: Interpreter\\state_type_to_int\\pointered(state type) != 0 && Printer\\arena_place\\field(state\\arena given_cells) = Printer\\field\\frame
                    sign :@KernelLmx Names\\arena_slot\\lookup(state\\arena given_cells)
                    if: sign != 0 && Printer\\arena_name_word\\equals(state\\arena sign "@") != 0 && length((cast: (@KernelLmx) given_cells@)) = 1U
                        inner :@@ (cast: (@@) ((cast: (@KernelLmx) given_cells@))\\storage)
                        inner_sign :@KernelLmx Names\\arena_slot\\lookup(state\\arena inner)
                        if: Builder\\list_place_to_int\\cell(state\\list inner) = Builder\\cells\\operation && inner_sign != 0 && Printer\\arena_name_word\\equals(state\\arena inner_sign "\\\\") = 0 && Printer\\arena_name_word\\equals(state\\arena inner_sign "var@") = 0
                            computed_at :int Interpreter\\state_slot_to_int\\computed(state inner)
                            if: computed_at != Interpreter\\flows\\next
                                return: computed_at
                            of_result :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                            its :@byte Interpreter\\state_type_value_to_ref_byte\\record(state (cast: (@KernelLmx) (of_result\\target)@) state\\answer)
                            if: its = 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "an address of this form is not interpreted yet")
                            result\\state := Static\\states\\known
                            result\\negative := 0
                            result\\floating := 0
                            result\\exponent := 0
                            result\\type := type
                            result\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) its))
                            return: Interpreter\\flows\\returned
''')
# 3. a declaration takes a floating value into an integer TYPE as a store does (../second-count): `third :int Identity\\identity(2.5)` is 2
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
print('second-count-2 laid')
