# speed, 27 December: Walk arena_named_to_ref_ref found scans a body cell by cell, into every group under a modifier (the root: a thousand cells), and in 225 it is
# the head of the growth. A body asked more than eight times in a walk gets an index, `address of a name -> slot`, built by one pass in the order of the scan
# (the first name wins; a name the index lacks is not in the body). The graph does not change in a walk; the index lives in WalkState. Takes the place of
# cost225/apply.py. apply.py KERNEL_FOLDER (over the join of 225)
import sys

D = sys.argv[1] + "/"
def edit(f, old, new, count=1):
    s = open(D + f, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.replace("\r\n", "\n")
    assert s.count(old) == count, (f, old[:90], s.count(old))
    open(D + f, "w", encoding="utf-8", newline="").write(s.replace(old, new).replace("\n", nl))

edit("layout.lm2", """            still_slot :@@, still_names :@@
""", """            # the bodies Walk arena_state_named_to_ref_ref was asked about, 16 rows `body, asks, index, mask`
            indexed_bodies :@@, indexed_count :size_t
            still_slot :@@, still_names :@@
""")
edit("walk.lm2", """                Memory\\address\\free((cast: (@) state\\still_names))
""", """                Memory\\address\\free((cast: (@) state\\still_names))
                if: state\\indexed_bodies != 0
                    body_row :size_t 0U
                    while: body_row < state\\indexed_count
                        Memory\\address\\free(state\\indexed_bodies[4U * body_row + 2U])
                        body_row := body_row + 1U
                    Memory\\address\\free((cast: (@) state\\indexed_bodies))
""")
edit("walk.lm2", """        arena_holder_text_to_ref_lmx:
            arena :@KernelArena
""", """        # Walk arena_named_to_ref_ref found through an index of the names where one body is asked again and again (state may be 0: then it scans)
        arena_state_named_to_ref_ref:
            arena :@KernelArena
            state :@WalkState
            body :@KernelLmx
            name :@KernelLmx
            return: @@
            kept:
                if: state = 0 || body = 0 || name = 0
                    return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                if: state\\indexed_bodies = 0
                    state\\indexed_bodies := (cast: (@@) Memory\\count_size\\allocate(64U sizeof(@)))
                    if: state\\indexed_bodies = 0
                        return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                rows :@@ state\\indexed_bodies
                row :size_t 0U
                while: row < state\\indexed_count && rows[4U * row] != (cast: (@) body)
                    row := row + 1U
                if: row = state\\indexed_count
                    if: state\\indexed_count < 16U
                        rows[4U * row] := (cast: (@) body)
                        state\\indexed_count := state\\indexed_count + 1U
                    return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                if: rows[4U * row + 2U] = 0
                    asks :size_t (cast: (size_t) (cast: (uintptr_t) rows[4U * row + 1U])) + 1U
                    rows[4U * row + 1U] := (cast: (@) (cast: (uintptr_t) asks))
                    if: asks <= 8U
                        return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                    many :size_t Walk\\arena_named_to_size_t\\counted(arena body)
                    room :size_t 16U
                    while: room < many * 2U + 1U
                        room := room * 2U
                    made :@@ (cast: (@@) Memory\\count_size\\allocate(2U * room sizeof(@)))
                    if: made = 0
                        return: Walk\\arena_named_to_ref_ref\\found(arena body name)
                    Walk\\arena_named_to_int\\filled(arena body made room - 1U)
                    rows[4U * row + 2U] := (cast: (@) made)
                    rows[4U * row + 3U] := (cast: (@) (cast: (uintptr_t) (room - 1U)))
                table :@@ (cast: (@@) rows[4U * row + 2U])
                mask :size_t (cast: (size_t) (cast: (uintptr_t) rows[4U * row + 3U]))
                mixed :size_t ((cast: (size_t) (cast: (uintptr_t) name)) / sizeof(@) * 2654435761U)
                at :size_t ((mixed ^ (mixed >> 15U)) & mask)
                while: table[2U * at] != 0
                    if: table[2U * at] = (cast: (@) name)
                        return: (cast: (@@) table[2U * at + 1U])
                    at := (at + 1U) & mask
                return: 0
        ---
        # the cells the index of a body takes: those of a name whose kind is a frame, in the order of the scan
        arena_named_to_size_t:
            arena :@KernelArena
            body :@KernelLmx
            return: size_t
            counted:
                cells :@@ (cast: (@@) body\\storage)
                many :size_t 0U
                at :size_t 0U
                while: at < length(body)
                    slot :@@ cells + at
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: label != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                        many := many + 1U
                        if: Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Types\\value_to_ref_lmx\\family((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                            many := many + Walk\\arena_named_to_size_t\\counted(arena (cast: (@KernelLmx) slot@))
                    at := at + 1U
                return: many
        ---
        arena_named_to_int:
            arena :@KernelArena
            body :@KernelLmx
            table :@@
            mask :size_t
            return: int
            filled:
                cells :@@ (cast: (@@) body\\storage)
                at :size_t 0U
                while: at < length(body)
                    slot :@@ cells + at
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: label != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                        mixed :size_t ((cast: (size_t) (cast: (uintptr_t) label)) / sizeof(@) * 2654435761U)
                        put :size_t ((mixed ^ (mixed >> 15U)) & mask)
                        while: table[2U * put] != 0 && table[2U * put] != (cast: (@) label)
                            put := (put + 1U) & mask
                        if: table[2U * put] = 0
                            table[2U * put] := (cast: (@) label)
                            table[2U * put + 1U] := (cast: (@) slot)
                        if: Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Types\\value_to_ref_lmx\\family((cast: (@byte) slot@)) = Types\\arena_to_ref_lmx\\structure(arena)
                            Walk\\arena_named_to_int\\filled(arena (cast: (@KernelLmx) slot@) table mask)
                    at := at + 1U
                return: 0
        ---
        arena_holder_text_to_ref_lmx:
            arena :@KernelArena
            state :@WalkState
""")
# every asker that has a walk asks the kept answers
for old in ("arena top word)", "arena top module_name)", "arena top Names\\arena_bytes_count\\intern(arena \"Records\" 7U))", "arena top piece)",
            "arena top Names\\arena_bytes_count\\intern(arena module_word Memory\\text\\measure(module_word)))", "arena root registry)", "arena here step_name)"):
    edit("walk.lm2", "Walk\\arena_named_to_ref_ref\\found(" + old, "Walk\\arena_state_named_to_ref_ref\\kept(arena state " + old[len("arena "):])
edit("walk.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena top module_word)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state top module_word)")
edit("unit.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena root word_of)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state root word_of)")
edit("unit.lm2", "Walk\\arena_holder_text_to_ref_lmx\\module(arena root group_of)", "Walk\\arena_holder_text_to_ref_lmx\\module(arena state root group_of)")
print("ok")
