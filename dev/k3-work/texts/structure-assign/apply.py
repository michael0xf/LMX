# apply.py KERNEL, over instance-own: an assignment of the fields of a Structure by position, and the copies held before a group assignment, share no storage of a nested Structure or Array: the header of
# each was copied, because the question of the bytes stood before the question of a Structure. A nested Structure is taken field by field, an Array element by element, a pointer stays the pointer it is, a
# method is written by no assignment. HELD BACK until the author says whether the language has an assignment of Structures at all (29 December 2026; texts)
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
s=one(f,s,'''                        if: each < had && standing != 0
''','''                        if: standing != 0
''')
s=one(f,s,'''                had :size_t length(into)
                if: count != length(into) && Arrays''','''                if: count != length(into) && Arrays''')
wr(f,s)
f='walk.lm2'; s=rd(f)
# the held copy of an Array in a group assignment
s=one(f,s,'''                    duplicate :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "duplicate_source_to_ref_lmx")
                    if: duplicate = 0
                        return: Walk\\state_form_to_int\\note(state "group_place_type"''','''                    duplicate :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "held_source_to_ref_lmx")
                    if: duplicate = 0
                        return: Walk\\state_form_to_int\\note(state "group_place_type"''')
wr(f,s)
print('structure-assign lies')
