# apply.py KERNELFOLDER: the TYPE of an operation by its sign, one rule for the count of constants and for the interpreter that tells a TYPE without computing. static.lm2, interpreter.lm2, by words
import sys,os,re
F=sys.argv[1]
p=os.path.join(F,'static.lm2'); t=open(p,encoding='utf-8').read()
i=t.index('                made :@KernelLmx Types\\arena_to_ref_lmx\\integer(arena)\n                if: code = Static\\operators\\shift_left'); j=t.index('                if: made = 0\n                    return: result\\state\n                was_left',i)
rule=t[i:j]; assert rule.count('made := ')==2,rule
t=t[:i]+'                made :@KernelLmx Static\\arena_code_left_right_to_ref_lmx\\made(arena code one other)\n'+t[j:]
o='        arena_code_left_right_result_to_int:\n'; assert t.count(o)==1
t=t.replace(o,'''        arena_code_left_right_to_ref_lmx:
            arena :@KernelArena
            code :int
            # the TYPEs of the two sides
            @KernelLmx: one other
            return: @KernelLmx
            # the TYPE of the operation: that of the usual arithmetic conversions of its sides, the promoted left side for a shift, an int for a comparison and the logical operations; 0 where the sides have none
            made:
'''+rule+'''                return: made
        ---
'''+o)
open(p,'w',encoding='utf-8').write(t); print('static.lm2 2')
p=os.path.join(F,'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:100]); t=t.replace(o,w); n+=1
lay('''                    if: length(holder) = 2U && (Printer\\arena_name_word\\equals(arena word "+") != 0 || Printer\\arena_name_word\\equals(arena word "-") != 0 || Printer\\arena_name_word\\equals(arena word "*") != 0 || Printer\\arena_name_word\\equals(arena word "/") != 0)
                        first := 0U
''','''                    told_code :int Static\\arena_name_to_int\\operator(arena word)
                    if: length(holder) = 2U && told_code != Static\\operators\\none && told_code != Static\\operators\\power
                        first := 0U
''')
lay('''                if: Types\\item_to_ref_lmx\\numeric(left) != 0 && Types\\item_to_ref_lmx\\numeric(right) != 0
                    return: Static\\arena_left_right_to_ref_lmx\\arithmetic(''','''                if: first = 0U && Types\\item_to_ref_lmx\\numeric(left) != 0 && Types\\item_to_ref_lmx\\numeric(right) != 0
                    return: Static\\arena_code_left_right_to_ref_lmx\\made(arena Static\\arena_name_to_int\\operator(arena word) left right)
                if: Types\\item_to_ref_lmx\\numeric(left) != 0 && Types\\item_to_ref_lmx\\numeric(right) != 0
                    return: Static\\arena_left_right_to_ref_lmx\\arithmetic(''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
