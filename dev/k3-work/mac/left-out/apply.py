# A method whose address is taken and that reads the program graph is refused with the INPUT that is read from the graph because a call leaves it out (mac, 25 December 2026)
import sys
D = sys.argv[1] + '/'
def edit(name, old, new):
    text = open(D + name, encoding='utf-8').read()
    assert text.count(old) == 1, (name, old[:70], text.count(old))
    open(D + name, 'w', encoding='utf-8').write(text.replace(old, new))
edit('layout.lm2', '''            reads_graph :@char, reads_graph_room :size_t
''', '''            reads_graph :@char, reads_graph_room :size_t
            # the inputs that a call leaves out and that are read from the graph: lines «number<TAB>the words»
            left_out :@LowerText
''')
edit('walk.lm2', '''                                graph_part := Walk\\state_slot_text_to_int\\graph_input(state slot text)
''', '''                                graph_part := Walk\\state_slot_text_to_int\\graph_input(state slot text)
                                if: graph_part = 0 && state\\writing != 0U && Walk\\state_name_node_to_int\\left(state formal_name saved) != 0
                                    return: 2
''')
edit('walk.lm2', '''        # the method whose text is written is one that reads the graph of the program: the pointer to it is given to it''', '''        # the method whose text is written reads from the graph the input `name` that its call of callee leaves out: said where that refuses the method. 0, or 1
        state_name_node_to_int:
            state :@WalkState
            name :@KernelLmx
            callee :@KernelLmx
            return: int
            left:
                if: name = 0 || callee = 0
                    return: 0
                if: state\\left_out = 0
                    state\\left_out := LowerOut\\to_ref_text\\new()
                    if: state\\left_out = 0
                        return: 1
                if: LowerOut\\text_number_to_int\\write(state\\left_out state\\writing) != 0 || LowerOut\\text_word_to_int\\add(state\\left_out "\\tthe input ") != 0 || LowerOut\\text_lmx_to_int\\add(state\\left_out name) != 0
                    return: 1
                if: LowerOut\\text_word_to_int\\add(state\\left_out " that a call of ") != 0 || Walk\\state_group_text_to_int\\chain(state callee\\parent state\\left_out) != 0 || LowerOut\\text_char_to_int\\put(state\\left_out '\\\\') != 0 || Walk\\state_node_text_to_int\\written(state callee state\\left_out) != 0
                    return: 1
                return: LowerOut\\text_word_to_int\\add(state\\left_out " leaves out\\n")
        ---
        # the method whose text is written is one that reads the graph of the program: the pointer to it is given to it''')
edit('unit.lm2', '''                            Unit\\arena_refused_word_node_to_int\\note(state\\arena @(state\\unwritten) "the address of a method that reads the program graph is taken: it cannot be handed the pointer to the graph" (cast: (@KernelLmx) state\\reach[number - 1U]))
''', '''                            Unit\\state_number_node_to_int\\note(state number (cast: (@KernelLmx) state\\reach[number - 1U]))
''')
edit('unit.lm2', '''        arena_refused_word_node_to_int:
''', '''        # the refusal of the address of the method `number`, which reads the graph: where an input left out by a call of it, or of a method it calls, is why, it is named
        state_number_node_to_int:
            state :@WalkState
            number :size_t
            node :@KernelLmx
            return: int
            note:
                rule :@LowerText LowerOut\\to_ref_text\\new()
                if: rule = 0
                    return: 1
                LowerOut\\text_word_to_int\\add(rule "the address of a method that reads the program graph is taken: it cannot be handed the pointer to the graph")
                current :size_t number
                found :int 0
                steps :size_t 0U
                while: found = 0 && current != 0U && steps < 64U
                    steps := steps + 1U
                    at :size_t 0U
                    while: found = 0 && state\\left_out != 0 && at < state\\left_out\\used
                        read :size_t 0U
                        while: at < state\\left_out\\used && state\\left_out\\bytes[at] >= '0' && state\\left_out\\bytes[at] <= '9'
                            read := read * 10U + (cast: (size_t) (state\\left_out\\bytes[at] - '0'))
                            at := at + 1U
                        from :size_t at + 1U
                        while: at < state\\left_out\\used && state\\left_out\\bytes[at] != '\\n'
                            at := at + 1U
                        if: read = current && at > from
                            found := 1
                            LowerOut\\text_word_to_int\\add(rule "; it reads the graph for ")
                            LowerOut\\text_bytes_count_to_int\\add(rule state\\left_out\\bytes + from at - from)
                        at := at + 1U
                    # not here: a method that it calls and that reads the graph
                    next :size_t 0U
                    e :size_t 0U
                    while: found = 0 && next = 0U && e < state\\call_count
                        if: state\\call_from[e] = current && state\\call_to[e] != current && state\\call_to[e] < state\\reads_graph_room && state\\reads_graph[state\\call_to[e]] != 0
                            next := state\\call_to[e]
                        e := e + 1U
                    current := next
                noted :int Unit\\arena_refused_text_node_to_int\\note(state\\arena @(state\\unwritten) rule node)
                LowerOut\\text_to_int\\release(rule)
                return: noted
        ---
        arena_refused_word_node_to_int:
''')
edit('walk.lm2', '''                Memory\\address\\free(state\\reads_graph)
''', '''                Memory\\address\\free(state\\reads_graph)
                LowerOut\\text_to_int\\release(state\\left_out)
''')
