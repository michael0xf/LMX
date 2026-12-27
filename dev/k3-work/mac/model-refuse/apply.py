# Item 29(a) (mac, 26 December 2026; fable_pc, STRUCTURE-AND-MODEL, «a place with no table»): an address that does not tell its Model (`@`, `lmx`, `@KernelLmx`) was taken
# by a place of requirement `@Model` that keeps no layout of its own (a field of the graph, an element of an Array of pointers) when it was written through a path; the next
# read goes by position and takes another field, silently. Such a store is refused by words, 15. A local and a formal of the method are left as they are: they will carry a table. apply.py KERNELFOLDER
import os, sys
def edit(rel, old, new):
    q = os.path.join(sys.argv[1], rel)
    t = open(q, encoding='utf-8', newline='').read()
    assert t.count(old) == 1, (rel, t.count(old), old[:90])
    open(q, 'w', encoding='utf-8', newline='').write(t.replace(old, new))

REFUSED = '"a pointer place takes a target of its Model\'s own layout: this one is not told to be one" 0'

# the question, beside the admission
edit('kernel/walk.lm2', '''        state_admission_to_int:
            state :@WalkState
            model :@KernelLmx
            value :@@
            return: int
''', '''        state_admission_to_int:
            state :@WalkState
            model :@KernelLmx
            value :@@
            return: int
            # 0 where the value is an address that says nothing of its Model, so that a place that keeps no layout of its own cannot take it; 1 otherwise (what admits refuses is asked there)
            told:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena value)
                if: word != 0 && length(word) = 1U && Printer\\arena_name_word\\equals(arena word "0") != 0 && Printer\\arena_place\\field(arena value) != Printer\\field\\frame
                    return: 1
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 1
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                outcome :int Walk\\state_slot_out_to_int\\type(state value shown)
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: outcome != 0 || shown\\type = 0
                    return: 1
                if: Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0) != 0
                    return: 1
                if: shown\\type = Types\\arena_to_ref_lmx\\pointer(arena) || shown\\type = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || shown\\type = Walk\\state_head_to_ref_lmx\\pointed(state Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U))
                    return: 0
                return: 1
''')

# a field or an element reached by a path or behind a pointer; an element is told by the name of its Array
edit('kernel/walk.lm2', '''                            if: left_model != 0 && Walk\\state_admission_to_int\\admits(state left_model inner + 1U) = 0
''', '''                            if: left_model != 0 && (Walk\\state_admission_to_int\\admits(state left_model inner + 1U) = 0 || Walk\\state_admission_to_int\\told(state left_model inner + 1U) = 0)
                                state\\wanted := Walk\\state_place_name_to_ref_lmx\\of(state inner)
                                if: state\\wanted = 0
                                    # `ps[k]` stands as a cell whose head is the name with the bracket
                                    array_word :@KernelLmx Names\\arena_slot\\lookup(state\\arena inner)
                                    if: array_word != 0 && length(array_word) > 1U && ((cast: (@char) array_word\\storage))[length(array_word) - 1U] = '['
                                        state\\wanted := Names\\arena_bytes_count\\intern(state\\arena (cast: (@char) array_word\\storage) length(array_word) - 1U)
''')

# the same in the interpreter, which reads by name and so answered rightly: one rule on both roads
edit('kernel/interpreter.lm2', '''                stored_now :int Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)
''', '''                if: Printer\\arena_place\\field(arena cells) != Printer\\field\\atom && state\\answer\\magnitude != 0ULL && state\\answer\\type != 0 && Interpreter\\state_type_to_int\\pointered(state of_record) != 0
                    admitting :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: admitting = 0
                        return: Interpreter\\flows\\memory
                    if: Walk\\state_model_to_ref_lmx\\of_type(admitting of_record 0) != 0 && Walk\\state_model_to_ref_lmx\\of_type(admitting state\\answer\\type 0) = 0 && (state\\answer\\type = Types\\arena_to_ref_lmx\\pointer(arena) || state\\answer\\type = Types\\arena_to_ref_lmx\\lmx_pointer(arena) || state\\answer\\type = Walk\\state_head_to_ref_lmx\\pointed(admitting Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U)))
                        return: Interpreter\\state_rule_to_int\\refuse(state "a pointer place takes a target of its Model's own layout: this one is not told to be one")
                stored_now :int Interpreter\\state_type_record_value_to_int\\stored(state of_record record state\\answer)
''')
