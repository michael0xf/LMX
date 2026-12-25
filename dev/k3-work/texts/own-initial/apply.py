# apply.py KERNELFOLDER: a call in the declared value of a place never asks for that place without end. walk.lm2 and layout.lm2, by words
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:100]); T[f]=T[f].replace(o,w); N[f]+=1
# a Structure of data that stands in the owner is no method, and takes nothing of it
lay('walk.lm2','''                                            found_at := found_at + 1U
''','''                                            found_at := found_at + 1U
                                        # a Structure that holds ready values alone, `S: a :int 1`, is data and takes nothing
                                        if: is_group = 0 && length(found) != 0U
                                            ready :size_t 0U
                                            while: ready < length(found) && (Printer\\arena_place\\field(arena found_cells + ready) = Printer\\field\\record || Printer\\arena_place\\field(arena found_cells + ready) = Printer\\field\\comment)
                                                ready := ready + 1U
                                            if: ready = length(found)
                                                is_group := 1
                                            ---
''')
# a place is not there yet for its own first value (visibility goes back and up)
lay('walk.lm2','''            initial:
                arena :@KernelArena state\\arena
                cell :@@ state\\want_cell
''','''            initial:
                valued :@@ state\\want_cell
                outer :@InitialPlace state\\valuing
                asked_again :@InitialPlace outer
                while: asked_again != 0
                    if: asked_again\\cell = valued
                        state\\wanted := Names\\arena_slot\\lookup(state\\arena valued)
                        return: Walk\\state_rule_to_int\\refuse(state "the declared value of a place needs that place before it has a value")
                    asked_again := asked_again\\outer
                here :@InitialPlace (cast: (@InitialPlace) Memory\\count_size\\allocate(1U sizeof(InitialPlace)))
                if: here = 0
                    return: 2
                here\\cell := valued
                here\\outer := outer
                state\\valuing := here
                came :int Walk\\state_slot_text_to_int\\initial_of_cell(state slot text)
                state\\valuing := outer
                Memory\\address\\free(here)
                return: came
            initial_of_cell:
                arena :@KernelArena state\\arena
                cell :@@ state\\want_cell
''')
lay('layout.lm2','''            c_keys :@LowerText
''','''            c_keys :@LowerText
            # the places whose declared values are being written, the innermost first (Walk state_slot_text_to_int initial)
            valuing :@InitialPlace
''')
lay('layout.lm2','''        InterpreterState:
''','''        InitialPlace:
            cell :@@
            outer :@InitialPlace
        InterpreterState:
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
