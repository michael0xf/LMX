# apply.py KERNELFOLDER: the row of machine code of a method in a group inside a group is bound (over 7c4fa9e4ae, kernel 219). Exact lines; each edit must be found the said number of times.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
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
''')])
