# speed, 27 December, for 229: the two walks of the whole graph for one name (declared_anywhere over every Structure reached; declared_else over the levels
# the root owns) are made once for all names: an open table of triples (name, a, b) in the walk's state, then one find a question. A table over its half, or a
# walk that stops short, leaves the old walk. apply.py KERNEL_FOLDER [check]  (with `check` every answer of a table is walked anew and compared)
import sys
d = sys.argv[1] + "/"
mode = sys.argv[2] if len(sys.argv) > 2 else ""
check = mode == "check"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
if mode == "old":
    # the kernel as it is, with one line a walk of the old two
    edit("walk.lm2", "                    walk :@GraphWalkState GraphWalk\\arena_structure\\open(arena top)\n                    if: walk = 0\n                        return: 1\n                    node :@KernelLmx top\n", "                    Platform\\text\\line(\"old anywhere\")\n                    walk :@GraphWalkState GraphWalk\\arena_structure\\open(arena top)\n                    if: walk = 0\n                        return: 1\n                    node :@KernelLmx top\n")
    edit("walk.lm2", "                if: Walk\\arena_level_name_slot_to_int\\declared_else(arena top_level name state\\form_slot) != 0\n", "                Platform\\text\\line(\"old elsewhere\")\n                if: Walk\\arena_level_name_slot_to_int\\declared_else(arena top_level name state\\form_slot) != 0\n")
    print("ok")
    sys.exit(0)
edit("layout.lm2", "            sought_words :@@, sought_answers :@char, sought_count :size_t, sought_room :size_t\n", """            sought_words :@@, sought_answers :@char, sought_count :size_t, sought_room :size_t
            # the names the graph declares, gathered by one walk (kernel/walk.lm2 gathered, elsewhere): triples of an open table of 65536, the root it was
            # gathered from, the names in it, and 1 in full where the table cannot answer
            declared_rows :@@, declared_top :@KernelLmx, declared_count :size_t, declared_full :int
            level_rows :@@, level_top :@KernelLmx, level_count :size_t, level_full :int
            # the collections of the arena when each was gathered: a collected graph is gathered again (the binds are not asked: they move at almost every question, and the walk is the cost)
            declared_at_binds :size_t, level_at_binds :size_t
""")
edit("walk.lm2", "                Memory\\address\\free(state\\sought_answers)\n", """                Memory\\address\\free(state\\sought_answers)
                if: state\\declared_rows != 0
                    Memory\\address\\free((cast: (@) state\\declared_rows))
                if: state\\level_rows != 0
                    Memory\\address\\free((cast: (@) state\\level_rows))
""")
edit("walk.lm2", "                answer :int Walk\\state_word_to_int\\looked_for(state word)\n                if: state\\sought_count >= state\\sought_room\n",
     "                answer :int Walk\\state_word_to_int\\gathered(state word)\n                if: state\\sought_count >= state\\sought_room\n")
answer = "                return: (cast: (int) ((bits & asked) != 0U))\n"
other = "                return: (cast: (int) (row[0] != 0 && (row[2] != 0 || row[1] != (cast: (@) state\\form_slot))))\n"
if check:
    answer = """                told :int (cast: (int) ((bits & asked) != 0U))
                if: told != Walk\\state_word_to_int\\looked_for(state word)
                    Platform\\text\\line("kept answer differs: declared anywhere")
                return: told
"""
    other = """                told :int (cast: (int) (row[0] != 0 && (row[2] != 0 || row[1] != (cast: (@) state\\form_slot))))
                if: told != Walk\\arena_level_name_slot_to_int\\declared_else(state\\arena top word state\\form_slot)
                    Platform\\text\\line("kept answer differs: declared elsewhere")
                return: told
"""
edit("walk.lm2", "            looked_for:\n                arena :@KernelArena state\\arena\n", """            # looked_for of the program's graph, by the table of one walk; asked only where code_root is not a source of its own (declared_anywhere)
            gathered:
                top :@KernelLmx state\\method
                while: top != 0 && top\\parent != 0
                    top := top\\parent
                if: top = 0
                    return: 1
                if: state\\declared_top != top || state\\declared_at_binds != state\\arena\\collections
                    state\\declared_at_binds := state\\arena\\collections
                    Walk\\state_level_to_int\\gather(state top)
                if: state\\declared_full != 0
                    return: Walk\\state_word_to_int\\looked_for(state word)
                row :@@ Walk\\rows_name_to_ref_ref\\at(state\\declared_rows word)
                bits :size_t (cast: (size_t) (cast: (uintptr_t) row[1]))
                asked :size_t 1U
                if: state\\type_asked != 0
                    asked := 2U
""" + answer + """            # declared_else from the root of state form_group, by the table of one walk
            elsewhere:
                top :@KernelLmx state\\form_group
                while: top\\parent != 0
                    top := top\\parent
                if: state\\level_top != top || state\\level_at_binds != state\\arena\\collections
                    state\\level_top := top
                    state\\level_at_binds := state\\arena\\collections
                    state\\level_count := 0U
                    state\\level_full := 0
                    if: state\\level_rows = 0
                        state\\level_rows := (cast: (@@) Memory\\count_size\\allocate(196608U sizeof(@)))
                    if: state\\level_rows = 0
                        state\\level_full := 1
                    else:
                        Memory\\destination_value_count\\fill(state\\level_rows 0 196608U * sizeof(@))
                        Walk\\state_level_to_int\\owned(state top)
                if: state\\level_full != 0
                    return: Walk\\arena_level_name_slot_to_int\\declared_else(state\\arena top word state\\form_slot)
                row :@@ Walk\\rows_name_to_ref_ref\\at(state\\level_rows word)
""" + other + """            looked_for:
                arena :@KernelArena state\\arena
""")
edit("walk.lm2", "                if: Walk\\arena_level_name_slot_to_int\\declared_else(arena top_level name state\\form_slot) != 0\n",
     "                if: Walk\\state_word_to_int\\elsewhere(state name) != 0\n")
edit("walk.lm2", "        # whether a word is held by no declaration, method, group, TYPE or door of the graph", """        # the row of name in an open table of 65536 triples (name, a, b) that is at most half held: the row that holds it, or the empty one it would take
        rows_name_to_ref_ref:
            rows :@@
            name :@KernelLmx
            return: @@
            at:
                slot :size_t (((cast: (size_t) (cast: (uintptr_t) name)) >> 4) * 2654435761U) % 65536U
                while: rows[3U * slot] != 0 && rows[3U * slot] != (cast: (@) name)
                    slot := (slot + 1U) % 65536U
                return: rows + 3U * slot
        ---
        # the two walks that fill the tables
        state_level_to_int:
            state :@WalkState
            node :@KernelLmx
            return: int
            # the walk of looked_for from the root node, to its end: for each name, bit 1 where a cell declares it for a value asked, bit 2 for a TYPE asked
            gather:
                arena :@KernelArena state\\arena
                state\\declared_top := node
                state\\declared_count := 0U
                state\\declared_full := 1
                if: state\\declared_rows = 0
                    state\\declared_rows := (cast: (@@) Memory\\count_size\\allocate(196608U sizeof(@)))
                if: state\\declared_rows = 0
                    return: 0
                Memory\\destination_value_count\\fill(state\\declared_rows 0 196608U * sizeof(@))
                walk :@GraphWalkState GraphWalk\\arena_structure\\open(arena node)
                if: walk = 0
                    return: 0
                here :@KernelLmx node
                here_head :@KernelLmx 0
                step :int GraphWalk\\step\\begin
                while: step != GraphWalk\\step\\over && step != GraphWalk\\step\\short && state\\declared_count < 32768U
                    if: step = GraphWalk\\step\\begin && here != 0
                        typed :int 0
                        status :int 0
                        if: here_head != 0 && length(here_head) != 0U && Walk\\state_view_to_ref_lmx\\classify(state here_head @status 0 0 Walk\\state_head_to_ref_lmx\\base(state here_head)) != 0
                            typed := 1
                        atom_bits :size_t 0U
                        if: typed != 0
                            atom_bits := 3U
                            if: Operations\\list_node_to_int\\usage(state\\ops here) = 2
                                atom_bits := 1U
                        cells :@@ (cast: (@@) here\\storage)
                        at :size_t 0U
                        while: at < length(here) && state\\declared_count < 32768U
                            name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                            if: name != 0
                                field :int Printer\\arena_place\\field(arena cells + at)
                                bits :size_t 0U
                                if: field = Printer\\field\\record || field = Printer\\field\\declaration || field = Printer\\field\\frame
                                    bits := 3U
                                if: field = Printer\\field\\atom
                                    bits := atom_bits
                                if: bits != 0U
                                    row :@@ Walk\\rows_name_to_ref_ref\\at(state\\declared_rows name)
                                    if: row[0] = 0
                                        row[0] := (cast: (@) name)
                                        state\\declared_count := state\\declared_count + 1U
                                    row[1] := (cast: (@) (cast: (uintptr_t) ((cast: (size_t) (cast: (uintptr_t) row[1])) | bits)))
                            at := at + 1U
                    step := GraphWalk\\walk_to_int\\step(walk)
                    if: step = GraphWalk\\step\\begin && walk\\again != 0
                        GraphWalk\\walk\\skip(walk)
                        here := 0
                    else:
                        here := walk\\place
                        here_head := walk\\name
                if: step = GraphWalk\\step\\over
                    state\\declared_full := 0
                GraphWalk\\walk\\close(walk)
                return: 0
            # the walk of declared_else, to its end: for each name, the first cell that has it, and 1 where a second one does
            owned:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node) && state\\level_full = 0
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: name != 0
                        row :@@ Walk\\rows_name_to_ref_ref\\at(state\\level_rows name)
                        if: row[0] = 0
                            row[0] := (cast: (@) name)
                            row[1] := (cast: (@) (cells + at))
                            state\\level_count := state\\level_count + 1U
                            if: state\\level_count >= 32768U
                                state\\level_full := 1
                        else:
                            row[2] := (cast: (@) name)
                    held :@@ cells + at
                    if: held@ != 0 && Records\\value\\type_of((cast: (@byte) held@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        inner :@KernelLmx (cast: (@KernelLmx) held@)
                        if: inner\\parent = node
                            Walk\\state_level_to_int\\owned(state inner)
                    at := at + 1U
                return: 0
        ---
        # whether a word is held by no declaration, method, group, TYPE or door of the graph""")
if mode == "count":
    edit("walk.lm2", "                state\\declared_top := node\n", "                state\\declared_top := node\n                Platform\\text\\line(\"gathered declared\")\n")
    edit("walk.lm2", "                    state\\level_count := 0U\n", "                    state\\level_count := 0U\n                    Platform\\text\\line(\"gathered level\")\n")
print("ok")
