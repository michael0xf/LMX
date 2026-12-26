# apply.py KERNELFOLDER, over 221 (700447ced0 + opus/join221/kernel.patch of 8b3d2dcbf3, my three parts in it). NOT PROVEN yet. walk.lm2, layout.lm2.
# A call of a method whose group describes no result, taken as a value (`return: G\nested()`, `k :int G\m()`, `k := G\m()`, `if: G\m()`), was written
# as C and failed there («returning 'void' from a function with incompatible result type 'int'»): the translator refuses it now with the words of the
# interpreter. The same call as a statement is written as before.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('layout.lm2', '''            method_ref_seen :int
''', '''            method_ref_seen :int
            # the node of the statement now written: a call without a result has its place as this node alone, however often it is walked
            statement_node :@@
''')
lay('walk.lm2', '''                    state\\fault_value := slot
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    if: called != 0
                        return: called
''', '''                    state\\fault_value := slot
                    state\\statement_node := slot
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    state\\statement_node := 0
                    if: called != 0
                        return: called
''')
# the other two places that write a statement: a call of a door of C, and a statement taken out to its own lines
lay('walk.lm2', '''                    LowerOut\\text_count_to_int\\spaces(text indent)
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
''', '''                    LowerOut\\text_count_to_int\\spaces(text indent)
                    state\\statement_node := slot
                    called :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                    state\\statement_node := 0
''')
lay('walk.lm2', '''                state\\fault_value := slot
                written_call :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
''', '''                state\\fault_value := slot
                state\\statement_node := slot
                written_call :int Walk\\state_slot_indent_text_to_int\\expression(state slot indent text)
                state\\statement_node := 0
''')
lay('walk.lm2', '''                state\\method_ref_seen := 0
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
''', '''                state\\method_ref_seen := 0
                as_statement :int (cast: (int) (slot = state\\statement_node))
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
''')
lay('walk.lm2', '''                        if: void_sign = 0 || Operations\\list_node_to_int\\usage(state\\ops void_holder) = 5
                            return: 0
''', '''                        if: void_sign = 0 || Operations\\list_node_to_int\\usage(state\\ops void_holder) = 5
                            if: as_statement != 0 || Walk\\state_slot_to_int\\calls_callee(state slot) = 0 || Walk\\state_holder_to_int\\returns_value(state state\\callee) != 0
                                return: 0
                            state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) state\\callee))
                            return: Walk\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value")
''')
# `return: TYPE` in a body whose group describes no result is an action that gives no value (opus, by fable_pc): as a statement it returns, and what
# follows it does not run. It was dropped as a description wherever a statement of the body named a path (`G\n := 9`), for any such cell counted as a
# method the Structure holds; only a member that is a method counts now.
lay('walk.lm2', '''                    if: Walk\\state_holder_to_int\\holds_code(state state\\method) != 0
                        return: 0
                if: said = Builder\\cells\\word_return
''', '''                    if: Walk\\state_holder_to_int\\holds_member_method(state state\\method) != 0
                        return: 0
                if: said = Builder\\cells\\word_return
''')
lay('walk.lm2', '''                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && state\\group != 0 && Walk\\state_group_to_int\\declares_result(state state\\group) = 0
''', '''                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && state\\group != 0 && Walk\\state_group_to_int\\declares_result(state state\\group) = 0 && Printer\\arena_place\\field(arena inner) = Printer\\field\\atom && Types\\arena_spelling\\system(arena Names\\arena_slot\\lookup(arena inner)) != 0
                        LowerOut\\text_count_to_int\\spaces(text indent)
                        if: LowerOut\\text_word_to_int\\add(text "return\\n") != 0
                            return: 2
                        return: 0
                    if: Walk\\arena_list_to_size_t\\operands(arena body) = 1U && state\\group != 0 && Walk\\state_group_to_int\\declares_result(state state\\group) = 0
''')
lay('walk.lm2', '''            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
''', '''            # whether a member of the Structure is a method written in it: a named block or a definition in brackets whose body is code. A statement of
            # the body (an assignment, a step, `if:`, a loop, a call through a path) is none
            holds_member_method:
                member_cells :@@ (cast: (@@) holder\\storage)
                member_at :size_t 0U
                while: member_at < length(holder)
                    if: Walk\\state_cell_check_to_int\\form(state member_cells + member_at) = 0 && UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena member_cells + member_at) != 0
                        what :int Builder\\list_place_to_int\\cell(state\\ops member_cells + member_at)
                        if: what = Builder\\cells\\call || what = Builder\\cells\\block
                            head :@KernelLmx Names\\arena_slot\\lookup(state\\arena member_cells + member_at)
                            through :int 0
                            if: head != 0 && Records\\value\\type_of((cast: (@byte) head)) = Types\\arena_to_ref_lmx\\characters(state\\arena)
                                letters :@char (cast: (@char) head\\storage)
                                letter :size_t 0U
                                while: letter < length(head)
                                    if: letters[letter] = '\\\\' || letters[letter] = '.'
                                        through := 1
                                    letter := letter + 1U
                                if: Printer\\arena_name_word\\equals(state\\arena head "each") != 0 || Printer\\arena_name_word\\equals(state\\arena head "for") != 0
                                    through := 1
                            if: through = 0
                                return: 1
                    member_at := member_at + 1U
                return: 0
            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
''')
lay('interpreter.lm2', '''                # a value where the group describes no result: the translator refuses the source, and no result is obtained (:949, :1265)
                if: state\\frame\\type = 0
''', '''                # a TYPE word is no value: where no result is described the action returns and gives none, and where a number is described it is refused
                said_cells :@@ (cast: (@@) holder\\storage)
                if: Printer\\arena_place\\field(state\\arena said_cells) = Printer\\field\\atom && Types\\arena_spelling\\system(state\\arena Names\\arena_slot\\lookup(state\\arena said_cells)) != 0
                    if: state\\frame\\type = 0
                        Memory\\destination_value_count\\fill(state\\result 0 sizeof(StaticValue))
                        return: Interpreter\\flows\\returned
                    if: Interpreter\\state_type_to_int\\pointered(state state\\frame\\type) = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a return of a TYPE word is no value")
                # a value where the group describes no result: the translator refuses the source, and no result is obtained (:949, :1265)
                if: state\\frame\\type = 0
''')
# a method that says `return: void` gives no value either: a call by its name or at the end of a path (the sign of a path has the usage 5)
lay('walk.lm2', '''                state\\top := state\\top - 1U
                if: outcome != 0
                    return: 1
                if: none != 0
''', '''                state\\top := state\\top - 1U
                if: outcome != 0
                    return: 1
                if: as_statement = 0 && cell\\type != 0 && cell\\type = Literal\\arena_spelled\\system(state\\arena "void") && Walk\\state_slot_to_int\\calls_callee(state slot) != 0
                    state\\wanted := Names\\arena_address\\lookup(state\\arena (cast: (@) state\\callee))
                    return: Walk\\state_rule_to_int\\refuse(state "a call that gives no value is used as a value")
                if: none != 0
''')
# whether the node at slot is the call of the method the walk has in hand: its own head, or the last step of its path, bears the method's name
lay('walk.lm2', '''            sys_inside:
                arena :@KernelArena state\\arena
''', '''            calls_callee:
                arena :@KernelArena state\\arena
                if: state\\callee = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: Operations\\list_name_to_ref_sign\\row(state\\ops head) != 0
                    way :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: Operations\\list_node_to_int\\usage(state\\ops way) != 5 || length(way) < 2U
                        return: 0
                    head := Names\\arena_slot\\lookup(arena (cast: (@@) way\\storage) + length(way) - 1U)
                return: (cast: (int) (head != 0 && (cast: (@) head) = (cast: (@) Names\\arena_address\\lookup(arena (cast: (@) state\\callee)))))
            sys_inside:
                arena :@KernelArena state\\arena
''')
# a method that returns a value where its group describes no result is refused at its own `return:` (the author's table, LMX_semantics :945): the call
# says nothing of its own then
lay('walk.lm2', '''            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
''', '''            returns_value:
                body :@@ (cast: (@@) holder\\storage)
                step :size_t 0U
                while: step < length(holder)
                    kind :int Printer\\arena_place\\field(state\\arena body + step)
                    if: kind = Printer\\field\\frame || kind = Printer\\field\\group
                        inner :@KernelLmx (cast: (@KernelLmx) body[step])
                        what :int Builder\\list_place_to_int\\cell(state\\ops body + step)
                        if: what = Builder\\cells\\word_return
                            if: inner != 0 && length(inner) = 1U
                                said :@@ (cast: (@@) inner\\storage)
                                if: Printer\\arena_place\\field(state\\arena said) != Printer\\field\\atom || Types\\arena_spelling\\system(state\\arena Names\\arena_slot\\lookup(state\\arena said)) = 0
                                    return: 1
                        else:
                            if: what != Builder\\cells\\call && inner != 0 && inner\\parent = holder && Walk\\state_holder_to_int\\returns_value(state inner) != 0
                                return: 1
                    step := step + 1U
                return: 0
            holds_code:
                cells :@@ (cast: (@@) holder\\storage)
''')
# the listing of the root writes every node by itself, a statement among them: it stands for itself there; a value is refused where the statement is written
lay('unit.lm2', '''                    state\\top := 1U
                    written :int Walk\\state_slot_text_to_int\\written(state slot text)
''', '''                    state\\top := 1U
                    state\\statement_node := slot
                    written :int Walk\\state_slot_text_to_int\\written(state slot text)
                    state\\statement_node := 0
''')
print('void-value laid')
