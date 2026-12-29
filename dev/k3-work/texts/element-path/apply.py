# apply.py KERNEL, over base232 (232I): `xs[i]` of an Array of Structures by value begins a path of any length, as `(@xs[i])` does: the element is an instance, the storage of the Array holds its address, and
# the steps after it are those of the road behind a pointer. Only the first step was known before (texts, 29 December 2026; plan 233)
import sys,os
K=sys.argv[1]; p=os.path.join(K,'walk.lm2'); s=open(p,encoding='utf-8',newline='').read()
def one(a,c,n=1):
    global s
    if s.count(a)!=n: sys.exit('walk.lm2: %d places of %r'%(s.count(a),a[:90]))
    s=s.replace(a,c)
# 1. the TYPE of the first operand of a path: the address of the instance
one('''                state\\structures := Walk\\state_slot_to_int\\base(state slot)
                outcome :int Walk\\state_slot_out_to_int\\type(state slot out)
                if: outcome = 0 && out\\type = Types\\arena_to_ref_lmx\\pointer(arena)''','''                state\\structures := Walk\\state_slot_to_int\\base(state slot)
                outcome :int Walk\\state_slot_out_to_int\\type(state slot out)
                if: outcome = 0 && out\\type != 0 && Walk\\state_element_to_ref_lmx\\model(state slot) != 0
                    if: Walk\\arena_type_to_int\\pointer(arena out\\type) = 0
                        out\\type := Builder\\arena_type_count\\pointers(arena out\\type 1U 0)
                    if: out\\type = 0
                        return: 2
                if: outcome = 0 && out\\type = Types\\arena_to_ref_lmx\\pointer(arena)''')
# 2. the Model of the reference that the first operand holds
one('''                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: cell = 0
                    return: 0
                kept_structures :int state\\structures
''','''                of_element :@KernelLmx Walk\\state_element_to_ref_lmx\\model(state operands)
                if: of_element != 0
                    return: of_element
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: cell = 0
                    return: 0
                kept_structures :int state\\structures
''')
# 3. what is written for it: the address that the storage holds
one('''            # the address of the element that the cell `xs[k]` names: the address the Array's storage holds
            address:
''','''            # the first operand of a path: the address of the element where it is one, else the node as it is written anywhere
            begun:
                if: Walk\\state_element_to_ref_lmx\\model(state cell) != 0
                    return: Walk\\state_element_text_to_int\\address(state cell indent text)
                return: Walk\\state_slot_text_to_int\\node(state cell text)
            # the address of the element that the cell `xs[k]` names: the address the Array's storage holds
            address:
''')
one('''computed :int Walk\\state_slot_text_to_int\\node(state operands + from text)''','''computed :int Walk\\state_element_text_to_int\\begun(state operands + from 0U text)''')
one('''if: base_word = 0 && Walk\\state_slot_text_to_int\\node(state state\\view_path text) != 0''','''if: base_word = 0 && Walk\\state_element_text_to_int\\begun(state state\\view_path 0U text) != 0''')
open(p,'w',encoding='utf-8',newline='').write(s); print('element-path lies')
