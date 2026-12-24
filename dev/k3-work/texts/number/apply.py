# apply.py KERNELFOLDER: the address of a method made a number, by a cast or by a store, is its machine code, as compiled, or a refusal where the running program holds none. interpreter.lm2; over 201 (72a6c2f31)
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
R='"the address of a method that has no machine code here cannot go where its TYPE is lost"'
lay('''                if: Interpreter\\state_type_to_int\\pointered(state answer\\type) != 0
                    answer\\type := 0
                if: Interpreter\\state_type_to_int\\floating(state kind) != 0
''','''                if: Interpreter\\state_type_to_int\\pointered(state answer\\type) != 0
                    # a number made of the address of a method: that of its machine code, as in the compiled program; `bool` asks only whether it is 0
                    if: Types\\item_to_ref_lmx\\numeric(kind) != Types\\arena_to_ref_lmx\\logical_class(arena)
                        number :longlong Interpreter\\state_type_value_to_longlong\\bare(state kind answer)
                        if: number = -1LL
                            return: Interpreter\\state_rule_to_int\\refuse(state %s)
                        if: number != 0LL
                            answer\\magnitude := (cast: (ulonglong) number)
                    answer\\type := 0
                # any value made a `bool` is 1 where it is not 0 (C99 6.3.1.2)
                if: answer\\floating = 0 && Types\\item_to_ref_lmx\\numeric(kind) = Types\\arena_to_ref_lmx\\logical_class(arena)
                    answer\\magnitude := (cast: (ulonglong) (answer\\magnitude != 0ULL))
                    answer\\negative := 0
                if: Interpreter\\state_type_to_int\\floating(state kind) != 0
'''%R)
lay('''                    return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
                if: Interpreter\\state_type_to_int\\floating(state type) != 0
                    if: Interpreter\\state_value_type_to_int\\placed(state value type) = 0
''','''                    return: Interpreter\\state_rule_to_int\\refuse(state "a write into a place of this TYPE is not interpreted yet")
                if: Interpreter\\state_type_to_int\\pointered(state value\\type) != 0 && Types\\item_to_ref_lmx\\numeric(type) != Types\\arena_to_ref_lmx\\logical_class(arena)
                    number :longlong Interpreter\\state_type_value_to_longlong\\bare(state type value)
                    if: number = -1LL
                        return: Interpreter\\state_rule_to_int\\refuse(state %s)
                    if: number != 0LL
                        value\\magnitude := (cast: (ulonglong) number)
                if: Interpreter\\state_type_to_int\\floating(state type) != 0
                    if: Interpreter\\state_value_type_to_int\\placed(state value type) = 0
'''%R)
# `@(m) = p` where p is a bare `@`: the address of the machine code stands in p, so the other side is asked for its own
lay('''                    said := (cast: (int) (left\\magnitude = right\\magnitude))
                    if: code = Static\\operators\\not_equal
''','''                    ulonglong: left_at := left\\magnitude, right_at := right\\magnitude
                    any :@KernelLmx Types\\arena_to_ref_lmx\\pointer(state\\arena)
                    if: left_at != 0ULL && right_at != 0ULL && (left\\type = any) != (right\\type = any)
                        method_side :@StaticValue left
                        if: left\\type = any
                            method_side := right
                        number :longlong Interpreter\\state_type_value_to_longlong\\bare(state any method_side)
                        if: number = -1LL
                            return: Interpreter\\state_rule_to_int\\refuse(state %s)
                        if: number != 0LL
                            if: method_side = left
                                left_at := (cast: (ulonglong) number)
                            else:
                                right_at := (cast: (ulonglong) number)
                    said := (cast: (int) (left_at = right_at))
                    if: code = Static\\operators\\not_equal
'''%R)
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
