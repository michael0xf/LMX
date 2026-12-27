#!/usr/bin/env python3
# section 70 (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. The interpreter rejects a call whose declared failure nobody takes, in the
# root as in a method, at the reached call, before its actuals (WALK-NOTES-20261222 section 70; LMX_semantics 10.3).
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == 1, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

lay('layout.lm2', r'''            failure_rule :@char
''', r'''            failure_rule :@char
            # the words of a call rejected for a failure nobody takes, with the name (WALK-NOTES 70); made at the first one
            untaken_words :@char
''')

lay('interpreter.lm2', r'''                inputs :size_t Interpreter\state_group_label_to_size_t\inputs(state callee\parent 0)
                present :@byte (cast: (@byte) Memory\count_size\allocate(inputs + 1U 1U))
''', r'''                # a call whose declared failure nobody takes is not begun: asked before its actuals, the root's calls too (LMX_semantics 10.3; WALK-NOTES 70).
                # The rejection is the implicit failure `interpreter` at the call, which a `catch` of that name may take
                lacking :@KernelLmx Interpreter\state_callee_to_ref_lmx_faults\untaken(state callee actuals)
                if: lacking != 0
                    return: Interpreter\state_name_to_int_faults\rejected(state lacking)
                inputs :size_t Interpreter\state_group_label_to_size_t\inputs(state callee\parent 0)
                present :@byte (cast: (@byte) Memory\count_size\allocate(inputs + 1U 1U))
''')
lay('interpreter.lm2', r'''                    if: Interpreter\state_callee_to_int_faults\untaken(state callee actuals) != 0
                        flow := Interpreter\state_rule_to_int\refuse(state "a failure of the method called is neither caught nor declared in the throws of the caller")
                    if: flow = Interpreter\flows\next
''', r'''                    if: flow = Interpreter\flows\next
''')

lay('interpreter.lm2', r'''        state_callee_to_int_faults:
            state :@InterpreterState
            callee :@KernelLmx
            actuals :@KernelLmx
            return: int
            # 1 where a failure the callee declares is taken by no handler of the running block and is not in the running method's `throws:` (LMX_semantics 10.3.2)
            untaken:
                if: state\running_method = 0 || state\running_block = 0 || callee = 0
                    return: 0
''', r'''        state_name_to_int_faults:
            state :@InterpreterState
            name :@KernelLmx
            return: int
            # the call is rejected with the words of the translator and the name of the failure nobody takes
            rejected:
                if: state\untaken_words = 0
                    state\untaken_words := (cast: (@char) Memory\count_size\allocate(256U 1U))
                if: state\untaken_words = 0
                    return: Interpreter\flows\memory
                c.snprintf(state\untaken_words 256U "a failure of the method called is neither caught nor declared in the throws of the caller %.*s" (cast: (int) length(name)) (cast: (@char) name\storage))
                return: Interpreter\state_failure_to_int\raised(state state\untaken_words)
        ---
        state_callee_to_ref_lmx_faults:
            state :@InterpreterState
            callee :@KernelLmx
            actuals :@KernelLmx
            return: @KernelLmx
            # the first failure the callee declares that no handler of the running block takes and that is not in the running method's `throws:`, 0 where there is
            # none. The root is a caller with no list of its own: only a `catch` covers a name there (LMX_semantics 10.3.2; WALK-NOTES 70)
            untaken:
                if: state\running_block = 0 || callee = 0
                    return: 0
''')
lay('interpreter.lm2', r'''                    return: (cast: (int) (state\asked_calls[at + 2U] != 0))
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
''', r'''                    return: (cast: (@KernelLmx) state\asked_calls[at + 2U])
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
''')
lay('interpreter.lm2', r'''                if: outcome = 0 && faults\count != 0U
                    outcome := Walk\state_method_faults_to_int\listed(walking state\running_method @own)
                answer :int 0
''', r'''                if: outcome = 0 && faults\count != 0U && state\running_method != 0
                    outcome := Walk\state_method_faults_to_int\listed(walking state\running_method @own)
                answer :@KernelLmx 0
''')
lay('interpreter.lm2', r'''                        answer := 1
                    i := i + 1U
''', r'''                        answer := name
                    i := i + 1U
''')
lay('interpreter.lm2', r'''                state\asked_calls[at + 2U] := 0
                if: answer != 0
                    state\asked_calls[at + 2U] := (cast: (@) callee)
                return: answer
''', r'''                state\asked_calls[at + 2U] := (cast: (@) answer)
                return: answer
''')
lay('interpreter.lm2', r'''                state\asked_calls := 0
                state\running_block := 0
''', r'''                state\asked_calls := 0
                state\untaken_words := 0
                state\running_block := 0
''')
# the four rows of section 70, in the check of the interpreter
tests = K.parent / 'tests'
def lay_test(old, new):
    p = tests / 'interpreter_check.lm2'
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == 1, ('interpreter_check', old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')
lay_test(r'''        # array 1: b :[3]int, b[0] := 6, b[1] := 4, returns b[0] * 10 + b[1] = 64.
''', r'''        # section 70 (1): the root calls a method that declares a name nothing takes; the failure does not come, the call is rejected, and a `catch:` of `interpreter` takes the rejection
        failed := failed + InterpreterCheck\text_expected_to_int\root("f:\n    return: int\n    g:\n        throws: NotChosen\n        return: 42\nSame:\n    v :int\n    return: int\n    of:\n        return: v\nx :int 0\nx := f\\g()\nSame\\of(x)\ncatch:\n    interpreter:\n        x := 7\n        Same\\of(x)\n" 7)
        # section 70 (2): the same with a `catch` of the name written after the call: the call is made
        failed := failed + InterpreterCheck\text_expected_to_int\root("f:\n    return: int\n    g:\n        throws: NotChosen\n        return: 42\nSame:\n    v :int\n    return: int\n    of:\n        return: v\nx :int f\\g()\nSame\\of(x)\ncatch:\n    NotChosen:\n        x := 7\n        Same\\of(x)\n" 42)
        # section 70 (3): the call is rejected before its actuals: the counter of the actual stands at 0, the handler adds 10
        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("main:\n    n :int 0\n    attempts:\n        x :int\n        return: int\n        attempt:\n            throws: NotChosen\n            return: x\n    return: int\n    next:\n        main\\n := main\\n + 1\n        return: main\\n\n    run:\n        ---\n            main\\attempts\\attempt(main\\next())\n            catch:\n                interpreter:\n                    main\\n := main\\n + 10\n        ---\n        return: main\\n\n" 10 0)
        # section 70 (4): a call of such a method in a branch that is not reached is not asked (LMX_semantics 9.1.4; the translator refuses the text)
        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("main:\n    return: int\n    g:\n        throws: NotChosen\n        return: 1\n    run:\n        if: 0\n            main\\g()\n        return: 5\n" 5 0)
        # array 1: b :[3]int, b[0] := 6, b[1] := 4, returns b[0] * 10 + b[1] = 64.
''')
print('section 70 laid')
