# apply.py KERNELFOLDER, interpreter.lm2, unit.lm2, walk.lm2, over 216 (db1799ad2a): more rows of the second count, and two refusals that the translator owes its words.
# README.md says what was proven and what was checked after the last change.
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
# 4. `sys.priority(name)` (sys_priority): an operator of `sys` with a result of its own stands in a group under its name, its method under the same name, and that method is the one called
lay('interpreter.lm2', '                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)\n                # a call through a place that holds the address of a method', '                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)\n                    if: callee != 0 && callee\\parent != 0\n                        own_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee))\n                        above_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee\\parent))\n                        if: own_name != 0 && above_name != 0 && Printer\\arena_name_word\\equals(arena above_name "sys") != 0\n                            of_own :@@ (cast: (@@) callee\\storage)\n                            own_at :size_t 0U\n                            while: own_at < length(callee)\n                                if: Names\\arena_slot\\lookup(arena of_own + own_at) = own_name && Printer\\arena_place\\field(arena of_own + own_at) = Printer\\field\\frame\n                                    callee := (cast: (@KernelLmx) (of_own + own_at)@)\n                                    break\n                                own_at := own_at + 1U\n                        ---\n                # a call through a place that holds the address of a method')
# 4, the name alone: the arena of the current Thread is written for it
lay('interpreter.lm2', '                    if: Printer\\arena_name_word\\equals(arena sys_group "sys") != 0 && Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0\n', '                    if: (Printer\\arena_name_word\\equals(arena sys_group "sys") != 0 && Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0) || (Printer\\arena_name_word\\equals(arena sys_group "priority") != 0 && Printer\\arena_name_word\\equals(arena sys_name "priority") != 0)\n')
print('second-count-3 laid')
