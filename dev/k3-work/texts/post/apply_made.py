# apply_made.py KERNELFOLDER: `sys.thread(@S)` in a method that the interpreter runs; interpreter (one statement), interpreter_post; after apply_several.py
import sys,os
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:100]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('interpreter.lm2',[("""                if: Printer\\arena_name_word\\equals(arena word "sys.endturn") != 0 && length(holder) = 0U
""","""                if: Printer\\arena_name_word\\equals(arena word "sys.thread") != 0 && length(holder) = 1U
                    return: InterpreterPost\\state_holder_to_int\\made(state holder)
                if: Printer\\arena_name_word\\equals(arena word "sys.endturn") != 0 && length(holder) = 0U
""")])
lay('interpreter_post.lm2',[("""        lmx:
            part :@KernelLmx
""","""        state_holder_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            return: int
            # `sys.thread(@S)`: a Thread whose graph is a copy of the Structure S of this Thread's graph; the one that runs is its maker. The value is the reference to it, 0 where it could not be made
            made:
                arena :@KernelArena state\\arena
                if: arena != Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.thread outside of the turn of a Thread")
                flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
                if: flow != Interpreter\\flows\\next
                    return: flow
                answer :@StaticValue state\\answer
                aimed :@KernelLmx 0
                if: Interpreter\\state_type_to_int\\pointered(state answer\\type) != 0
                    aimed := Walk\\arena_type_to_ref_lmx\\target(arena answer\\type)
                graph :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) answer\\magnitude))
                if: aimed = 0 || graph = 0 || answer\\type = Types\\arena_to_ref_lmx\\thread_pointer(arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.thread takes the address of a Structure")
                if: Walk\\arena_type_to_int\\structure(arena aimed) = 0 && Walk\\arena_type_to_int\\link(arena aimed) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "sys.thread takes the address of a Structure")
                thread :@KernelLmx Thread\\made_to_ref_lmx\\of(graph)
                answer\\state := Static\\states\\known
                answer\\negative := 0
                answer\\floating := 0
                answer\\exponent := 0
                answer\\type := Types\\arena_to_ref_lmx\\thread_pointer(arena)
                answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) thread))
                return: Interpreter\\flows\\next
        ---
        lmx:
            part :@KernelLmx
""")])
