# apply.py KERNELFOLDER: the address of a method that goes where its TYPE is lost (a cast to `@`, a place or a field of `@`) is its machine code in the interpreter, or refused. interpreter.lm2; over ../signatures
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''        state_type_value_to_ref_byte:
            state :@InterpreterState
            type :@KernelLmx
            value :@StaticValue
            return: @byte
''','''        # A METHOD'S ADDRESS WHERE ITS TYPE IS LOST. In the interpreter `@(G\\\\take)` is the node of the graph; whoever takes it as `@`, `@byte` or a field of such a TYPE may be compiled
        # code, which calls it. The address that goes there: the method's machine code; -1 where the running program holds none; 0 where the value is no method's address or
        # the TYPE still says what it is, and the value goes as it stands
        state_type_value_to_longlong:
            state :@InterpreterState
            type :@KernelLmx
            value :@StaticValue
            return: longlong
            bare:
                if: value\\magnitude = 0ULL || Interpreter\\state_type_to_ref_lmx_record\\described(state value\\type) = 0
                    return: 0LL
                if: Interpreter\\state_type_to_int\\header(state type) != 0 || Interpreter\\state_type_to_ref_lmx_record\\described(state type) != 0
                    return: 0LL
                node :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) value\\magnitude))
                # the TYPE of the pointer decides, not what the node holds: `@KernelLmx` is a pointer to a node of a graph and stays one, whatever stands there (a program that walks a graph);
                # the TYPE of `@(G\\take)` is that very method, and a signature is the TYPE of a pointer to a method
                if: Interpreter\\state_type_to_int\\header(state value\\type) != 0
                    return: 0LL
                if: Interpreter\\state_type_to_ref_lmx_record\\signature(state value\\type) = 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state value\\type) != node
                    return: 0LL
                if: Arena\\arena_address\\held_value(state\\arena (cast: (@byte) node)) = 0 || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0LL
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0LL
                code :@ Interpreter\\arena_method_to_ref\\coded(state\\arena node)
                if: code = 0
                    # a node that the running program holds no machine code of is a method where it holds a statement and no method below it (the translator's own test); the address of
                    # a Structure goes as it stands
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena (cast: (@@) @node)) = 0 || Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @node)) != 0
                        return: 0LL
                    return: -1LL
                return: (cast: (longlong) (cast: (uintptr_t) code))
        ---
        state_type_value_to_ref_byte:
            state :@InterpreterState
            type :@KernelLmx
            value :@StaticValue
            return: @byte
'''.replace('\\\\\\\\','\\\\').replace('\\\\','\\'))
lay('''                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                    return: Records\\arena_description_source\\write(arena type @address)
''','''                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state type value)
                    if: lost = -1LL
                        return: 0
                    if: lost != 0LL
                        address := (cast: (uintptr_t) lost)
                    return: Records\\arena_description_source\\write(arena type @address)
''')
lay('''                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    answer\\type := kind
                    return: Interpreter\\flows\\next
''','''                if: Interpreter\\state_type_to_int\\pointered(state kind) != 0
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)
                    if: lost = -1LL
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of a method that has no machine code here cannot go where its TYPE is lost")
                    if: lost != 0LL
                        answer\\magnitude := (cast: (ulonglong) lost)
                    answer\\type := kind
                    return: Interpreter\\flows\\next
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
