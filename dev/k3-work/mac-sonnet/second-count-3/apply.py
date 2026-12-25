# apply.py KERNELFOLDER, interpreter.lm2, unit.lm2, walk.lm2, over 214 (94b9d978d): more rows of the second count, and two refusals that the translator owes its words.
# NOT PROVEN yet.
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
# 5. the translator's words for `h :Holder` as an input: the walk refuses it with them already; the unit's header replaced them with its own (root_place_formal)
lay('unit.lm2', '''                            if: state\\form != 0 && (Memory\\left_right_count\\compare(state\\form "context" 7U) = 0 || Memory\\left_right_count\\compare(state\\form "test (" 6U) = 0)''', '''                            if: state\\form != 0 && (Memory\\left_right_count\\compare(state\\form "context" 7U) = 0 || Memory\\left_right_count\\compare(state\\form "test (" 6U) = 0 || Memory\\left_right_count\\compare(state\\form "a Structure declares" 20U) = 0)''')
# 6. `return: int` in CODE: a TYPE word is no value, said so (refused_return_type)
def typed_word(site):
    return ('''                            if: Printer\\arena_place\\field(state\\arena %s) = Printer\\field\\atom && Types\\arena_spelling\\system(state\\arena Names\\arena_slot\\lookup(state\\arena %s)) != 0\n''' % (site, site)
            + '''                                state\\wanted := Names\\arena_slot\\lookup(state\\arena %s)\n''' % site
            + '''                                return: Walk\\state_rule_to_int\\refuse(state "a return of a TYPE word is no value")\n''')


lay('walk.lm2', '''                        if: pointer_answer = 0 && described != 0 && Walk\\state_route_into_to_int\\routed_into(state described inner) = 0
                            return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the result")
''', '''                        if: pointer_answer = 0 && described != 0 && Walk\\state_route_into_to_int\\routed_into(state described inner) = 0
''' + typed_word('inner') + '''                            return: Walk\\state_rule_to_int\\refuse(state "the conversion table has no route from the TYPE of the value to the TYPE of the result")
''')
# 7. `type(x)` as a TYPE: the TYPE of x, not evaluated
lay('interpreter.lm2', '''                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena word "@") = 0
                    return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
''', '''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "type") != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    return: Interpreter\\state_slot_to_ref_lmx\\told(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage))
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena word "@") = 0
                    return: Interpreter\\state_word_to_ref_lmx\\typed(state word)
''')
# 8. a text as the default of an input that is a pointer to a char Array (`operand :[]char` of sys.priority): the characters are a new Array, which the input points at
lay('interpreter.lm2', '''                made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)
                if: made = 0
''', '''                pointed_array :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state kind)
                if: pointed_array != 0 && Interpreter\\state_type_to_int\\pointered(state given\\type) != 0 && given\\magnitude != 0ULL
                    if: Interpreter\\state_type_to_ref_lmx\\element(state pointed_array) = Literal\\arena_spelled\\system(state\\arena "char") && ((cast: (@KernelLmx) (((cast: (@KernelTypeFields) given\\type\\storage))\\target)@)) = Literal\\arena_spelled\\system(state\\arena "char")
                        characters_of :@char (cast: (@char) (cast: (uintptr_t) given\\magnitude))
                        as_array :@byte Interpreter\\state_type_source_count_to_ref_byte\\filled(state pointed_array (cast: (@byte) characters_of) Memory\\text\\measure(characters_of))
                        if: as_array = 0
                            return: Interpreter\\flows\\memory
                        Interpreter\\state_value_object_to_int\\handed(state given as_array)
                    ---
                made :@byte Interpreter\\state_type_value_to_ref_byte_handed\\place(state kind given)
                if: made = 0
''')
print('second-count-3 laid')
