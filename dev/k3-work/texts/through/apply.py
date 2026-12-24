# apply.py KERNELFOLDER: a call inside of a path, `a\f(x)\field`, `f(x)\field`, `(a\f(x))\field`, over records of the registry of C. interpreter.lm2; over ../heads
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n,c=1):
    global t,k
    assert t.count(o)==c,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
# the second half of a call, its callee found, is a method of its own
a='                cells :@@ (cast: (@@) actuals\\storage)\n                count :size_t length(actuals)\n                from :size_t state\\top\n'
assert t.count(a)==1; i=t.index(a)
e='                Memory\\address\\free(present)\n                state\\top := from\n                return: flow\n'
assert t.count(e)==1; j=t.index(e)+len(e); half=t[i:j]
t=t[:i]+'                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals labels)\n'+t[j:]; k+=1
o='        # the bytes from one to the next of the TYPE: a pointer\'s,'
lay(o,'''        # the call of a method that is found: the actuals are computed, each takes its input, and the method is entered. labels: the group whose names the actuals may give, 0 where it is the callee's own
        state_callee_actuals_labels_to_int:
            state :@InterpreterState
            callee :@KernelLmx
            actuals :@KernelLmx
            labels :@KernelLmx
            return: int
            handed:
                arena :@KernelArena state\\arena
'''+half+'''        ---
        # a call that is a step of a path, `a\\f(x)\\field`: the step number last of holder is a Frame with the actuals, the steps before it lead to the method. Its result into state\\answer
        state_holder_last_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            last :size_t
            return: int
            called:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                named :@KernelLmx Names\\arena_slot\\lookup(arena steps + last)
                callee :@KernelLmx 0
                if: last = 0U
                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state named)
                else:
                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i < last
                        base := Interpreter\\state_base_step_to_ref_lmx\\reached(state base steps + i)
                        i := i + 1U
                    if: base != 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base named)
                if: callee = 0 || callee\\parent = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call of what is not one method of the program is not interpreted yet")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee (cast: (@KernelLmx) steps[last]) 0)
            # the number of the step of holder that is a call and has steps after it, the last such; length(holder) where there is none
            standing:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) holder\\storage)
                at :size_t length(holder)
                while: at > 1U
                    at := at - 1U
                    if: Printer\\arena_place\\field(arena steps + at - 1U) = Printer\\field\\frame && Interpreter\\state_slot_to_int\\fronted(state steps + at - 1U) = 0 && Interpreter\\state_slot_to_int\\subscript(state steps + at - 1U) = 0
                        return: at - 1U
                return: length(holder)
        ---
'''+o)
# `standing` answers a count of steps
lay('''        state_holder_last_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            last :size_t
            return: int
''','''        state_holder_last_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            last :size_t
            return: int
''')
i=t.index('            # the number of the step of holder that is a call and has steps after it'); j=t.index('        ---\n',i); s=t[i:j]
t=t[:i]+'        ---\n        state_holder_to_size_t:\n            state :@InterpreterState\n            holder :@KernelLmx\n            return: size_t\n'+s+t[j:]; k+=1
# the steps after the first may begin later
lay('''            kind :@KernelLmx
            itself :int
            return: int
            walked:
''','''            kind :@KernelLmx
            itself :int
            # the number of the first step to go
            onward :size_t
            return: int
            walked:
''')
i=t.index('                direct :int itself\n                i :size_t 1U\n'); t=t.replace('                direct :int itself\n                i :size_t 1U\n','                direct :int itself\n                i :size_t onward\n',1); k+=1
import re
q='Interpreter\\state_holder_place_type_itself_to_int\\walked('
parts=t.split(q); out=parts[0]
for r in parts[1:]:
    d=1; m=0
    while d:
        d+= {'(':1,')':-1}.get(r[m],0); m+=1
    out+=q+r[:m-1]+' 1U)'+r[m:]
assert len(parts)>3; t=out; k+=1
# the path itself
lay('''                if: length(holder) < 2U || Interpreter\\state_slot_to_int\\fronted(state steps) != 0
                    return: apart
''','''                if: length(holder) < 2U || Interpreter\\state_slot_to_int\\fronted(state steps) != 0
                    return: apart
                through :size_t Interpreter\\state_holder_to_size_t\\standing(state holder)
                if: through < length(holder)
                    came :int Interpreter\\state_holder_last_to_int\\called(state holder through)
                    if: came != Interpreter\\flows\\next
                        return: came
                    given :uintptr_t (cast: (uintptr_t) state\\answer\\magnitude)
                    given_as :@KernelLmx state\\answer\\type
                    if: Interpreter\\state_type_to_ref_lmx_record\\registered(state given_as) = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path through a call that gives no pointer to a record of C is not interpreted yet")
                    return: Interpreter\\state_holder_place_type_itself_to_int\\walked(state holder (cast: (@byte) @given) given_as 0 through + 1U)
''')
lay('''                    # a cast is told by its head before anything is computed: another expression is left to who reads such a path
                    if: length(only) != 1U || Printer\\arena_place\\field(arena inside) != Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inside) "cast") = 0
                        return: -1
''','''                    # a cast and a call are told before anything is computed: another expression is left to who reads such a path
                    if: length(only) != 1U || Printer\\arena_place\\field(arena inside) != Printer\\field\\frame
                        return: -1
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena inside) "cast") = 0 && Interpreter\\state_slot_to_int\\calling(state inside) = 0
                        return: -1
''')
lay('''            # whether the cell at slot is `( … )[i]`, an index after an expression in a group''','''            # whether the cell at slot is a call, `f(x)` or a path whose last step is one, `a\\f(x)`
            calling:
                arena :@KernelArena state\\arena
                if: Builder\\list_place_to_int\\cell(state\\list slot) = Builder\\cells\\call
                    return: 1
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: named = 0 || Printer\\arena_name_word\\equals(arena named "\\\\") = 0
                    return: 0
                way :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(way) < 2U
                    return: 0
                return: (cast: (int) (Printer\\arena_place\\field(arena (cast: (@@) way\\storage) + length(way) - 1U) = Printer\\field\\frame))
            # whether the cell at slot is `( … )[i]`, an index after an expression in a group''')
# the marks that the reader sets behind a text with braces are no actuals
lay("""                    # a disabled argument, `#(…)` or `#f(…)`, is no argument (the translator's own question)
""","""                    marked :int Printer\\arena_place\\field(arena cells + at)
                    if: marked = Printer\\field\\comment || marked = Printer\\field\\skip || marked = Printer\\field\\mark || marked = Printer\\field\\string_mark
                        at := at + 1U
                        continue
                    # a disabled argument, `#(…)` or `#f(…)`, is no argument (the translator's own question)
""")
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
