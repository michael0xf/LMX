# apply.py KERNELFOLDER: `slots :@[]@ @S` in the interpreter: a view of the slots of a Structure (LMX_semantics 12.1.5, 14.1.1). interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:100]); t=t.replace(o,w); n+=1
lay('''            # 1 where the TYPE is a pointer
            pointered:
''','''            # 1 where the TYPE is `@[]@`, a pointer to an Array of addresses of any count: what views the slots of a Structure
            slots:
                array :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state type)
                if: array = 0
                    return: 0
                if: Interpreter\\state_type_to_ref_lmx\\element(state array) != Types\\arena_to_ref_lmx\\pointer(state\\arena)
                    return: 0
                shape :@KernelLmx Interpreter\\state_type_to_ref_lmx\\shape(state array)
                if: shape = 0 || length(shape) = 0U
                    return: 1
                if: length(shape) != 1U
                    return: 0
                extent :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape 0U))
                return: (cast: (int) (extent = 0 || Records\\value\\type_of(extent) != Types\\arena_to_ref_lmx\\size(state\\arena)))
            # 1 where the TYPE is a pointer
            pointered:
''')
# it takes the address of a Structure
lay('''                wanted_array :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state place)
''','''                if: Interpreter\\state_type_to_int\\slots(state place) != 0 && (Interpreter\\state_type_to_int\\header(state given) != 0 || Interpreter\\state_type_to_ref_lmx_record\\described(state given) != 0)
                    return: 1
                wanted_array :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state place)
''')
# and its elements are the slots
lay('''                kind :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(record))
                if: kind = 0 && more = 0U && ''','''                kind :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(record))
                if: kind = 0 && more = 0U && Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\structure(arena) && Interpreter\\state_type_to_int\\slots(state Records\\value\\type_of((cast: (@byte) found@))) != 0
                    kind := Types\\arena_to_ref_lmx\\pointer(arena)
                if: kind = 0 && more = 0U && ''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
