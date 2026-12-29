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
''','''                        slots[at] := (cast: (@) Arrays\\merged_source_to_ref_lmx\\made(model))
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
''','''                    elements[at] := (cast: (@) Arrays\\merged_source_to_ref_lmx\\made(structure))
                    at := at + 1U
''')
s=span(f,s,'''        # one instance of its own of the Model, its parent owner,''','''        # `xs[k] := m`: the fields of the source''','')
s=one(f,s,'''        # `[]Model`: every element is an instance of the Array's own, the places of the Model copied with their values and their names, the Array its parent; the storage holds the
''','''        # `[]Model`: every element is a new instance, what `merge(@Model, ())` gives and nothing else (14.3.3), with the parent merge gives it: the Array is not its parent. The storage holds the
''')
s=one(f,s,'''the storage holds the addresses of the Array's OWN instances, whose parent is the Array''','''the storage holds the addresses of its instances''')
wr(f,s)
f='interpreter.lm2'; s=rd(f)
s=span(f,s,'''        # an instance of its own for one slot of an Array: the fields of model,''','''        state_record_to_int:
            state :@InterpreterState
            record :@byte
''','')
s=one(f,s,'''                        copies[at] := Interpreter\\state_model_parent_to_ref_lmx\\cloned(state one 0)
''','''                        copies[at] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made(one one)
''')
if s.count('Interpreter\\state_model_parent_to_ref_lmx\\cloned(state ')!=3: sys.exit('interpreter.lm2: the callers of the maker')
for a,c in (('cloned(state model made)','made(model)'),('cloned(state item made)','made(item)'),('cloned(state given_one into)','made(given_one)')):
    s=one(f,s,'Interpreter\\state_model_parent_to_ref_lmx\\'+a,'Arrays\\merged_source_to_ref_lmx\\'+c)
s=one(f,s,"its cells hold instances of the Array's own, whose parent is the Array; the element","its cells hold instances that merge's copier makes; the element")
wr(f,s)
# an Array field with a written value: the copier fills it, so nothing is refused for it
f='walk.lm2'; s=rd(f)
s=span(f,s,'''                # the instances copy the Model's records: an Array field with a written initial value''','''                if: by_value != 0
                    array_call := Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "structure_instances''','')
# a bare name in a written list asks a new instance of what it names, by the one maker: no fields are written over an instance, which would lead its inner pointers back into the source
i=s.index('        state_elements_text_to_int:\n'); j=s.index('        # `u := b` where the place is an Array',i); part=s[i:j]
part=one(f,part,'''library(state "Arrays" "structure_fields_destination_source_to_int")''','''library(state "Arrays" "merged_source_to_ref_lmx")''')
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
''','''                    if: LowerOut\\text_word_to_int\\add(text "))\\n") != 0
''')
s=s[:i]+part+s[j:]
wr(f,s)
print('instance-own lies')
