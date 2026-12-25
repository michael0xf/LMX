# apply.py KERNELFOLDER, over 209 (208 with called-reads, not-ready, top-rows, handed, element-type, lists-groups, sign-type): mac-opus's twelve rows of the second count.
# A floating value into an integer place or result goes toward zero where the conversion table admits the pair, as the compiled program casts it (C99 6.3.1.4); a bool takes 1 where it
# is not 0 (6.3.1.2).
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('interpreter.lm2', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a floating value into a place of an integer TYPE is not interpreted yet")
''', '''                if: value\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state value type) = 0
                    if: value\\floating = 3 || (value\\type != 0 && ConversionTable\\admits\\allowed(arena value\\type type) = 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a floating value into a place of an integer TYPE is not interpreted yet")
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(arena)
                        Interpreter\\state_value_to_int\\logical(state value)
                    else:
                        Interpreter\\state_value_type_to_int\\truncated(state value type)
                    ---
''')
lay('interpreter.lm2', '''                if: result\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state result type) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a floating value returned where an integer is due is not interpreted yet")
''', '''                if: result\\floating != 0 && Interpreter\\state_value_type_to_int\\whole(state result type) = 0
                    if: result\\floating = 3 || (result\\type != 0 && ConversionTable\\admits\\allowed(state\\arena result\\type type) = 0)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a floating value returned where an integer is due is not interpreted yet")
                    if: Types\\item_to_ref_lmx\\numeric(type) = Types\\arena_to_ref_lmx\\logical_class(state\\arena)
                        Interpreter\\state_value_to_int\\logical(state result)
                    else:
                        Interpreter\\state_value_type_to_int\\truncated(state result type)
                    ---
''')
# an input left out whose place holds an Array (`b :[2]int [7 8]`) takes the Array, not the address of its first element
lay('interpreter.lm2', '''                    read :int Interpreter\\state_record_value_to_int\\loaded(state source answer)
                    if: read != Interpreter\\flows\\next
                        return: read
                record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)
''', '''                    if: Interpreter\\state_type_to_ref_lmx\\element(state type) != 0
                        Interpreter\\state_value_object_to_int\\handed(state answer source)
                    else:
                        read :int Interpreter\\state_record_value_to_int\\loaded(state source answer)
                        if: read != Interpreter\\flows\\next
                            return: read
                        ---
                record :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state type answer)
''')
lay('interpreter.lm2', '''                    else:
                        record := Interpreter\\state_type_value_to_ref_byte\\record(state type nothing)
                    ---
                ---
                if: record = 0
''', '''                    else:
                        record := Interpreter\\state_type_value_to_ref_byte\\record(state type nothing)
                    ---
                ---
                if: record = 0 && Interpreter\\state_type_to_ref_lmx\\element(state type) != 0
                    return: Interpreter\\flows\\memory
                if: record = 0
''')
# `held :@Model Held\\falls()`: a call that ends without a return value is lawful (LMX_semantics :1367); the place it declares holds no value, and reading it is refused
lay('interpreter.lm2', '''                    flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)
''', '''                    if: Interpreter\\state_slot_to_int\\calling(state (cast: (@@) holder\\storage) + 2U) != 0
                        flow := Interpreter\\state_slot_to_int\\called(state (cast: (@@) holder\\storage) + 2U)
                        if: flow = Interpreter\\flows\\next && state\\answer\\state = Static\\states\\none
                            return: Interpreter\\state_slot_type_name_to_int\\bare(state slot type name)
                        ---
                    else:
                        flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage) + 2U)
                    ---
''')
# `!x` of a floating value is 0 or 1: the operator `negation` is `!` (kernel/static.lm2), and unary minus is `subtract`
lay('interpreter.lm2', '''                    if: code = Static\\operators\\negation || code = Static\\operators\\subtract
                        value := (cast: (ldouble) 0) - x
''', '''                    if: code = Static\\operators\\subtract
                        value := (cast: (ldouble) 0) - x
''')
print('second-count laid')
