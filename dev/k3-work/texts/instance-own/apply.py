# apply.py KERNEL: a place declared with a Structure TYPE and no source holds a new instance, made as `merge(@Model, ())` makes it and in no other way (the author, 29 December 2026: «В документации новый
# экземпляр создаёт только merge. Меняйте семантику на создание новых экземпляров, только делайте это без таких жестоких багов»). The two makers that copied a Model cell by cell and shared the storage of
# its nested Structures and Arrays go: arrays.lm2 for compiled code, interpreter.lm2 for the interpreter. Both roads ask merge's copier through Arrays\merged_source_to_ref_lmx (texts)
import sys,os
K=sys.argv[1]
def rd(f): return open(os.path.join(K,f),encoding='utf-8',newline='').read()
def wr(f,s): open(os.path.join(K,f),'w',encoding='utf-8',newline='').write(s)
def one(f,s,a,c):
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    return s.replace(a,c)
def span(f,s,a,b,c):
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    i=s.index(a); j=s.index(b,i); return s[:i]+c+s[j:]
f='arrays.lm2'; s=rd(f)
s=one(f,s,'''                        one :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\bare(arena model item)
                        if: one = 0
                            return: 1
                        slots[at] := one
                        at += 1U
                    at := filled
                    while: at < count
                        if: Arrays\\arena_instance_to_int\\named(arena model (cast: (@KernelLmx) slots[at])) != 0
                            return: 1
                        at += 1U
''','''                        slots[at] := Arrays\\instance_owner_to_ref_lmx\\merged(model item)
                        at += 1U
''')
s=one(f,s,'''                    instance :@KernelLmx Arrays\\instance_owner_to_ref_lmx\\bare(arena structure made)
                    if: instance = 0
                        return: 0
                    elements[at] := instance
                    at := at + 1U
                at := 0U
                while: at < count
                    if: Arrays\\arena_instance_to_int\\named(arena structure (cast: (@KernelLmx) elements[at])) != 0
                        return: 0
                    at := at + 1U
''','''                    elements[at] := Arrays\\instance_owner_to_ref_lmx\\merged(structure made)
                    at := at + 1U
''')
s=span(f,s,'''        # one instance of its own of the Model, its parent owner,''','''        # `xs[k] := m`: the fields of the source''','''        # a new instance of a Structure for a place that is declared with its TYPE and no source: what `merge(@Model, ())` gives and nothing else, the deep copy by one map (14.3.3), its
        # parent the owner of the place. The declaration of an Array of Structures, its growth and the interpreter make their instances by this one method
        instance_owner_to_ref_lmx:
            structure :@KernelLmx
            owner :@KernelLmx
            return: @KernelLmx
            merged:
                made :@KernelLmx Arrays\\merged_source_to_ref_lmx\\made(structure)
                sys.changeParent(made owner)
                return: made
        ---
''')
# the assignment by position and the copies held before it copied the header of a nested Structure or Array too, and so shared its storage: each nested one is taken field by field, element by element
s=one(f,s,'''                    if: target != 0 && held != 0
                        kind :@KernelLmx Records\\value\\type_of(target)
                        if: Records\\value\\type_of(held) = kind
                            bytes :size_t Types\\item\\bytes(kind)
                            if: bytes != 0U
                                Memory\\destination_source_count\\copy(target held bytes)
                            else:
                                if: kind = Types\\arena_to_ref_lmx\\structure(arena) && target != held
                                    Arrays\\structure_fields_destination_source_to_int\\copy((cast: (@KernelLmx) target) (cast: (@KernelLmx) held))
''','''                    if: target != 0 && held != 0 && target != held
                        kind :@KernelLmx Records\\value\\type_of(target)
                        if: Records\\value\\type_of(held) = kind
                            nested :int Arrays\\arena_field_to_int\\nested(arena target)
                            if: nested = 1 && Arrays\\structure_fields_destination_source_to_int\\copy((cast: (@KernelLmx) target) (cast: (@KernelLmx) held)) != 0
                                return: 1
                            if: nested = 2 && Arrays\\elements_destination_source_to_int\\copy((cast: (@KernelLmx) target), (cast: (@KernelLmx) held), 0) != 0
                                return: 1
                            if: nested = 0 && Types\\item\\bytes(kind) != 0U
                                Memory\\destination_source_count\\copy(target held Types\\item\\bytes(kind))
''')
s=one(f,s,'''                        kind :@KernelLmx Records\\value\\type_of(child)
                        if: Types\\item\\bytes(kind) != 0U
                            into[index] := Records\\arena_description_source\\write(arena kind child)
                        else:
                            if: kind = Types\\arena_to_ref_lmx\\structure(arena)
                                into[index] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made((cast: (@KernelLmx) child), instance)
''','''                        kind :@KernelLmx Records\\value\\type_of(child)
                        nested :int Arrays\\arena_field_to_int\\nested(arena child)
                        if: nested = 1
                            into[index] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made((cast: (@KernelLmx) child), instance)
                        if: nested = 2
                            into[index] := Arrays\\held_source_to_ref_lmx\\made((cast: (@KernelLmx) child))
                        if: nested = 0 && Types\\item\\bytes(kind) != 0U
                            into[index] := Records\\arena_description_source\\write(arena kind child)
''')
s=one(f,s,'''        # `xs[k] := m`: the fields of the source''','''        arena_field_to_int:
            arena :@KernelArena
            value :@byte
            return: int
            # what a field holds: 1 a Structure of data, 2 an Array, 3 a method or another piece of code, which no assignment of fields writes, 0 a record of a value
            nested:
                kind :@KernelLmx Records\\value\\type_of(value)
                size_t: product := 0U, unknown := 0U
                if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0
                    return: 2
                if: kind != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                if: Arrays\\arena_field_to_int\\code(arena value) != 0
                    return: 3
                return: 1
            # 1 where a word stands in the Structure, or a `return:`: data holds records, Arrays and Structures of data alone
            code:
                node :@KernelLmx (cast: (@KernelLmx) value)
                fields :@@ (cast: (@@) node\\storage)
                index :size_t 0U
                while: index < length(node)
                    child :@byte (cast: (@byte) fields[index])
                    if: child != 0
                        kind :@KernelLmx Records\\value\\type_of(child)
                        if: kind = Types\\arena_to_ref_lmx\\name(arena)
                            return: 1
                        name :@KernelLmx Names\\arena_slot\\lookup(arena fields + index)
                        if: name != 0 && length(name) = 6U && Memory\\left_right_count\\compare(name\\storage "return" 6U) = 0
                            return: 1
                        if: kind = Types\\arena_to_ref_lmx\\structure(arena) && Arrays\\arena_field_to_int\\code(arena child) != 0
                            return: 1
                    index := index + 1U
                return: 0
        ---
        # `xs[k] := m`: the fields of the source''')
s=one(f,s,'''        # a new Structure of the shape of source with the values and the names it holds, its inner Structures duplicated too,''','''        # an Array held before the first store of a group assignment: a duplicate, and where its elements are Structures, of each of them too. A pointer in it stays what it was
        held_source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                made :@KernelLmx Arrays\\duplicate_source_to_ref_lmx\\made(source)
                if: made != 0 && Arrays\\arena_description_to_int\\owns(arena Records\\value\\type_of((cast: (@byte) source))) != 0
                    slots :@@ (cast: (@@) made\\storage)
                    at :size_t 0U
                    while: at < length(made)
                        if: slots[at] != 0
                            slots[at] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made((cast: (@KernelLmx) slots[at]), made)
                            if: slots[at] = 0
                                Platform\\no_local_memory\\end()
                        at := at + 1U
                return: made
        ---
        # a new Structure of the shape of source with the values and the names it holds, its inner Structures duplicated too,''')
wr(f,s)
f='interpreter.lm2'; s=rd(f)
s=span(f,s,'''        # an instance of its own for one slot of an Array: the fields of model,''','''        state_record_to_int:
            state :@InterpreterState
            record :@byte
''','')
s=one(f,s,'''                        copies[at] := Interpreter\\state_model_parent_to_ref_lmx\\cloned(state one 0)
''','''                        copies[at] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made(one one)
''')
s=one(f,s,'''                        if: each < had && standing != 0
''','''                        if: standing != 0
''')
s=one(f,s,'''                had :size_t length(into)
                if: count != length(into) && Arrays''','''                if: count != length(into) && Arrays''')
if s.count('Interpreter\\state_model_parent_to_ref_lmx\\cloned(state ')!=3: sys.exit('interpreter.lm2: the callers of the maker')
s=s.replace('Interpreter\\state_model_parent_to_ref_lmx\\cloned(state ','Arrays\\instance_owner_to_ref_lmx\\merged(')
wr(f,s)
# an Array field with a written value: the copier fills it, so nothing is refused for it
f='walk.lm2'; s=rd(f)
s=span(f,s,'''                # the instances copy the Model's records: an Array field with a written initial value''','''                if: by_value != 0
                    array_call := Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "structure_instances''','')
# the held copy of an Array in a group assignment
s=one(f,s,'''                    duplicate :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "duplicate_source_to_ref_lmx")
                    if: duplicate = 0
                        return: Walk\\state_form_to_int\\note(state "group_place_type"''','''                    duplicate :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "held_source_to_ref_lmx")
                    if: duplicate = 0
                        return: Walk\\state_form_to_int\\note(state "group_place_type"''')
# a bare name in a written list asks a new instance of what it names, by the one maker: no fields are written over an instance, which would lead its inner pointers back into the source
i=s.index('        state_elements_text_to_int:\n'); j=s.index('        # `u := b` where the place is an Array',i); part=s[i:j]
part=one(f,part,'''library(state "Arrays" "structure_fields_destination_source_to_int")''','''library(state "Arrays" "instance_owner_to_ref_lmx")''')
a='''                    LowerOut\\text_count_to_int\\spaces(text indent)
                    state\\callee := copy_call
'''
k=part.index(a); m=part.index('                    source_part :int',k)
place=[l for l in part[k:m].split('\n') if '((cast: (@@KernelLmx) ' in l]
if len(place)!=1: sys.exit('walk.lm2: the place of an element')
line=place[0]
tail='LowerOut\\text_word_to_int\\add(text "], ") != 0'
if line.count(tail)!=1: sys.exit('walk.lm2: the end of the place: '+line[-200:])
part=part[:k]+'''                    LowerOut\\text_count_to_int\\spaces(text indent)
'''+line.replace(tail,'LowerOut\\text_word_to_int\\add(text "] := (cast: (@) ") != 0')+'''
                        return: 2
                    state\\callee := copy_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    state\\callee := 0
'''+part[m:]
part=one(f,part,'''                    if: LowerOut\\text_word_to_int\\add(text ")\\n") != 0
''','''                    if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_name_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "))\\n") != 0
''')
s=s[:i]+part+s[j:]
wr(f,s)
print('instance-own lies')
