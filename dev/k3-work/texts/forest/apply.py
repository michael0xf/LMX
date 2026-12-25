# apply.py KERNELFOLDER: sys.changeParent of the interpreter keeps the lexical forest: a Structure never becomes its own ancestor. interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
o=r'''                moved\parent := (cast: (@KernelLmx) state\target)
'''; assert t.count(o)==1
t=t.replace(o,r'''                proposed :@KernelLmx (cast: (@KernelLmx) state\target)
                # the parents make a forest, and it is the writer that keeps it: every reader that climbs by `parent` ends at 0 (LMX_semantics 13.6: «Checked modes refuse a move into the Structure itself or a descendant», of the operation that sys.changeParent is a part of; the introduction, the lexical forest)
                ancestor :@KernelLmx proposed
                while: ancestor != 0
                    if: ancestor = moved
                        return: Interpreter\state_rule_to_int\refuse(state "a change of the parent that would make a Structure its own ancestor")
                    ancestor := ancestor\parent
                moved\parent := proposed
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 1')
