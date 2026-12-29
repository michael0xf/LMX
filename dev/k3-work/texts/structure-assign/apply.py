# apply.py KERNEL, over instance-own: what an assignment of a Structure does not write yet, it says. The assignment of the fields by position (`xs[0] := Other`, `First := Second`), the copy held before a group
# assignment and `(xs ys) := (ys xs)` of Arrays of Structures copied the header of a nested Structure or Array, and so shared its storage, silently (230, 231). The form is written by the grouper (plan 65; the
# author, 29 December 2026: «Нечего чинить костылями, надо просто группировщик дописать»); until then the program stops by words. A flat Structure is assigned as before; a method is written by no assignment (texts)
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
s=one(f,s,'''        # `xs[k] := m`: the fields of the source''','''        arena_field_to_int:
            arena :@KernelArena
            value :@byte
            # the place of the field, whose name the words say; 0 where nothing asks for them
            slot :@@
            return: int
            # what a field holds: 1 a Structure of data, 2 an Array, 3 a method or another piece of code, which no assignment of fields writes, 0 a record of a value
            nested:
                kind :@KernelLmx Records\\value\\type_of(value)
                size_t: product := 0U, unknown := 0U
                if: Arrays\\arena_description_product_unknown\\read(arena kind @product @unknown) = 0
                    return: 2
                if: kind != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                if: Arrays\\arena_field_to_int\\code(arena value 0) != 0
                    return: 3
                return: 1
            # what no assignment of a Structure writes yet stops the program by words, before its header would be copied and its storage shared
            unwritten:
                kind :int Arrays\\arena_field_to_int\\nested(arena value slot)
                if: kind = 1 || kind = 2
                    name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: kind = 1
                        c.fputs("lmx: a nested Structure in an assignment of a Structure is not written yet" c.stderr)
                    else:
                        c.fputs("lmx: an Array in an assignment of a Structure is not written yet" c.stderr)
                    if: name != 0 && Printer\\arena_name\\composite(arena name) = 0
                        c.fprintf(c.stderr ": %.*s" (cast: (int) length(name)) (cast: (@char) name\\storage))
                    Platform\\text\\abort("\\n")
                return: kind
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
                        if: kind = Types\\arena_to_ref_lmx\\structure(arena) && Arrays\\arena_field_to_int\\code(arena child 0) != 0
                            return: 1
                    index := index + 1U
                return: 0
        ---
        # `xs[k] := m`: the fields of the source''')
s=one(f,s,'''                    if: target != 0 && held != 0
                        kind :@KernelLmx Records\\value\\type_of(target)
''','''                    if: target != 0 && held != 0 && target != held && Arrays\\arena_field_to_int\\unwritten(arena target @into[index]) = 0
                        kind :@KernelLmx Records\\value\\type_of(target)
''')
s=one(f,s,'''                    into[index] := from[index]
                    if: child != 0
''','''                    into[index] := from[index]
                    if: child != 0 && Arrays\\arena_field_to_int\\unwritten(arena child @from[index]) = 0
''')
s=one(f,s,'''        # a new Structure of the shape of source with the values and the names it holds, its inner Structures duplicated too,''','''        # an Array held before the first store of a group assignment: a duplicate. One whose elements are Structures would hold the same Structures, not their values: by words
        held_source_to_ref_lmx:
            source :@KernelLmx
            return: @KernelLmx
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena != 0 && source != 0 && Arrays\\arena_description_to_int\\owns(arena Records\\value\\type_of((cast: (@byte) source))) != 0
                    Platform\\text\\abort("lmx: a group assignment of Arrays of Structures is not written yet\\n")
                return: Arrays\\duplicate_source_to_ref_lmx\\made(source)
        ---
        # a new Structure of the shape of source with the values and the names it holds, its inner Structures duplicated too,''')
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
