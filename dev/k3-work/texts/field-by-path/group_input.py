# group_input.py KERNEL3: over 233M. AN INPUT OF A GROUP OF METHODS BEHIND A POINTER IS NO PLACE TO READ (opus, 29 December, the row view_group_place): `p\addition\a`, `a :int` an input of `addition`, has no value
# before a call. The element-path let every field of a block with a method through, for the fields that hold a value; the one that holds none is refused as before (mac-opus)
import sys,os
p=os.path.join(sys.argv[1],'kernel','walk.lm2'); s=open(p,encoding='utf-8',newline='').read()
a='''                                Walk\\state_container_limit_into_to_int\\scan(state out\\container (cast: (size_t) -1) @met)
                                if: met\\hits = 1 && out\\view = 0 && met\\block != 0
'''
if s.count(a)!=1: sys.exit('walk.lm2: %d places of the scan'%s.count(a))
s=s.replace(a,'''                                Walk\\state_container_limit_into_to_int\\scan(state out\\container (cast: (size_t) -1) @met)
                                # an input of a group of methods: a field with no value, beside a method. It has none before a call
                                if: out\\view != 0 && met\\hits = 1 && met\\cell != 0 && Walk\\arena_place_to_int\\unwritable(arena met\\cell) != 0
                                    viewed :@KernelLmx out\\container
                                    if: Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @viewed)) != 0
                                        state\\wanted := name
                                        return: Walk\\state_form_to_int\\note(state "a place of a group of methods behind a pointer to its Structure" 0)
                                if: met\\hits = 1 && out\\view = 0 && met\\block != 0
''')
open(p,'w',encoding='utf-8',newline='').write(s); print('an input of a group behind a pointer is no place to read')
