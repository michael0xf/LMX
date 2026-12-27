# speed, 27 December, for 228 (fable_pc's page BUILDER-PASSES-AT-A-START): Builder continued walks the old Structures only to find the cells that still wait
# for a name. The pass keeps them in a list of the arena (structure, next, index), as aimed_addresses is kept; continued visits the list and does not go under
# the old cells. Over 227 (or 226 with climb). apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("layout.lm2", "            aimed_addresses :@\n", """            aimed_addresses :@
            # the cells that still wait for a name (kernel/builder.lm2 arena_root_from): `structure, next, index, word`: word the one name an `owed` cell waits for, 0 where it is asked at every continuation
            waiting_cells :@
            # 1 after a collection dropped that list (kernel/collection.lm2): the next continuation walks the old cells and lists them again (one flag an arena: an arena has one continued root)
            waiting_lost :int
""")
edit("arena.lm2", "                arena\\aimed_addresses := 0\n", "                arena\\aimed_addresses := 0\n                arena\\waiting_cells := 0\n                arena\\waiting_lost := 0\n")
edit("collection.lm2", "                    (roots\\type_index)@ := 0\n", """                    (roots\\type_index)@ := 0
                    # the list of waiting cells goes too: nothing holds its nodes, and it may name Structures that leave
                    arena\\waiting_cells := 0
                    arena\\waiting_lost := 1
""")
edit("builder.lm2", """            owed:
                slot :@@ (cast: (@@) structure\\storage) + at
""", """            # 1 where the cell still has the shape of one that waits for a name: a head `@` over a block, or a declaration of three cells whose last is a `0` or a
            # Frame `@`. More than wait is harmless: the four steps ask again and change nothing
            waits:
                slot :@@ (cast: (@@) structure\\storage) + at
                if: Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                head :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: head != 0 && Printer\\arena_name_word\\equals(arena head "@") != 0
                    return: 1
                if: length(body) != 3U
                    return: 0
                last :@@ (cast: (@@) body\\storage) + 2U
                said :@KernelLmx Names\\arena_slot\\lookup(arena last)
                if: said = 0
                    return: 0
                if: Printer\\arena_place\\field(arena last) = Printer\\field\\frame
                    return: Printer\\arena_name_word\\equals(arena said "@")
                if: Printer\\arena_name\\composite(arena said) != 0 || length(said) != 1U || ((cast: (@char) said\\storage))[0] != '0'
                    return: 0
                # `n :int 0` in the code of a method waits for nothing: owed asks only a TYPE with a mark
                marks :size_t 0U
                word :@KernelLmx Builder\\arena_slot_depth_to_ref_lmx\\pointed(arena (cast: (@@) body\\storage) + 1U @marks)
                return: (cast: (int) (word != 0 && marks != 0U))
            owed:
                slot :@@ (cast: (@@) structure\\storage) + at
""")
edit("builder.lm2", """                count :size_t 1U
                failed :int 0
                while: count != 0U && failed = 0
                    step :@BuilderStep (steps + (count - 1U))
""", """                count :size_t 1U
                failed :int 0
                # the cells that stood before `from` and wait: the four steps over each, where its Structure still stands under this root
                # after a collection the list is gone: this pass walks the old cells, as before the list, and lists them
                lost :int arena\\waiting_lost
                if: from != 0U && lost = 0
                    kept :@@ (cast: (@@) arena\\waiting_cells)
                    root_cells :@@ (cast: (@@) root\\storage)
                    while: kept != 0 && failed = 0
                        holder :@KernelLmx (cast: (@KernelLmx) kept[0])
                        index :size_t (cast: (size_t) (cast: (uintptr_t) kept[2]))
                        # an owed cell is completed only by a new root name that is its word; a text brings few names, so that is asked first
                        word :@KernelLmx (cast: (@KernelLmx) kept[3])
                        named :int (cast: (int) (word = 0))
                        fresh :size_t from
                        while: named = 0 && fresh < length(root)
                            if: Names\\arena_slot\\lookup(arena root_cells + fresh) = word
                                named := 1
                            fresh := fresh + 1U
                        top :@KernelLmx 0
                        if: named != 0
                            top := holder
                        while: top != 0 && top\\parent != 0 && top\\parent != root
                            top := top\\parent
                        stands :int 0
                        found :size_t 0U
                        while: top != 0 && top\\parent = root && stands = 0 && found < from
                            if: root_cells[found] = (cast: (@) top)
                                stands := 1
                            found := found + 1U
                        if: stands != 0 && index < length(holder)
                            was :@ ((cast: (@@) holder\\storage) + index)@
                            failed := Builder\\arena_structure_at_to_int\\owed(arena holder index)
                            if: failed = 0
                                failed := Builder\\arena_structure_at_to_int\\aimed(arena holder index)
                            if: failed = 0
                                failed := Builder\\arena_structure_at_to_int\\blocked(arena holder index)
                            if: failed = 0
                                failed := Builder\\arena_level_index_to_int\\typed(arena holder index)
                            if: ((cast: (@@) holder\\storage) + index)@ != was
                                settled_out@ := settled_out@ + 1U
                        kept := (cast: (@@) kept[1])
                while: count != 0U && failed = 0
                    step :@BuilderStep (steps + (count - 1U))
""")
edit("builder.lm2", "if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@) name) != slot@\n",
     "if: Records\\value\\type_of((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@) name) != slot@ && (built = 0 || count != 1U || lost != 0)\n")
edit("builder.lm2", """                        if: old != 0 && ((cast: (@@) at\\storage) + declared_at)@ != before
                            settled_out@ := settled_out@ + 1U
""", """                        if: old != 0 && ((cast: (@@) at\\storage) + declared_at)@ != before
                            settled_out@ := settled_out@ + 1U
                        if: failed = 0 && (old = 0 || (lost != 0 && from != 0U)) && at != root && Builder\\arena_structure_at_to_int\\waits(arena at declared_at) != 0
                            waiting :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 4U * sizeof(@) sys.alignof(@)))
                            if: waiting = 0
                                failed := 1
                            else:
                                waiting[0] := (cast: (@) at)
                                waiting[1] := arena\\waiting_cells
                                waiting[2] := (cast: (@) (cast: (uintptr_t) declared_at))
                                waiting[3] := 0
                                waited :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) at\\storage) + declared_at)@)
                                waited_head :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) at\\storage) + declared_at)
                                if: length(waited) = 3U && (waited_head = 0 || Printer\\arena_name_word\\equals(arena waited_head "@") = 0)
                                    if: Printer\\arena_place\\field(arena (cast: (@@) waited\\storage) + 2U) != Printer\\field\\frame
                                        word_marks :size_t 0U
                                        waiting[3] := (cast: (@) Builder\\arena_slot_depth_to_ref_lmx\\pointed(arena (cast: (@@) waited\\storage) + 1U @word_marks))
                                arena\\waiting_cells := (cast: (@) waiting)
""")
edit("builder.lm2", """                        declared_at := declared_at + 1U
                Memory\\address\\free(steps)
                return: failed
""", """                        declared_at := declared_at + 1U
                Memory\\address\\free(steps)
                if: failed = 0 && from != 0U
                    arena\\waiting_lost := 0
                return: failed
""")
print("ok")
