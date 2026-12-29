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
# 4. a path of several steps from an element is written step by step, each loading from the one before it
one('''                if: Printer\\arena_place\\field(arena operands) != Printer\\field\\group || length(holder) < 2U
                    return: -1
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
''','''                if: length(holder) < 2U
                    return: -1
                if: Printer\\arena_place\\field(arena operands) != Printer\\field\\group
                    of_element :@KernelLmx Walk\\state_element_to_ref_lmx\\model(state operands)
                    if: of_element = 0 || length(holder) = 2U
                        return: -1
                    return: Walk\\state_through_fields_text_to_int\\written(state holder length(holder) - 1U 0U of_element 0 0 Types\\arena_to_ref_lmx\\pointer(arena) text)
                cell :@WalkType Walk\\state_to_ref_type\\cell(state)
''')
# 5. a field of a group behind a pointer is loaded from the target since the step by step road: a block that holds another block, or a method, is no reason to refuse its field
one('''if: out\\view != 0 && (level_named != 1 || inner = 0) && (level_named != 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @viewed)) != 0)''','''if: out\\view != 0 && level_named != 0 && (level_named != 1 || inner = 0)''')
one('''                        viewed :@KernelLmx out\\container
                        if: out\\view''','''                        if: out\\view''')
# 6. an element of an Array field, `B\\row[i]`, where B is any reference: a name, an element, an expression, or steps from one of them
one('''                if: length(holder) < 2U || Printer\\arena_place\\field(arena operands) != Printer\\field\\atom
                    return: -1
                base_word :@KernelLmx Names\\arena_slot\\lookup(arena operands)
''','''                if: length(holder) < 2U
                    return: -1
                last_step :size_t length(holder) - 1U
                if: Printer\\arena_place\\field(arena operands) != Printer\\field\\atom || last_step > 1U
                    last_word :@KernelLmx Names\\arena_slot\\lookup(arena operands + last_step)
                    if: last_word = 0 || Printer\\arena_place\\field(arena operands + last_step) = Printer\\field\\atom || Printer\\arena_name\\composite(arena last_word) != 0 || length(last_word) <= 1U || ((cast: (@char) last_word\\storage))[length(last_word) - 1U] != '['
                        return: -1
                    reference :@KernelLmx Walk\\state_reference_to_ref_lmx\\model(state holder)
                    if: reference != 0
                        reference := Walk\\state_model_path_to_ref_lmx\\reached(state reference holder)
                    if: reference = 0
                        return: -1
                    return: Walk\\state_holder_model_text_to_int_field\\indexed(state holder reference text)
                base_word :@KernelLmx Names\\arena_slot\\lookup(arena operands)
''')
i=s.index('                name :@KernelLmx Names\\\\arena_bytes_count\\\\intern(arena (cast: (@char) member\\\\storage) length(member) - 1U)\n                if: model = 0 || name = 0\n'.replace('\\\\','\\'))
j=s.index('        ---\n        state_counted_to_int:\n',i)
body=s[i:j]
a='''                if: LowerOut\\text_lmx_to_int\\add(text base_word) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0
                    return: 2
'''
if body.count(a)!=1: sys.exit('the base of the indexed field')
b=body.replace(a,'''                based :int Walk\\state_through_fields_text_to_int\\written(state holder last - 1U 0U beginning 0 0 Types\\arena_to_ref_lmx\\pointer(arena) text)
                if: based = -1
                    return: Walk\\state_form_to_int\\note(state "a step through a reference that no load writes yet" 0)
                if: based != 0
                    return: based
                if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0
                    return: 2
''').replace('(operands + 1U)@','(operands + last)@')
if b.count('(operands + last)@')!=1: sys.exit('the index of the indexed field')
s=s[:j]+'''        ---
        state_holder_model_text_to_int_field:
            state :@WalkState
            holder :@KernelLmx
            model :@KernelLmx
            text :@LowerText
            return: int
            # the last step of a path is `row[i]`, model the Structure in which `row` stands: the value before it is any reference, written once
            indexed:
                arena :@KernelArena state\\arena
                operands :@@ (cast: (@@) holder\\storage)
                last :size_t length(holder) - 1U
                beginning :@KernelLmx Walk\\state_reference_to_ref_lmx\\model(state holder)
                member :@KernelLmx Names\\arena_slot\\lookup(arena operands + last)
'''+b+s[j:]
# 7. the Structure that the steps before the last one reach
one('''            # the Structure in which the last name of a path behind a pointer stands: the Model, or the block of it that the names between lead to; 0 where one is no block
''','''            # the same through pointer fields too: `p\\\\outer\\\\k`; 0 where a step is neither a block nor a pointer to a Structure of the source
            reached:
                arena :@KernelArena state\\arena
                operands :@@ (cast: (@@) path\\storage)
                standing :@KernelLmx model
                step :size_t 1U
                while: standing != 0 && step + 1U < length(path)
                    if: Printer\\arena_place\\field(arena operands + step) != Printer\\field\\atom
                        return: 0
                    state\\wanted := Names\\arena_slot\\lookup(arena operands + step)
                    state\\found := 0
                    met :c.NameHit sys.c\\zero(c.NameHit)
                    met\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state standing (cast: (size_t) -1) @met)
                    inside :@KernelLmx standing
                    standing := 0
                    if: met\\hits = 1 && met\\unknown = 0 && met\\type != 0
                        standing := Walk\\state_model_to_ref_lmx\\of_type(state met\\type 0)
                    if: met\\hits = 0
                        nested :@@ Walk\\state_nested_to_ref_lmx\\block(state inside state\\wanted)
                        if: nested != 0
                            standing := (cast: (@KernelLmx) nested@)
                    step := step + 1U
                return: standing
            # the Structure in which the last name of a path behind a pointer stands: the Model, or the block of it that the names between lead to; 0 where one is no block
''')
open(p,'w',encoding='utf-8',newline='').write(s); print('element-path lies')
