#!/usr/bin/env python3
# `.(d)` before a call (dev/k3-actors/fable/DEPTH-AND-RECEIVER-NAMES-20261227.md §1.2, slice 1): the call with one more named actual, `depth := (d)`, the last. One method makes that
# call, a copy of the call's node with the actual appended; both roads take it where they meet the cell of kind `depth`. A sign before which a depth stands keeps its refusal (slice 3).
# Base: 227. Usage: apply.py KERNELFOLDER
import pathlib, sys

K = pathlib.Path(sys.argv[1])


def lay_in(name, pairs):
    path = K / name
    s = open(path, newline="").read()
    r = "\r\n" in s
    if r:
        s = s.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:90], s.count(old))
        s = s.replace(old, new)
    if r:
        s = s.replace("\n", "\r\n")
    open(path, "w", newline="").write(s)


lay_in("layout.lm2", [("""            held_count :size_t, held_room :size_t, held_serial :size_t
""", """            held_count :size_t, held_room :size_t, held_serial :size_t
            # the calls made for `.(d)F(…)`: the cell written, and the cell of the call with `depth := (d)`
            depth_from :@@, depth_to :@@
            depth_count :size_t, depth_room :size_t
""")])

lay_in("walk.lm2", [
("""        state_slot_text_to_int:
""", """        state_slot_value_to_ref_lmx_depthed:
            state :@WalkState
            slot :@@
            value :@
            return: @KernelLmx
            # the call Frame at slot with one more named actual, `depth := value`, the last; 0 where it cannot be made
            appended:
                arena :@KernelArena state\\arena
                call :@KernelLmx (cast: (@KernelLmx) slot@)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: call = 0 || label = 0
                    return: 0
                copy :@KernelLmx Graph\\arena_parent_count\\create(arena call\\parent length(call) + 1U)
                if: copy = 0
                    return: 0
                made :@@ (cast: (@@) copy\\storage)
                Memory\\destination_source_count\\copy(made call\\storage length(call) * sizeof(@))
                assign :@KernelLmx Graph\\arena_parent_count\\create(arena copy 2U)
                named :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                if: assign = 0 || named = 0 || Names\\arena_address_record\\bind(arena named Names\\arena_bytes_count\\intern(arena "depth" 5U)) != 0
                    return: 0
                if: Names\\arena_address_record\\bind(arena (cast: (@) assign) Names\\arena_bytes_count\\intern(arena ":=" 2U)) != 0 || Names\\arena_address_record\\bind(arena (cast: (@) copy) label) != 0
                    return: 0
                sides :@@ (cast: (@@) assign\\storage)
                sides[0] := (cast: (@) named)
                sides[1] := value
                made[length(call)] := (cast: (@) assign)
                return: copy
        ---
        state_slot_to_ref_ref_depthed:
            state :@WalkState
            slot :@@
            return: @@
            # `.(d)F(…)`: the cell of the call F with one more named actual, `depth := (d)`, the last; 0 where slot is no depth over a call
            call:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\depth
                    return: 0
                at :size_t 0U
                while: at < state\\depth_count
                    if: state\\depth_from[at] = (cast: (@) slot)
                        return: (cast: (@@) state\\depth_to[at])
                    at := at + 1U
                dot :@KernelLmx (cast: (@KernelLmx) slot@)
                if: dot = 0 || length(dot) != 2U
                    return: 0
                cells :@@ (cast: (@@) dot\\storage)
                called :@@ cells + 1U
                if: Printer\\arena_place\\field(arena called) != Printer\\field\\frame
                    return: 0
                call :@KernelLmx (cast: (@KernelLmx) called@)
                label :@KernelLmx Names\\arena_slot\\lookup(arena called)
                if: call = 0 || label = 0
                    return: 0
                copy :@KernelLmx 0
                if: Printer\\arena_name_word\\equals(arena label "\\\\") != 0
                    # the call is the last step of a path: the path with that step made anew
                    if: length(call) < 2U
                        return: 0
                    steps :@@ (cast: (@@) call\\storage)
                    last :@@ steps + length(call) - 1U
                    if: Printer\\arena_place\\field(arena last) != Printer\\field\\frame
                        return: 0
                    stepped :@KernelLmx Walk\\state_slot_value_to_ref_lmx_depthed\\appended(state last (cast: (@) cells[0]))
                    if: stepped = 0
                        return: 0
                    copy := Graph\\arena_parent_count\\create(arena call\\parent length(call))
                    if: copy = 0 || Names\\arena_address_record\\bind(arena (cast: (@) copy) label) != 0
                        return: 0
                    laid :@@ (cast: (@@) copy\\storage)
                    Memory\\destination_source_count\\copy(laid call\\storage length(call) * sizeof(@))
                    laid[length(call) - 1U] := (cast: (@) stepped)
                else:
                    copy := Walk\\state_slot_value_to_ref_lmx_depthed\\appended(state called (cast: (@) cells[0]))
                    if: copy = 0
                        return: 0
                carrier :@KernelLmx Graph\\arena_parent_count\\create(arena call\\parent 1U)
                if: carrier = 0
                    return: 0
                kept :@@ (cast: (@@) carrier\\storage)
                kept[0] := (cast: (@) copy)
                if: state\\depth_count = state\\depth_room
                    wider :size_t state\\depth_room * 2U + 8U
                    froms :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    tos :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    if: froms = 0 || tos = 0
                        Memory\\address\\free(froms)
                        Memory\\address\\free(tos)
                        return: 0
                    at := 0U
                    while: at < state\\depth_count
                        froms[at] := state\\depth_from[at]
                        tos[at] := state\\depth_to[at]
                        at := at + 1U
                    Memory\\address\\free(state\\depth_from)
                    Memory\\address\\free(state\\depth_to)
                    state\\depth_from := froms
                    state\\depth_to := tos
                    state\\depth_room := wider
                state\\depth_from[state\\depth_count] := (cast: (@) slot)
                state\\depth_to[state\\depth_count] := (cast: (@) kept)
                state\\depth_count := state\\depth_count + 1U
                return: kept
        ---
        state_slot_text_to_int:
"""),
("""            statement:
                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
""", """            statement:
                dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state slot)
                if: dotted != 0
                    slot := dotted
                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
"""),
("""                out\\container := 0
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\literal || field = Printer\\field\\record
                    return: literal()
""", """                out\\container := 0
                dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state slot)
                if: dotted != 0
                    slot := dotted
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\literal || field = Printer\\field\\record
                    return: literal()
"""),
("""            whole:
                arena :@KernelArena state\\arena
                place :@@ value
                while: place != 0
                    if: place = call
""", """            whole:
                arena :@KernelArena state\\arena
                place :@@ value
                while: place != 0
                    # the value may be `.(d)F(…)`: the call that stands in this cell is the one with `depth := (d)`
                    dotted_value :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state place)
                    if: dotted_value != 0
                        place := dotted_value
                    if: place = call
"""),
("""            node:
                # a call that was taken out before the statement: its value is held in a local
                taken :size_t 0U
""", """            node:
                dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state slot)
                if: dotted != 0
                    slot := dotted
                # a call that was taken out before the statement: its value is held in a local
                taken :size_t 0U
"""),
])

lay_in("interpreter.lm2", [
("""            statement:
                arena :@KernelArena state\\arena
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
""", """            statement:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\depth
                    walking_depth :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking_depth = 0
                        return: Interpreter\\flows\\memory
                    dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(walking_depth slot)
                    if: dotted != 0
                        slot := dotted
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
"""),
("""            told:
                arena :@KernelArena state\\arena
                what :int Printer\\arena_place\\field(arena slot)
""", """            told:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\depth
                    walking_depth :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking_depth = 0
                        return: 0
                    dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(walking_depth slot)
                    if: dotted != 0
                        slot := dotted
                what :int Printer\\arena_place\\field(arena slot)
"""),
("""            computed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame || (""", """            computed:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\depth
                    walking_depth :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: walking_depth = 0
                        return: Interpreter\\flows\\memory
                    dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(walking_depth slot)
                    if: dotted != 0
                        slot := dotted
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame || ("""),
])
