# apply.py KERNELFOLDER: the refusal of a method's address without machine code names the method, wherever its TYPE is lost. interpreter.lm2; over ../zero
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
lay('''                    if: UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena (cast: (@@) @node)) = 0 || Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @node)) != 0
                        return: 0LL
                    return: -1LL
''','''                    if: UnitDeclarations\\arena_slot_to_int\\is_method(state\\arena (cast: (@@) @node)) = 0 || Unit\\state_slot_to_int\\holds_method(walking (cast: (@@) @node)) != 0
                        return: 0LL
                    # these words stand, whatever the place that asked says after them (state library_rule)
                    said :@char (cast: (@char) Memory\\count_size\\allocate(256U 1U))
                    called :@KernelLmx Names\\arena_address\\lookup(state\\arena (cast: (@) node))
                    if: said != 0 && called != 0 && length(called) < 100U
                        c.snprintf(said 256U "the running program holds no machine code of a method whose address is taken as `@`: %.*s" (cast: (int) length(called)) (cast: (@char) called\\storage))
                        kept :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena said Memory\\text\\measure(said) + 1U)
                        if: kept != 0
                            state\\library_rule := (cast: (@char) kept\\storage)
                    Memory\\address\\free(said)
                    return: -1LL
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
