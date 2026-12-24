# apply.py KERNELFOLDER: a pointer to a method by its signature (`less :@S @(G\take)`, `less(a := 1, b := 2)`) and the address of a Structure in a place `@KernelLmx`, in the interpreter. interpreter.lm2; over ../records
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                any :@KernelLmx Types\\arena_to_ref_lmx\\pointer(state\\arena)
                if: place = any || given = any
                    return: 1
''','''                any :@KernelLmx Types\\arena_to_ref_lmx\\pointer(state\\arena)
                if: place = any || given = any
                    return: 1
                # `@KernelLmx` is the header that every Structure has: the address of any of them is one, and the other way
                if: (Interpreter\\state_type_to_int\\header(state place) != 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state given) != 0) || (Interpreter\\state_type_to_int\\header(state given) != 0 && Interpreter\\state_type_to_ref_lmx_record\\described(state place) != 0)
                    return: 1
                # a place of a signature takes a method with as many inputs as the signature has
                if: Interpreter\\state_type_to_ref_lmx_record\\signature(state place) != 0
                    method :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\described(state given)
                    if: method = 0 || method\\parent = 0
                        return: 0
                    wanted :size_t Interpreter\\state_group_label_to_size_t\\inputs(state Interpreter\\state_type_to_ref_lmx_record\\signature(state place) 0)
                    return: (cast: (int) (wanted = Interpreter\\state_group_label_to_size_t\\inputs(state method\\parent 0)))
''')
lay('''            # 1 where a pointer to the TYPE steps from one to the next by its bytes''','''            # 1 where the TYPE is `@KernelLmx`, a pointer to the header of a Structure, by the registry of C or as `lmx`
            header:
                if: pointered() = 0
                    return: 0
                pointing :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                if: (cast: (@KernelLmx) (pointing\\target)@) = Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 1
                owner :@KernelLmx Interpreter\\state_type_to_ref_lmx_record\\registered(state type)
                return: (cast: (int) (owner != 0 && Printer\\arena_name_word\\equals(state\\arena Names\\arena_address\\lookup(state\\arena (cast: (@) owner)) "KernelLmx") != 0))
            # 1 where a pointer to the TYPE steps from one to the next by its bytes''')
lay('''            registered:
                arena :@KernelArena state\\arena
''','''            # the Structure of the source that a pointer of the TYPE aims at, whatever it is; 0 where it aims at no Structure
            described:
                if: Interpreter\\state_type_to_int\\pointered(state type) = 0
                    return: 0
                pointer :@KernelTypeFields (cast: (@KernelTypeFields) type\\storage)
                aimed :@KernelLmx (cast: (@KernelLmx) (pointer\\target)@)
                if: aimed = 0 || aimed = Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                of_aimed :@KernelTypeFields (cast: (@KernelTypeFields) aimed\\storage)
                if: of_aimed\\family != Types\\arena_to_ref_lmx\\structure(state\\arena) || of_aimed\\target = 0
                    return: 0
                return: (cast: (@KernelLmx) (of_aimed\\target)@)
            # the signature that a pointer of the TYPE aims at: a Structure that gives inputs and a `return:`; 0 where it aims at anything else
            signature:
                shape :@KernelLmx described()
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: shape = 0 || walking = 0 || Walk\\state_group_to_int\\declares_result(walking shape) = 0
                    return: 0
                return: shape
            registered:
                arena :@KernelArena state\\arena
''')
lay('''                # `linear(x)` is x where the program has no method of that name visible''','''                # a call through a place that holds the address of a method, `less(a b)`: the method is what it holds, the labels are those of the signature
                labels :@KernelLmx 0
                if: callee = 0 && Printer\\arena_name_word\\equals(arena word "\\\\") = 0
                    held_at :@@ Interpreter\\state_name_to_ref_ref\\visible(state word)
                    if: held_at != 0 && held_at@ != 0
                        labels := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) held_at@)))
                    if: labels != 0
                        standing :int Interpreter\\state_from_found_to_int\\needed(state state\\frame held_at)
                        if: standing != Interpreter\\flows\\next
                            return: standing
                        aimed_method :@byte (cast: (@byte) ((cast: (@@) held_at@))[0])
                        if: aimed_method = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a call through a null pointer")
                        if: Arena\\arena_address\\held_value(arena aimed_method) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                        if: Records\\value\\type_of(aimed_method) != Types\\arena_to_ref_lmx\\structure(arena)
                            return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                        callee := (cast: (@KernelLmx) aimed_method)
                # `linear(x)` is x where the program has no method of that name visible''')
lay('''                        flow := Interpreter\\state_group_label_to_int\\placed(state callee\\parent label inputs next present @ordered @target)
''','''                        named_in :@KernelLmx callee\\parent
                        if: labels != 0
                            named_in := labels
                        flow := Interpreter\\state_group_label_to_int\\placed(state named_in label inputs next present @ordered @target)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
