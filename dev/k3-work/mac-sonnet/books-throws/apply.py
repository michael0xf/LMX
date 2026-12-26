# apply.py KERNELFOLDER, over 220 (700447ced0) after ../const-body. NOT PROVEN yet.
# s1785/01b: a failure that the called method declares and that no handler of the block takes, and that the caller's `throws:` has not, is refused at
# the call, as the translator refuses it (the translator's own list, handler and number: Walk). Asked once for a block and a method, kept.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('layout.lm2', '''            bound_cells :@@
''', '''            bound_cells :@@
            # for throws: the method whose statements run, and the calls already asked about, triples of block, callee and answer
            running_method :@KernelLmx
            asked_calls :@@
''')
lay('interpreter.lm2', '''                state\\bound_cells := 0
''', '''                state\\bound_cells := 0
                state\\running_method := 0
                state\\asked_calls := 0
''')
lay('interpreter.lm2', '''                    flow := Interpreter\\state_group_method_from_count_to_int\\entered(state callee\\parent callee from inputs present)
''', '''                    if: Interpreter\\state_callee_to_int_faults\\untaken(state callee actuals) != 0
                        flow := Interpreter\\state_rule_to_int\\refuse(state "a failure of the method called is neither caught nor declared in the throws of the caller")
                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_group_method_from_count_to_int\\entered(state callee\\parent callee from inputs present)
''')
# the method whose body runs, beside the running block
lay('interpreter.lm2', '''                        state\\running_block := method
                        flow := Interpreter\\state_structure_to_int\\statements(state method)
                        state\\running_block := kept_running
''', '''                        state\\running_block := method
                        kept_caller :@KernelLmx state\\running_method
                        state\\running_method := method
                        flow := Interpreter\\state_structure_to_int\\statements(state method)
                        state\\running_method := kept_caller
                        state\\running_block := kept_running
''')
lay('interpreter.lm2', '''        state_cell_to_int_const:
''', '''        state_callee_to_int_faults:
            state :@InterpreterState
            callee :@KernelLmx
            actuals :@KernelLmx
            return: int
            # 1 where a failure the callee declares is taken by no handler of the running block and is not in the running method's `throws:` (LMX_semantics 10.3.2)
            untaken:
                if: state\\running_method = 0 || state\\running_block = 0 || callee = 0
                    return: 0
                # a piece handed to a method is written by one method and run by another: its calls are the writer's and do not stand in the running
                # block; they are not checked here
                level :@KernelLmx actuals
                while: level != 0 && level != state\\running_block
                    level := level\\parent
                if: level = 0
                    return: 0
                if: state\\asked_calls = 0
                    state\\asked_calls := (cast: (@@) Memory\\count_size\\allocate(768U sizeof(@)))
                    if: state\\asked_calls = 0
                        return: 0
                    Memory\\destination_value_count\\fill(state\\asked_calls 0 768U * sizeof(@))
                at :size_t ((((cast: (size_t) (cast: (uintptr_t) state\\running_block)) >> 4) ^ ((cast: (size_t) (cast: (uintptr_t) callee)) >> 4)) % 256U) * 3U
                if: state\\asked_calls[at] = (cast: (@) state\\running_block) && state\\asked_calls[at + 1U] = (cast: (@) callee)
                    return: (cast: (int) (state\\asked_calls[at + 2U] != 0))
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0
                kept_method :@KernelLmx walking\\method
                kept_list :@KernelLmx walking\\list
                walking\\method := state\\running_method
                walking\\list := state\\running_block
                faults :c.FailureList sys.c\\zero(c.FailureList)
                own :c.FailureList sys.c\\zero(c.FailureList)
                outcome :int Walk\\state_method_faults_to_int\\listed(walking callee @faults)
                if: outcome = 0 && faults\\count != 0U
                    outcome := Walk\\state_method_faults_to_int\\listed(walking state\\running_method @own)
                answer :int 0
                names :@@ faults\\names
                i :size_t 0U
                while: outcome = 0 && i < faults\\count && answer = 0
                    name :@KernelLmx (cast: (@KernelLmx) names[i])
                    if: Walk\\state_name_list_to_ref_lmx\\handler(walking name walking\\list) = 0 && Walk\\state_faults_name_to_int\\number(walking @own name) = 0
                        answer := 1
                    i := i + 1U
                Memory\\address\\free(faults\\names)
                Memory\\address\\free(own\\names)
                walking\\method := kept_method
                walking\\list := kept_list
                state\\asked_calls[at] := (cast: (@) state\\running_block)
                state\\asked_calls[at + 1U] := (cast: (@) callee)
                state\\asked_calls[at + 2U] := 0
                if: answer != 0
                    state\\asked_calls[at + 2U] := (cast: (@) callee)
                return: answer
        ---
        state_cell_to_int_const:
''')
print('books-throws laid')
