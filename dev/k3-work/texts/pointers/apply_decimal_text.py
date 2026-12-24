# apply_decimal_text.py KERNELFOLDER: the door writes a decimal: the Printer has its text since c3282ae20 (Numbers record_text_to_int spelled), so the refusal by name goes; an infinity and what is no number have none and are still refused by words. door.lm2
import sys,os
p=os.path.join(sys.argv[1],'door.lm2'); t=open(p,encoding='utf-8').read()
o='''                # the kernel has no text of a decimal's cell yet (mac-numbers writes it): the agent is told so, and not shown its bytes as an integer
                if: record != 0
                    if: Types\\arena_type_to_int\\decimal_cell(arena Records\\value\\type_of(record)) != 0
                        record := 0
                        words := "a value of the TYPE decimal has no text yet"
'''
assert t.count(o)==1
t=t.replace(o,'''                # a decimal is written by the way back of its encoder (Printer); an infinity and what is no number have no spelling that reads back
                if: record != 0
                    if: Types\\arena_type_to_int\\decimal_cell(arena Records\\value\\type_of(record)) != 0
                        spelling :@char (cast: (@char) Memory\\count_size\\allocate(48U 1U))
                        if: spelling = 0
                            return: 0
                        if: Numbers\\record_text_to_int\\spelled(record spelling) = 0
                            record := 0
                            words := "a decimal that is an infinity or no number has no text"
                        Memory\\address\\free(spelling)
                    ---
''')
open(p,'w',encoding='utf-8').write(t); print('door.lm2 1')
