# apply.py KERNELFOLDER: a method called through a field that holds its address (over 7c4fa9e4ae, kernel 219). Exact lines; each edit must be found the said number of times.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[('            natives_sealed :@\n','''            natives_sealed :@
            # the records that the Builder made for the address of a method (`f :@ @(Other\\go)`), a chain of two words {record, next}: the start puts the machine address
            # into each of them after it has bound the rows (kernel/native_rows.lm2 completed); 0 where the graph has none
            aimed_methods :@
''')])
edit('arena.lm2',[('                arena\\natives_sealed := 0\n','                arena\\natives_sealed := 0\n                arena\\aimed_methods := 0\n')])
edit('builder.lm2',[
('''            # one Structure, and a path that reaches another Structure than the TYPE names stay the expression they are. 0, or 1 where memory is short
            aimed:
''','''            # one Structure, and a path that reaches another Structure than the TYPE names stay the expression they are. 0, or 1 where memory is short
            # A bare `@` over the path of a method, `f :@ @(Other\\go)`, becomes a pointer record as well (LMX_blog/2026-12-25-builder-computes-static-addresses.md): it holds the
            # method's node, and is listed in the arena, so that the start of a program gives it the method's machine address (CALL-THROUGH-A-FIELD-20261225.md)
            aimed:
'''),
('''                if: word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0
                    return: 0
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
''','''                bare :int (cast: (int) (word = 0 && Printer\\arena_place\\field(arena cells + 1U) = Printer\\field\\atom && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + 1U) "@") != 0))
                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
'''),
('''                # the TYPE `@T` names the Structure that the path reaches, by the same levels
''','''                if: bare != 0
                    if: reached = 0
                        return: 0
                    reached_at :@ (cast: (@) reached)
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(arena @reached_at) = 0 || Builder\\arena_level_to_int\\holds_method(arena reached) != 0
                        return: 0
                    method_at :@KernelLmx reached
                    method_record :@byte Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\pointer(arena) (cast: (@) @method_at))
                    link :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 2U * sizeof(@) sys.alignof(@)))
                    if: method_record = 0 || link = 0
                        return: 1
                    link[0] := (cast: (@) method_record)
                    link[1] := arena\\aimed_methods
                    arena\\aimed_methods := (cast: (@) link)
                    slot@ := (cast: (@) method_record)
                    return: Names\\arena_slot_record\\rename(arena slot declared)
                # the TYPE `@T` names the Structure that the path reaches, by the same levels
''')])
edit('native_rows.lm2',[('''                        if: failed = 0 && met = 1U
                            failed := NativeRows\\arena_method_number\\kept(arena method at)
''','''                        # a group inside a group is one word in the path of its row, `Box_go` (the C name is made so): asked only for a row that no plain path has reached
                        if: failed = 0 && met = 0U && cut < count
                            each := first_module
                            while: failed = 0 && each < past_module
                                if: names[each] = first
                                    failed := NativeRows\\arena_base_bytes_count_from_to_found_met\\joined(arena modules[each] path + cut + 1U count - cut - 1U 0U length(modules[each]) @method @met)
                                each := each + 1U
                        if: failed = 0 && met = 1U
                            failed := NativeRows\\arena_method_number\\kept(arena method at)
'''),
('''        ---
        arena_base_from_to_word_names_modules_count_to_int:
''','''            # the same where the first word of bytes is the names of nested groups joined by `_`: a Structure whose name begins the word, `_` behind it, and the rest from there,
            # plain or joined again. A name that has a `_` of its own can be cut in two ways: both are counted, and a path met twice is bound to nothing
            joined:
                cut :size_t 0U
                while: cut < count && bytes[cut] != '\\\\'
                    cut := cut + 1U
                cells :@@ (cast: (@@) base\\storage)
                each :size_t from
                while: each < to && each < length(base)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + each)
                    if: name != 0 && length(name) != 0U && length(name) + 1U < cut && bytes[length(name)] = '_' && Records\\value\\type_of((cast: (@byte) cells[each])) = Types\\arena_to_ref_lmx\\structure(arena) && Memory\\left_right_count\\compare((cast: (@char) name\\storage) bytes length(name)) = 0
                        under :@KernelLmx (cast: (@KernelLmx) cells[each])
                        past :size_t length(name) + 1U
                        if: NativeRows\\arena_base_bytes_count_from_to_found_met\\reached(arena under bytes + past count - past 0U length(under) found met) != 0
                            return: 1
                        if: NativeRows\\arena_base_bytes_count_from_to_found_met\\joined(arena under bytes + past count - past 0U length(under) found met) != 0
                            return: 1
                    each := each + 1U
                return: 0
        ---
        arena_base_from_to_word_names_modules_count_to_int:
'''),
('''        source_destination_from_to_to_int:
''','''        arena:
            arena :@KernelArena
            return: int
            # THE FIELDS THAT HOLD THE ADDRESS OF A METHOD: each record that the Builder listed takes the method's machine address where the program has its machine code, so that
            # `@(Other\\go)` is one value wherever it is written; a method without machine code keeps its node, which only the interpreter calls. Asked once, after the rows are bound
            completed:
                link :@@ (cast: (@@) arena\\aimed_methods)
                while: link != 0
                    place :@@ (cast: (@@) link[0])
                    code :@ Interpreter\\arena_method_to_ref\\coded(arena (cast: (@KernelLmx) place[0]))
                    if: code != 0
                        place[0] := code
                    link := (cast: (@@) link[1])
                arena\\aimed_methods := 0
                return: 0
        ---
        source_destination_from_to_to_int:
''')])
edit('stub.lm2',[('''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
''','''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
                NativeRows\\arena\\completed(arena)
''')])
