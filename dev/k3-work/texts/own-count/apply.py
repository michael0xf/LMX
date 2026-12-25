# apply.py KERNELFOLDER: the row that the arena holds for a method may be named `address`: its machine code is known by its address, and a call of it is interpreted. interpreter.lm2; over 509167264 (the files of 203)
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read()
i=t.index('            coded:\n'); o='''                if: Names\\arena_slot\\lookup(arena cells) = 0 || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells) "row") = 0
                    return: 0
'''
j=t.index(o,i); assert j-i<900 and t.count(o)==1
t=t[:j]+'''                # {row N}, or {address N} where who prepared the run gives the method's address and leaves its calls to the interpreter (by_row takes `row` alone)
                its_label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                if: its_label = 0 || (Printer\\arena_name_word\\equals(arena its_label "row") = 0 && Printer\\arena_name_word\\equals(arena its_label "address") = 0)
                    return: 0
'''+t[j+len(o):]
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2 1')
