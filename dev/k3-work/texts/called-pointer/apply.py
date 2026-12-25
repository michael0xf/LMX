# apply.py KERNELFOLDER: `held(2, 3)` reads the place `held`, a pointer to a method, in the interpreter. interpreter.lm2, one place, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
o='''                callee :@KernelLmx 0
                if: word != 0 && what = Builder\\cells\\call
                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)
'''
assert t.count(o)==1,t.count(o)
t=t.replace(o,'''                callee :@KernelLmx 0
                # a call by the name of a place, which holds the address of a method, reads that place
                if: word = name && word != 0 && what = Builder\\cells\\call
                    return: 1
                if: word != 0 && what = Builder\\cells\\call
                    callee := Interpreter\\state_name_to_ref_lmx\\modeled(state word)
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 1')
