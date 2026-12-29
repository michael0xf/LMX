# apply.py KERNEL, over base232 (232K): an Array field in an assignment of a Structure. `First := Second` is the group assignment of the fields (LMX_semantics 11.3), and for an Array field that is the ordinary
# assignment of an Array (12.1.3): its elements are copied into the destination's own storage, an open extent takes the source's length. structure-assign stopped such a program by words, and Mix copies its Page
# so (`anchors :[]@ []`; opus, 29 December 2026). The value held before the first store, `duplicate_fields_to_ref_lmx`, gets an Array of its own too. No header is copied and nothing is shared. A nested
# Structure is still refused by words: the grouper writes it (plan 65). Both roads call these two methods
import sys,os
K=sys.argv[1]; p=os.path.join(K,'arrays.lm2'); s=open(p,encoding='utf-8',newline='').read()
def one(a,c):
    global s
    if s.count(a)!=1: sys.exit('arrays.lm2: %d places of %r'%(s.count(a),a[:90]))
    s=s.replace(a,c)
one('''            # what no assignment of a Structure writes yet stops the program by words, before its header would be copied and its storage shared
            unwritten:
                kind :int Arrays\\arena_field_to_int\\nested(arena value slot)
                if: kind = 1 || kind = 2
                    name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: kind = 1
                        c.fputs("lmx: a nested Structure in an assignment of a Structure is not written yet" c.stderr)
                    else:
                        c.fputs("lmx: an Array in an assignment of a Structure is not written yet" c.stderr)
''','''            # what no assignment of a Structure writes yet, a nested Structure, stops the program by words, before its header would be copied and its storage shared
            unwritten:
                kind :int Arrays\\arena_field_to_int\\nested(arena value slot)
                if: kind = 1
                    name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    c.fputs("lmx: a nested Structure in an assignment of a Structure is not written yet" c.stderr)
''')
# the store: the assignment of the Array itself
one('''                    if: target != 0 && held != 0 && target != held && Arrays\\arena_field_to_int\\unwritten(arena target @into[index]) = 0
                        kind :@KernelLmx Records\\value\\type_of(target)
''','''                    field :int 3
                    if: target != 0 && held != 0 && target != held
                        field := Arrays\\arena_field_to_int\\unwritten(arena target @into[index])
                    if: field = 2
                        # an Array takes an Array of the same elements, as `u := b` does; a length that the written extents do not admit ends there by its own words
                        taking :@KernelTypeFields (cast: (@KernelTypeFields) Records\\value\\type_of(target)\\storage)
                        giving :@KernelTypeFields 0
                        if: Arrays\\arena_field_to_int\\nested(arena held 0) = 2
                            giving := (cast: (@KernelTypeFields) Records\\value\\type_of(held)\\storage)
                        if: giving = 0 || (taking\\target)@ != (giving\\target)@
                            Platform\\text\\abort("lmx: an Array field of a Structure is assigned a value of another TYPE\\n")
                        if: Arrays\\elements_destination_source_to_int\\copy((cast: (@KernelLmx) target), (cast: (@KernelLmx) held), 0) != 0
                            Platform\\no_local_memory\\end()
                    if: field = 0
                        kind :@KernelLmx Records\\value\\type_of(target)
''')
# the value held before the first store
one('''                    into[index] := from[index]
                    if: child != 0 && Arrays\\arena_field_to_int\\unwritten(arena child @from[index]) = 0
''','''                    into[index] := from[index]
                    field :int 3
                    if: child != 0
                        field := Arrays\\arena_field_to_int\\unwritten(arena child @from[index])
                    if: field = 2
                        into[index] := Arrays\\duplicate_array_owner_to_ref_lmx\\made((cast: (@KernelLmx) child), instance)
                        if: into[index] = 0
                            return: 0
                    if: child != 0 && field = 0
''')
one('''        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
''','''        # an Array of its own with the elements of the source; where the Array owns its instances (`[]Model`), each is a duplicate of the one that stands there. 0 where memory is short
        duplicate_array_owner_to_ref_lmx:
            source :@KernelLmx
            owner :@KernelLmx
            return: @KernelLmx
            made:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena = 0 || source = 0
                    return: 0
                description :@KernelLmx Records\\value\\type_of((cast: (@byte) source))
                if: Arrays\\arena_description_to_int\\owns(arena description) = 0
                    return: Arrays\\arena_description_parent_count_source\\create(arena description owner length(source) source\\storage)
                made :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena description owner length(source) 0)
                if: made = 0
                    return: 0
                into :@@ (cast: (@@) made\\storage)
                from :@@ (cast: (@@) source\\storage)
                at :size_t 0U
                while: at < length(source)
                    one :@KernelLmx (cast: (@KernelLmx) from[at])
                    into[at] := Arrays\\duplicate_fields_owner_to_ref_lmx\\made(one, one)
                    if: into[at] = 0
                        return: 0
                    at := at + 1U
                return: made
        ---
        duplicate_fields_owner_to_ref_lmx:
            source :@KernelLmx
''')
open(p,'w',encoding='utf-8',newline='').write(s); print('assign-array-field lies')
