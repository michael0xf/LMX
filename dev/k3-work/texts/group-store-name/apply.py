# apply.py KERNELFOLDER, for 229, over ../compound-by-name: fields found by name among the places of a group assignment, `(o\a o\b) := (1 2)`. Every value is held before the first store, as for the other
# places; then each field takes its value while the program runs. The writing of one store is made in two halves
import sys
q=sys.argv[1]+'/walk.lm2'; s=open(q,encoding='utf-8').read()
def ed(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]); s=s.replace(a,c)
ed('''            # the sign of the statement: `:=`, a compound one, or a step by one, which has no second cell
            word :@KernelLmx
            return: int
''','''            # the sign of the statement: `:=`, a compound one, or a step by one, which has no second cell
            word :@KernelLmx
            # a place of a group: its value stands at `other`; half 1 holds the value and answers 7 with the number of its local in state\\put_serial, half 2 stores the local of the number `known`
            # No defaults: a call that leaves one out reads it from the graph, and the method that calls, with all that call it, takes the graph then
            other :@@
            half :int
            known :size_t
            return: int
''')
ed('''stored(state inner indent text word)''','''stored(state inner indent text word 0 0 0U)''')
i=s.index('        state_slot_indent_text_to_int_named:'); j=s.index('\n        ---\n',i); m=s[i:j]
a='                value :@@ pair + 1U\n'; assert m.count(a)==1
m=m.replace(a,a+'                if: other != 0\n                    value := other\n')
x=m.index('                if: state\\heads = 0\n                    state\\heads := LowerOut'); y=m.index('                state\\callee := search\n                if: Walk\\state_slot_text_to_int\\named_path')
seg=m[x:y]
a="                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0\n                    return: 2\n"; assert seg.count(a)==1 and seg.endswith(a)
seg=seg.replace(a,"                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0\n                    return: 2\n")
a='                serial :size_t state\\stated_serial\n'; assert seg.count(a)==1
seg=seg.replace(a,'                serial := state\\stated_serial\n')
seg='                serial :size_t known\n                if: half != 2\n'+''.join('    '+l+'\n' for l in seg.split('\n')[:-1])+'''                    if: half = 1
                        state\\put_serial := serial
                        return: 7
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0
                    return: 2
'''
m=m[:x]+seg+m[y:]; s=s[:i]+m+s[j:]
ed('''                    return: Walk\\state_form_to_int\\note(state "a field found by name among the places of a group assignment" 0)
''','''                    return: Walk\\state_slot_indent_text_to_int_named\\stored(state place indent text Names\\arena_bytes_count\\intern(arena ":=" 2U) value 1 0U)
''')
ed('''                    if: done = 6
                        arrays[i] := 4
                        done := 0
                    i := i + 1U
''','''                    if: done = 6
                        arrays[i] := 4
                        done := 0
                    if: done = 7
                        arrays[i] := 5
                        slots[2U * places + i] := (cast: (@) (cast: (uintptr_t) state\\put_serial))
                        done := 0
                    i := i + 1U
''')
ed('''                slots :@@ (cast: (@@) Memory\\count_size\\allocate(places * 2U sizeof(@)))
                if: slots = 0
                    return: 2
                # which of the places are Arrays''','''                # the places, the values, and the numbers of the locals of the fields found by name
                slots :@@ (cast: (@@) Memory\\count_size\\allocate(places * 3U sizeof(@)))
                if: slots = 0
                    return: 2
                # which of the places are Arrays''')
ed('''                while: i < places && done = 0
                    if: arrays[i] = 4
''','''                while: i < places && done = 0
                    if: arrays[i] = 5
                        done := Walk\\state_slot_indent_text_to_int_named\\stored(state (cast: (@@) slots[i]) indent text Names\\arena_bytes_count\\intern(state\\arena ":=" 2U) (cast: (@@) slots[places + i]) 2 (cast: (size_t) (cast: (uintptr_t) slots[2U * places + i])))
                        i := i + 1U
                        continue
                    if: arrays[i] = 4
''')
open(q,'w',encoding='utf-8').write(s)
q=sys.argv[1]+'/layout.lm2'; s=open(q,encoding='utf-8').read()
import re
k=[l for l in s.split('\n') if 'stated_serial :size_t' in l]; assert len(k)==1,k
s=s.replace(k[0]+'\n',k[0]+'\n            # the number of the local that holds a value for a field found by name among the places of a group (kernel/walk.lm2 state_slot_indent_text_to_int_named)\n            put_serial :size_t\n')
open(q,'w',encoding='utf-8').write(s)
print('group-store-name lies')
