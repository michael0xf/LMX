# apply.py KERNELFOLDER [files]: the places where the interpreter and the translator ask interpreter_numbers.lm2; the file itself is copied beside. interpreter, layout, unit, door
import sys,os,shutil
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        if name=='interpreter.lm2' and t.count(n)==1 and n!=o: continue
        assert t.count(o)==1,(name,t.count(o),o[:120]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
if not only: shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'interpreter_numbers.lm2'),d)
lay('layout.lm2',[('''            # floating 2 (the interpreter): a value of the floating TYPE `type`, in real, rounded to that TYPE
            real :ldouble
''','''            # floating 2 (the interpreter): a value of the floating TYPE `type`, in real, rounded to that TYPE
            real :ldouble
            # floating 3 (the interpreter): a value of the TYPE `type` whose operations a library has, `decimal` (kernel/interpreter_numbers.lm2): its cell, 16 bytes in these two
            cell_low :ulonglong
            cell_high :ulonglong
'''),('''        InterpreterState:
            arena :@KernelArena
''','''        InterpreterState:
            arena :@KernelArena
            # why a library of numbers refused, 0 where none did (kernel/interpreter_numbers.lm2)
            library_rule :@char
''')])
lay('interpreter.lm2',[(r'''                answer :@StaticValue state\answer
                if: Interpreter\state_value_to_int\truth(state answer) = 0
''',r'''                answer :@StaticValue state\answer
                if: answer\floating = 3
                    return: Interpreter\state_rule_to_int\refuse(state "no row for this sign and these TYPEs: decimal")
                if: Interpreter\state_value_to_int\truth(state answer) = 0
'''),(r'''                    answer :@StaticValue state\answer
                    if: Interpreter\state_value_to_int\truth(state answer) = 0
''',r'''                    answer :@StaticValue state\answer
                    if: answer\floating = 3
                        return: Interpreter\state_rule_to_int\refuse(state "no row for this sign and these TYPEs: decimal")
                    if: Interpreter\state_value_to_int\truth(state answer) = 0
'''),(r'''                    if: code = Static\operators\logical_and && Interpreter\state_value_to_int\truth(state left) = 0
''',r'''                    if: left\floating = 3 && (code = Static\operators\logical_and || code = Static\operators\logical_or)
                        return: Interpreter\state_rule_to_int\refuse(state "no row for this sign and these TYPEs: decimal")
                    if: code = Static\operators\logical_and && Interpreter\state_value_to_int\truth(state left) = 0
'''),
(r'''                # a floating result takes an exact literal, an integer or a floating value, as a floating place does
''',r'''                if: InterpreterNumbers\arena_type_to_ref_char\module(state\arena type) != 0
                    taken :int InterpreterNumbers\state_type_value_to_int\placed(state type result)
                    if: taken != Interpreter\flows\next
                        return: taken
                    return: Interpreter\flows\returned
                if: result\floating = 3
                    return: Interpreter\state_rule_to_int\refuse(state "a decimal is not taken by a place that is not a decimal")
                # a floating result takes an exact literal, an integer or a floating value, as a floating place does
'''),(r'''            refuse:
                state\rule := rule
''',r'''            refuse:
                state\rule := rule
                if: state\library_rule != 0
                    state\rule := state\library_rule
'''),(r'''                arena :@KernelArena state\arena
                on_floating :int (cast:''',r'''                arena :@KernelArena state\arena
                # a TYPE that C does not have: its library's method (kernel/interpreter_numbers.lm2)
                if: left\floating = 3 || (right != 0 && right\floating = 3)
                    return: InterpreterNumbers\state_sign_left_right_result_to_int\applied(state sign left right result)
                on_floating :int (cast:'''),
(r'''                if: Interpreter\state_type_to_int\floating(state type) != 0
                    value\state := Static\states\known
''',r'''                if: InterpreterNumbers\arena_type_to_ref_char\module(arena type) != 0
                    return: InterpreterNumbers\type_cell_value_to_int\held(type record value)
                if: Interpreter\state_type_to_int\floating(state type) != 0
                    value\state := Static\states\known
'''),
(r'''                # an integer place takes the address of a pointer as its number, as the compiled program casts it
''',r'''                if: InterpreterNumbers\arena_type_to_ref_char\module(arena type) != 0
                    return: InterpreterNumbers\state_type_record_value_to_int\stored(state type record value)
                if: value\floating = 3
                    return: Interpreter\state_rule_to_int\refuse(state "a decimal is not taken by a place that is not a decimal")
                # an integer place takes the address of a pointer as its number, as the compiled program casts it
'''),
(r'''                    return: Records\arena_description_source\write(arena type @address)
                if: Static\arena_type_to_int\scalar(arena type) = 0''',r'''                    return: Records\arena_description_source\write(arena type @address)
                if: InterpreterNumbers\arena_type_to_ref_char\module(arena type) != 0
                    if: InterpreterNumbers\state_type_value_to_int\placed(state type value) != Interpreter\flows\next
                        return: 0
                    return: Records\arena_description_source\write(arena type @(value\cell_low))
                if: value\floating = 3
                    return: 0
                if: Static\arena_type_to_int\scalar(arena type) = 0''')])
lay('unit.lm2',[('''                state\\callee := 0
                # the code of the root of the program, R0''','''                state\\callee := 0
                # what the interpreter of this program will call by its C: the library of a TYPE that the program writes (kernel/interpreter_numbers.lm2)
                if: state\\r0 != 0
                    if: InterpreterNumbers\\state_root_to_int\\reached(state root) != 0
                        return: 1
                # the code of the root of the program, R0''')])
lay('door.lm2',[(r'''            document:
                count :size_t 0U
                if: record != 0
''',r'''            document:
                # the kernel has no text of a decimal's cell yet (mac-numbers writes it): the agent is told so, and not shown its bytes as an integer
                if: record != 0
                    if: Types\arena_type_to_int\decimal_cell(arena Records\value\type_of(record)) != 0
                        record := 0
                        words := "a value of the TYPE decimal has no text yet"
                count :size_t 0U
                if: record != 0
''')])
