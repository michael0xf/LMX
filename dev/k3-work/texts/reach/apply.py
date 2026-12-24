# apply.py KERNELFOLDER: a pointer to a Structure of another arena is gone through by the program's own text, in the interpreter. interpreter.lm2; over ../sizes
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:110]); t=t.replace(o,n); k+=1
note='''# a Structure of an arena that the program itself opened: its own text goes there, as compiled code does; the text of an agent does not
'''
lay('''                    if: Arena\\arena_address\\held_value(arena pointee) = 0
''','                    '+note+'''                    if: Arena\\arena_address\\held_value(arena pointee) = 0 && Interpreter\\frame_to_int\\owned(state\\frame) = 0
''')
lay('''                    if: Arena\\arena_address\\held_value(arena whole) = 0
''','''                    if: Arena\\arena_address\\held_value(arena whole) = 0 && Interpreter\\frame_to_int\\owned(state\\frame) = 0
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
