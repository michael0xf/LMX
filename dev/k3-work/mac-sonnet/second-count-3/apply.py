# apply.py KERNELFOLDER, interpreter.lm2, unit.lm2, walk.lm2, over 215 (fd4d6a9c3): more rows of the second count, and two refusals that the translator owes its words.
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
# 9. `T: a b c`, a block of inputs whose TYPE comes with the call (call_result): the block names T as a TYPE
lay('interpreter.lm2', '                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\declaration\n                        declared :@KernelLmx 0\n                        head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)\n', '                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = label\n                        used := 1\n                    ---\n                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\declaration\n                        declared :@KernelLmx 0\n                        head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)\n')
# 9, its names are inputs
lay('interpreter.lm2', '                if: Printer\\arena_name_word\\equals(arena word "@@") != 0 || Types\\arena_spelling\\system(arena word) != 0 || viewing() != 0\n                    return: holder\n                return: 0\n', '                if: Printer\\arena_name_word\\equals(arena word "@@") != 0 || Types\\arena_spelling\\system(arena word) != 0 || viewing() != 0\n                    return: holder\n                # `T: a b` of a TYPE that comes with the call: a list of names alone, under no statement\'s word. Asked in this order: the search of the group for the\n                # marker is as long as the group\n                if: holder\\parent != 0 && Builder\\arena_word_to_int\\statement(arena word) = 0\n                    listed :@@ (cast: (@@) holder\\storage)\n                    listed_at :size_t 0U\n                    while: listed_at < length(holder)\n                        listed_field :int Printer\\arena_place\\field(arena listed + listed_at)\n                        if: listed_field = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena listed + listed_at) ":=") = 0\n                            return: 0\n                        if: listed_field != Printer\\field\\atom && listed_field != Printer\\field\\frame && listed_field != Printer\\field\\comment && listed_field != Printer\\field\\skip\n                            return: 0\n                        listed_at := listed_at + 1U\n                    siblings :@@ (cast: (@@) holder\\parent\\storage)\n                    sibling_at :size_t 0U\n                    while: sibling_at < length(holder\\parent)\n                        if: Names\\arena_slot\\lookup(arena siblings + sibling_at) = word && Printer\\arena_place\\field(arena siblings + sibling_at) != Printer\\field\\frame\n                            if: Interpreter\\state_group_label_marker_to_int\\is_type(state holder\\parent word) != 0\n                                return: holder\n                            ---\n                        sibling_at := sibling_at + 1U\n                return: 0\n')
# 9, T is the common TYPE of the typed values of its names, else the one of the written numbers, as the translator joins them
lay('interpreter.lm2', '                        of_block :@KernelLmx Interpreter\\state_block_to_ref_lmx\\kind(state cells + at)\n                        names_of :@@ (cast: (@@) body\\storage)\n                        in_it :size_t 0U\n', '                        of_block :@KernelLmx Interpreter\\state_block_to_ref_lmx\\kind(state cells + at)\n                        names_of :@@ (cast: (@@) body\\storage)\n                        block_word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)\n                        if: block_word != 0 && Interpreter\\state_group_label_marker_to_int\\is_type(state group block_word) != 0\n                            typed_as :@KernelLmx 0\n                            bare_as :@KernelLmx 0\n                            with_fraction :int 0\n                            position_of :size_t taken@\n                            each_name :size_t 0U\n                            joining :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)\n                            if: joining = 0\n                                return: Interpreter\\flows\\memory\n                            while: each_name < length(body)\n                                if: Interpreter\\state_block_to_ref_lmx\\named(state names_of + each_name) != 0\n                                    if: position_of < count && (present = 0 || present[position_of] != 0)\n                                        one_value :@StaticValue state\\values + from + position_of\n                                        if: one_value\\type != 0\n                                            typed_as := Walk\\state_auto_common_to_ref_lmx\\merged(joining typed_as one_value\\type)\n                                            if: typed_as = 0\n                                                return: Interpreter\\state_rule_to_int\\refuse(state "the arguments of one automatic TYPE have no common TYPE")\n                                            ---\n                                        else:\n                                            if: one_value\\floating != 0\n                                                with_fraction := 1\n                                            else:\n                                                bare_as := Walk\\state_auto_common_to_ref_lmx\\merged(joining bare_as Static\\arena_negative_magnitude_to_ref_lmx\\holding(arena one_value\\negative one_value\\magnitude))\n                                            ---\n                                        ---\n                                    position_of := position_of + 1U\n                                each_name := each_name + 1U\n                            of_block := typed_as\n                            if: of_block = 0 && with_fraction = 0\n                                of_block := bare_as\n                            if: of_block != 0\n                                mark_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))\n                                mark_record :@byte Records\\arena_description_source\\write(arena mark_type (cast: (@) @of_block))\n                                mark_at :size_t 0U\n                                while: mark_at < length(group)\n                                    if: mark_record != 0 && Builder\\list_place_to_int\\cell(state\\list cells + mark_at) = Builder\\cells\\declaration && Names\\arena_slot\\lookup(arena cells + mark_at) = block_word\n                                        marked_flow :int Interpreter\\state_slot_name_record_to_int\\declare(state cells + mark_at block_word mark_record)\n                                        if: marked_flow != Interpreter\\flows\\next\n                                            return: marked_flow\n                                        ---\n                                    mark_at := mark_at + 1U\n                            ---\n                        in_it :size_t 0U\n')
# 4. `sys.priority(name)` (sys_priority): an operator of `sys` with a result of its own stands in a group under its name, its method under the same name, and that method is the one called
lay('interpreter.lm2', '                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)\n                # a call through a place that holds the address of a method', '                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)\n                    if: callee != 0 && callee\\parent != 0\n                        own_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee))\n                        above_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) callee\\parent))\n                        if: own_name != 0 && above_name != 0 && Printer\\arena_name_word\\equals(arena above_name "sys") != 0\n                            of_own :@@ (cast: (@@) callee\\storage)\n                            own_at :size_t 0U\n                            while: own_at < length(callee)\n                                if: Names\\arena_slot\\lookup(arena of_own + own_at) = own_name && Printer\\arena_place\\field(arena of_own + own_at) = Printer\\field\\frame\n                                    callee := (cast: (@KernelLmx) (of_own + own_at)@)\n                                    break\n                                own_at := own_at + 1U\n                        ---\n                # a call through a place that holds the address of a method')
# 4, the name alone: the arena of the current Thread is written for it
lay('interpreter.lm2', '                    if: Printer\\arena_name_word\\equals(arena sys_group "sys") != 0 && Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0\n', '                    if: (Printer\\arena_name_word\\equals(arena sys_group "sys") != 0 && Walk\\lmx_text_to_int\\among(sys_name "translate thread") != 0) || (Printer\\arena_name_word\\equals(arena sys_group "priority") != 0 && Printer\\arena_name_word\\equals(arena sys_name "priority") != 0)\n')
# 9, the result of a group whose TYPE comes with the call
lay('interpreter.lm2', '                        if: length(answers) = 1U\n                            state\\frame\\type := Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) answers\\storage))\n', '                        # `return: T` of a TYPE that comes with the call is told after the body (result_came): the word alone would name the block `T:`\n                        if: length(answers) = 1U && Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena (cast: (@@) answers\\storage))) = 0\n                            state\\frame\\type := Interpreter\\state_slot_to_ref_lmx\\spelled(state (cast: (@@) answers\\storage))\n')
print('second-count-3 laid')
