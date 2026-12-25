# apply.py KERNELFOLDER: the method handed to a run of the interpreter is interpreted; what it calls goes to machine code where it has a row, and so does the method of a letter. interpreter.lm2, exchange.lm2, layout.lm2, by words
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==1,(f,T[f].count(o),o[:100]); T[f]=T[f].replace(o,w); N[f]+=1
lay('interpreter.lm2','''                    # a method that the running program holds compiled is called by its row, with the places described just now as its actuals
                    if: flow = Interpreter\\flows\\next
''','''                    # a method that the running program holds compiled is called by its row, with the places described just now as its actuals; the one that was handed to this run is interpreted
                    # (LMX_semantics 15.5.1 and :1553: the run starts in the interpreter, which calls native methods where they exist)
                    if: flow = Interpreter\\flows\\next && (caller != 0 || state\\lettered != 0)
''')
lay('interpreter.lm2','''            payload :@@KernelLmx 0
            return: int
            run:
                rule@ := 0
''','''            payload :@@KernelLmx 0
            # 1 where the method is that of a letter to an interpreted Thread: it is called as any other, by its machine code where it has one
            letter :int 0
            return: int
            run:
                rule@ := 0
''')
lay('interpreter.lm2','''                state\\within := (cast: (int) (arena\\interpreted > 1))
''','''                state\\within := (cast: (int) (arena\\interpreted > 1))
                state\\lettered := letter
''')
lay('layout.lm2','''        InterpreterState:
''','''        InterpreterState:
            # 1 where the first method of the run is that of a letter
            lettered :int
''')
lay('exchange.lm2','''run(arena group method inputs value @rule 1 thrown)
''','''run(arena group method inputs value @rule 1 thrown 1)
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
