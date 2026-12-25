# apply.py KERNELFOLDER: `@p\field` is `(@p)\field` whatever p points to (LMX_grammar :745); where p is itself a pointer, `@p` is the address of its place, and a path from there is refused by name, 15; the address
# of the field is `@(p\field)`. walk.lm2; over the files of 203 (509167264), after ../sys-arena, which writes the kernel's own two lines with the brackets
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8').read()
o='''                        if: named_node != 0
                            out\\container := named_node
                            out\\type := 0
                            out\\sort := Operations\\sorts\\value
                            return: 0
'''; assert t.count(o)==1
t=t.replace(o,o+'''                        # a variable that is itself a pointer: `@p` is the address of its place, one level deeper than p, and no sentence of the book leads from there to a field. Written into C as it
                        # stands it would be `&p->field`, which C reads as the address of the field; that is written `@(p\\field)`
                        if: inner_word != 0 && Printer\\arena_place\\field(arena (cast: (@@) addressed\\storage)) = Printer\\field\\atom
                            of_inner :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) addressed\\storage) out)
                            if: of_inner != 0
                                return: of_inner
                            if: out\\type != 0
                                if: ((cast: (@KernelTypeFields) out\\type\\storage))\\family = Types\\arena_to_ref_lmx\\pointer(arena)
                                    state\\wanted := inner_word
                                    return: Walk\\state_form_to_int\\note(state "path_from_address_of_pointer")
''')
open(p,'w',encoding='utf-8').write(t); print('walk.lm2 1')
