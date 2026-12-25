# apply.py KERNELFOLDER: the address of a place declared with no value may be taken, and what is written by it is read. interpreter.lm2; over 201 (72a6c2f31), after ../number and ../context
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:120]); t=t.replace(o,n); k+=1
lay('''            # the place is written: its initial value is never made
            written:
''','''            # the address of a place that holds nothing is taken: whoever has it may write there, machine code too, and the mark can no longer say that the place is empty
            lent:
                owned :@InterpreterFrame Interpreter\\frame_found_to_ref_InterpreterFrame\\linked(from found)
                if: owned = 0
                    owned := from
                while: owned != 0
                    of_owned :@@ (cast: (@@) owned\\places\\storage)
                    each :size_t 0U
                    while: each < owned\\used
                        if: of_owned + each = found && owned\\unmade[each] = 3
                            owned\\unmade[each] := 0
                        each := each + 1U
                    owned := owned\\parent
                return: Interpreter\\flows\\next
            # the place is written: its initial value is never made
            written:
''')
i=t.index('"the address of what is no place of an activation is not interpreted yet"')
o='                ready :int Interpreter\\state_from_found_to_int\\needed(state state\\frame found)\n'
j=t.index(o,i); assert j-i<2500,j-i
t=t[:j]+'                Interpreter\\state_from_found_to_int\\lent(state state\\frame found)\n'+t[j:]; k+=1
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
