# apply.py KERNELFOLDER: the list of the outer names of a method is kept over a call of machine code, and read anew only where the graph has changed. interpreter.lm2, layout.lm2; over ../through
import sys,os
def read(n): return open(os.path.join(sys.argv[1],n),encoding='utf-8').read()
def write(n,t): open(os.path.join(sys.argv[1],n),'w',encoding='utf-8').write(t)
def lay(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:110]); return t.replace(o,n)
L=read('layout.lm2')
L=lay(L,'''            slots :@@
            labels :@@
            count :size_t, room :size_t
        InterpreterState:
''','''            slots :@@
            labels :@@
            count :size_t, room :size_t
            # what the list was read from: the print of the cells, and that of their names, with the count of the names bound in the arena when it was taken; and the age of the run at which
            # both were last found to stand
            binds :size_t
            print :ulonglong
            named :ulonglong
            age :size_t
        InterpreterState:
''')
L=lay(L,'''            # the top of the graph of the Thread that began this run:''','''            # how many calls of machine code have come back: each may have changed the graph (Interpreter state_heads_to_int aged)
            age :size_t
            # the top of the graph of the Thread that began this run:''')
write('layout.lm2',L)
t=read('interpreter.lm2')
t=lay(t,'''                    # what a method called so may have changed in the graph is read again
                    Interpreter\\state_heads_to_int\\dropped(state)
''','''                    # what a method called so may have changed in the graph is read again
                    Interpreter\\state_heads_to_int\\aged(state)
''')
t=lay(t,'''        state_heads_to_int:
            state :@InterpreterState
            return: int
''','''        state_heads_to_int:
            state :@InterpreterState
            return: int
            # A call of machine code has come back: no list is taken as it stands before it is compared with the graph (state_group_method_to_ref_InterpreterHead found)
            aged:
                state\\age := state\\age + 1U
                return: 0
''')
t=lay(t,'''                if: head != 0 && head\\cells = method\\storage && head\\length = length(method)
                    return: head
''','''                print :ulonglong 0ULL
                if: head != 0 && head\\cells = method\\storage && head\\length = length(method)
                    if: head\\age = state\\age
                        return: head
                    print := Interpreter\\arena_group_method_named_to_ulonglong\\printed(state\\arena group method 0)
                    if: print = head\\print
                        # while nothing is bound in the arena, no cell has another name; else the names themselves are asked
                        if: head\\binds != state\\arena\\binds && Interpreter\\arena_group_method_named_to_ulonglong\\printed(state\\arena group method 1) = head\\named
                            head\\binds := state\\arena\\binds
                        if: head\\binds = state\\arena\\binds
                            head\\age := state\\age
                            return: head
                        ---
                    ---
''')
t=lay(t,'''                head\\count := 0U
                if: Interpreter\\state_group_method_code_head_to_int\\gathered(state group method method head) != 0
                    return: 0
                return: head
        ---
''','''                head\\count := 0U
                head\\binds := state\\arena\\binds
                head\\print := Interpreter\\arena_group_method_named_to_ulonglong\\printed(state\\arena group method 0)
                head\\named := Interpreter\\arena_group_method_named_to_ulonglong\\printed(state\\arena group method 1)
                head\\age := state\\age
                if: Interpreter\\state_group_method_code_head_to_int\\gathered(state group method method head) != 0
                    # a list that is not whole is taken by nobody
                    head\\cells := 0
                    return: 0
                return: head
        ---
        # A PRINT OF ALL THAT THE LIST OF A METHOD IS READ FROM: every cell of its code at any depth, and every cell of the levels above it. With named 0 what each holds, and the TYPE of that;
        # with named 1 the name of each. Machine code may put another value into a cell and bind no name, and may bind names elsewhere
        arena_group_method_named_to_ulonglong:
            arena :@KernelArena
            group :@KernelLmx
            method :@KernelLmx
            named :int
            return: ulonglong
            printed:
                sum :ulonglong Interpreter\\arena_code_deep_named_sum_to_ulonglong\\added(arena method 1 named 14695981039346656037ULL)
                here :@KernelLmx group\\parent
                while: here != 0
                    sum := Interpreter\\arena_code_deep_named_sum_to_ulonglong\\added(arena here 0 named sum)
                    here := here\\parent
                return: sum
        ---
        arena_code_deep_named_sum_to_ulonglong:
            arena :@KernelArena
            code :@KernelLmx
            deep :int
            named :int
            sum :ulonglong
            return: ulonglong
            added:
                cells :@@ (cast: (@@) code\\storage)
                told :ulonglong ((sum ^ (cast: (ulonglong) (cast: (uintptr_t) cells))) * 1099511628211ULL ^ (cast: (ulonglong) length(code))) * 1099511628211ULL
                structure :@KernelLmx Types\\arena_to_ref_lmx\\structure(arena)
                at :size_t 0U
                while: at < length(code)
                    if: named != 0
                        told := (told ^ (cast: (ulonglong) (cast: (uintptr_t) Names\\arena_slot\\lookup(arena cells + at)))) * 1099511628211ULL
                    else:
                        told := (told ^ (cast: (ulonglong) (cast: (uintptr_t) cells[at]))) * 1099511628211ULL
                    if: cells[at] != 0
                        of :@KernelLmx Records\\value\\type_of((cast: (@byte) cells[at]))
                        if: named = 0
                            told := (told ^ (cast: (ulonglong) (cast: (uintptr_t) of))) * 1099511628211ULL
                        if: deep != 0 && of = structure
                            told := Interpreter\\arena_code_deep_named_sum_to_ulonglong\\added(arena (cast: (@KernelLmx) cells[at]) 1 named told)
                    at := at + 1U
                return: told
        ---
''')
t=lay(t,'''                state\\head_count := 0U
                state\\head_room := 0U
''','''                state\\head_count := 0U
                state\\head_room := 0U
                state\\age := 0U
''')
# each word of the code is searched for once: one that no outer level bears stands in the list with no slot
t=lay(t,'''                        if: listed = 0 && Interpreter\\arena_code_name_to_int\\declared(arena method label) = 0
                            record :@@ 0
                            here :@KernelLmx group\\parent
                            while: here != 0 && record = 0
''','''                        if: listed = 0
                            record :@@ 0
                            here :@KernelLmx group\\parent
                            if: Interpreter\\arena_code_name_to_int\\declared(arena method label) != 0
                                here := 0
                            while: here != 0 && record = 0
''')
t=lay(t,'''                            if: record != 0
                                if: head\\count = head\\room
''','''                            if: label != 0
                                if: head\\count = head\\room
''')
t=lay(t,'''                    label :@KernelLmx (cast: (@KernelLmx) head\\labels[at])
                    if: Interpreter\\state_name_to_ref_ref\\visible(state label) = 0
''','''                    label :@KernelLmx (cast: (@KernelLmx) head\\labels[at])
                    if: head\\slots[at] = 0
                        at := at + 1U
                        continue
                    if: Interpreter\\state_name_to_ref_ref\\visible(state label) = 0
''')
write('interpreter.lm2',t); print('layout.lm2 2, interpreter.lm2 8')
