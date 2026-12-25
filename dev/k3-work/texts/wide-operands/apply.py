# apply.py KERNELFOLDER: an operand of TYPE wchar_t is promoted before an operation, in the interpreter, by the translator's own rule (Walk promoted). interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w,c=1):
    global t,n
    assert t.count(o)==c,(t.count(o),o[:120]); t=t.replace(o,w); n+=c
lay('''                if: on_floating = 0
                    # the static folder makes an integer operand''','''                if: on_floating = 0
                    # the counting of constants leaves a wchar_t open, whose width another platform may have; here it runs on this one: an int, or an uint where int does not hold its values (C99 6.3.1.1)
                    if: Static\\arena_type_to_int\\wide(arena left\\type) != 0
                        left\\type := Walk\\arena_type_to_ref_lmx\\promoted(arena left\\type)
                    if: right != 0 && Static\\arena_type_to_int\\wide(arena right\\type) != 0
                        right\\type := Walk\\arena_type_to_ref_lmx\\promoted(arena right\\type)
                    # the static folder makes an integer operand''')
lay('''                    return: Static\\arena_type_to_ref_lmx\\promoted(arena of_one)
''','''                    return: Walk\\arena_type_to_ref_lmx\\promoted(arena of_one)
''')
lay('''                if: left = 0 || right = 0
                    return: 0
                if: first = 0U && Types''','''                if: left = 0 || right = 0
                    return: 0
                if: Static\\arena_type_to_int\\wide(arena left) != 0 && Types\\item_to_ref_lmx\\numeric(right) != 0
                    left := Walk\\arena_type_to_ref_lmx\\promoted(arena left)
                if: Static\\arena_type_to_int\\wide(arena right) != 0 && Types\\item_to_ref_lmx\\numeric(left) != 0
                    right := Walk\\arena_type_to_ref_lmx\\promoted(arena right)
                if: first = 0U && Types''')
lay('Static\\arena_type_to_ref_lmx\\promoted(arena taken) Static\\arena_type_to_ref_lmx\\promoted(arena unchosen)','Walk\\arena_type_to_ref_lmx\\promoted(arena taken) Walk\\arena_type_to_ref_lmx\\promoted(arena unchosen)')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
