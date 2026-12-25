# mac-numbers, 25 December: nothing of the road of a sign takes a place from the arena of the Thread (opus: interpreter_stopped, a Thread made not current).
# python3 -I no_arena_in_signs.py <interpreter.lm2> <interpreter_numbers.lm2 or -> : the edits of the two files, each asked to apply once
import sys
def edit(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a)
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)

folded = 'Static\\arena_sign_left_right_result_to_int\\applied(arena sign left right result) != Static\\outcomes\\known'
start = '                    # the static folder makes an integer operand a decimal one where the other is'
end = '                return: computed_floating()\n            computed_floating:\n'
s = open(sys.argv[1], encoding='utf-8').read()
a = s.index(start)
b = s.index(end, a)
new = '''                    # the static folder makes an integer operand a decimal one where the other is. Only a floating numeral is computed again in double where the folder has no exact value, so only
                    # then are the operands kept as they were written; signs of integers keep nothing and take no memory
                    kept :@StaticValue 0
                    if: left\\floating = 1 || (right != 0 && right\\floating = 1)
                        kept := (cast: (@StaticValue) Memory\\count_size\\allocate(2U sizeof(StaticValue)))
                        if: kept = 0
                            return: Interpreter\\flows\\memory
                        Memory\\destination_source_count\\copy((cast: (@byte) kept) (cast: (@byte) left) sizeof(StaticValue))
                        if: right != 0
                            Memory\\destination_source_count\\copy((cast: (@byte) (kept + 1U)) (cast: (@byte) right) sizeof(StaticValue))
                        ---
                    if: ''' + folded + '''
                        # `1.0 / 3.0` has no exact decimal: the C of the translator computes it in double, and so does this
                        if: kept = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "an operation with no value")
                        Memory\\destination_source_count\\copy((cast: (@byte) left) (cast: (@byte) kept) sizeof(StaticValue))
                        if: right != 0
                            Memory\\destination_source_count\\copy((cast: (@byte) right) (cast: (@byte) (kept + 1U)) sizeof(StaticValue))
                        Memory\\address\\free(kept)
                        return: computed_floating()
                    if: kept != 0
                        Memory\\address\\free(kept)
                    return: Interpreter\\flows\\next
'''
s = s[:a] + new + s[b:]
# the step of a value of a library's TYPE (where the file has it): its sign is made outside the arena too
if 'sign_bytes :[64]byte' in s:
    old_a = '''                        sign_bytes :[64]byte
                        step_sign :@ExpressionSign (cast: (@ExpressionSign) @sign_bytes[0])
'''
    assert s.count(old_a) == 1
    s = s.replace(old_a, '''                        step_sign :@ExpressionSign (cast: (@ExpressionSign) Memory\\count_size\\allocate(1U sizeof(ExpressionSign)))
                        if: step_sign = 0
                            return: Interpreter\\flows\\memory
''')
    old_b = '                        stepping := Interpreter\\state_sign_left_right_result_to_int\\applied(state step_sign stands one state\\answer)\n'
    assert s.count(old_b) == 1
    s = s.replace(old_b, old_b + '                        Memory\\address\\free(step_sign)\n')
open(sys.argv[1], 'w', encoding='utf-8').write(s)

if sys.argv[2] != '-':
    s = open(sys.argv[2], encoding='utf-8').read()
    # the field of a floating value: `floated` since the word `real` became a TYPE, `real` in a file before that
    field = 'floated' if '\\floated' in s else 'real'
    a = s.index('                x_float :float (cast: (float) left\\%s)\n' % field)
    b = s.index('                n :int (cast: (int) right\\magnitude)\n', a)
    s = s[:a] + s[b:]
    a = s.index('                group :[32]char\n')
    b = s.index('                value :ldouble (cast: (ldouble) 0)\n', a)
    new = '''                # what the method is handed stands outside the arena of the Thread: the base, the exponent, the result and the count, two addresses and the name of the group
                # the name of the group: the TYPE's word with `case_` before it or `_real` after it, and its zero
                named :size_t Memory\\text\\measure(type_name) + 6U
                room :@byte (cast: (@byte) Memory\\count_size\\allocate(1U 4U * sizeof(ldouble) + 2U * sizeof(@) + named))
                if: room = 0
                    return: Interpreter\\flows\\memory
                made :@byte room + 2U * sizeof(ldouble)
                actuals :@@ (cast: (@@) (room + 4U * sizeof(ldouble)))
                group :@char (cast: (@char) (room + 4U * sizeof(ldouble) + 2U * sizeof(@)))
                if: single != 0
                    x_float :@float (cast: (@float) room)
                    e_float :@float (cast: (@float) (room + sizeof(ldouble)))
                    x_float@ := (cast: (float) left\\floated)
                    e_float@ := (cast: (float) right\\floated)
                else:
                    if: double_of != 0
                        x_double :@double (cast: (@double) room)
                        e_double :@double (cast: (@double) (room + sizeof(ldouble)))
                        x_double@ := (cast: (double) left\\floated)
                        e_double@ := (cast: (double) right\\floated)
                    else:
                        x_long :@ldouble (cast: (@ldouble) room)
                        e_long :@ldouble (cast: (@ldouble) (room + sizeof(ldouble)))
                        x_long@ := left\\floated
                        e_long@ := right\\floated
                    ---
                @char: method := "run"
                if: floating_exponent != 0
                    c.snprintf(group named "%s_real" type_name)
                else:
                    c.snprintf(group named "case_%s" type_name)
                    method := "by"
                actuals[0] := (cast: (@) room)
                actuals[1] := (cast: (@) (room + sizeof(ldouble)))
                if: floating_exponent = 0
                    exponent :@int (cast: (@int) (room + 3U * sizeof(ldouble)))
                    exponent@ := n
                    actuals[1] := (cast: (@) exponent)
                flow :int InterpreterNumbers\\state_module_group_method\\called(state "Power" group method actuals made)
                if: flow != Interpreter\\flows\\next
                    Memory\\address\\free(room)
                    return: flow
'''
    s = s[:a] + new.replace('\\floated', '\\' + field) + s[b:]
    s = s.replace('((cast: (@float) @made[0]))@', '((cast: (@float) made))@').replace('((cast: (@double) @made[0]))@', '((cast: (@double) made))@').replace('((cast: (@ldouble) @made[0]))@', '((cast: (@ldouble) made))@')
    tail = '                result\\' + field + ' := value\n                return: Interpreter\\flows\\next\n'
    assert s.count(tail) == 1
    s = s.replace(tail, '                result\\' + field + ' := value\n                Memory\\address\\free(room)\n                return: Interpreter\\flows\\next\n')
    assert '@made[0]' not in s.split('powered:')[1].split('arena_value_words_words_to_ref_char')[0]
    open(sys.argv[2], 'w', encoding='utf-8').write(s)
print("edited")
