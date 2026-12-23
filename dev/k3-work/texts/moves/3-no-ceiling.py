# no ceiling on the depth of `throws: copy(...)` nor on the calls a value goes through: a ring is told by meeting the same method again
import sys
D=sys.argv[1]+'/'
def rd(n): return open(D+n,encoding='utf-8',newline='').read()
def wr(n,t): open(D+n,'w',encoding='utf-8',newline='').write(t)
def sub(t,o,n,c=1):
    assert t.count(o)==c,(t.count(o),o[:150]); return t.replace(o,n)
l=rd('layout.lm2')
l=sub(l,"        # the names of the failures that a method declares, in the order of its `throws:` (Walk state_method_faults_to_int); depth is the lists that are being read\n","""        # a method that is being looked at, a local of the look, and the one it was reached from: a look that meets a method of its own chain has gone round a ring
        FailureVisit:
            method :@KernelLmx
            above :@FailureVisit
        # the names of the failures that a method declares, in the order of its `throws:` (Walk state_method_faults_to_int); visits are the methods whose lists are being read
""")
l=sub(l,"            count :size_t, room :size_t\n            depth :int\n","            count :size_t, room :size_t\n            visits :@FailureVisit\n")
l=sub(l,", 0 where none was made, and how deep the search for the TYPE of a value has gone\n            fault_serial :size_t, fault_depth :int\n",", 0 where none was made, and the methods through which the search for the TYPE of a value has gone\n            fault_serial :size_t, fault_visits :@FailureVisit\n")
wr('layout.lm2',l)
t=rd('walk.lm2')
t=sub(t,"        state_method_faults_to_int:\n","""        visits_method_to_int:
            visits :@FailureVisit
            method :@KernelLmx
            return: int
            # whether the method stands in the chain of those that are being looked at
            met:
                at :@FailureVisit visits
                while: at != 0
                    if: at\\method = method
                        return: 1
                    at := at\\above
                return: 0
        ---
        state_method_faults_to_int:
""")
t=sub(t,"""            listed:
                arena :@KernelArena state\\arena
                faults\\depth := faults\\depth + 1
                if: faults\\depth > 64
                    return: Walk\\state_form_to_int\\note(state "throws list (a list that copies itself)")
""","""            listed:
                if: Walk\\visits_method_to_int\\met(faults\\visits method) != 0
                    return: Walk\\state_form_to_int\\note(state "throws list (a list that copies itself)")
                here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                here\\method := method
                here\\above := faults\\visits
                faults\\visits := @here
                outcome :int Walk\\state_method_faults_to_int\\read_list(state method faults)
                faults\\visits := here\\above
                return: outcome
            read_list:
                arena :@KernelArena state\\arena
""")
t=sub(t,"                faults\\depth := faults\\depth - 1\n","")
t=sub(t,"""                if: state\\fault_depth > 32
                    return: 0
""","""                # a call that leads back to a method of the chain brings no value that the chain does not have
                if: Walk\\visits_method_to_int\\met(state\\fault_visits method) != 0
                    return: 0
                here :c.FailureVisit sys.c\\zero(c.FailureVisit)
                here\\method := method
                here\\above := state\\fault_visits
""")
t=sub(t,"                state\\fault_depth := state\\fault_depth + 1\n","                state\\fault_visits := @here\n")
t=sub(t,"                state\\fault_depth := state\\fault_depth - 1\n","                state\\fault_visits := here\\above\n")
wr('walk.lm2',t); print('applied')
