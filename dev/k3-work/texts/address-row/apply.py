# apply.py KERNELFOLDER: a method whose row is `{address N}` is copied as one with `{row N}`: neither is a body of machine code. tables.lm2, one place, by words
import sys,os
p=os.path.join(sys.argv[1],'tables.lm2'); t=open(p,encoding='utf-8').read()
o='''                    if: held_name != 0 && length(held_name) = 3U && Memory\\left_right_count\\compare((cast: (@char) held_name\\storage) "row" 3U) = 0
                        return: 0
'''
assert t.count(o)==1,t.count(o)
t=t.replace(o,o+'''                    # `{address N}`: the address of the method alone, its calls being left to the interpreter (kernel/interpreter.lm2 coded)
                    if: held_name != 0 && length(held_name) = 7U && Memory\\left_right_count\\compare((cast: (@char) held_name\\storage) "address" 7U) = 0
                        return: 0
''')
open(p,'w',encoding='utf-8').write(t); print('tables.lm2 1')
