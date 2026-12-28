#!/usr/bin/env python3
# A call of an operation by its canonical name, `` `+`(a, b) ``, `` `var++`(x) ``, `` `?:`(a, b, c) `` (DEPTH-AND-RECEIVER-NAMES-20261227, part 2; LMX_semantics 14.2): where the program
# declares no name with the quotes, the call is the occurrence of the sign. It is read as that, a copy of the call's node headed by the sign, by the same method that reads `.(d)` (the cell is
# not rewritten); so the roles, the lazy branches of `?:` and the failures are asked as for the sign. Base: depth-call laid. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")


def lay(old, new):
    global t
    assert t.count(old) == 1, (old[:90], t.count(old))
    t = t.replace(old, new)


lay("""            call:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\depth
                    return: 0
                at :size_t 0U
                while: at < state\\depth_count
                    if: state\\depth_from[at] = (cast: (@) slot)
                        return: (cast: (@@) state\\depth_to[at])
                    at := at + 1U
""", """            call:
                arena :@KernelArena state\\arena
                at :size_t 0U
                while: at < state\\depth_count
                    if: state\\depth_from[at] = (cast: (@) slot)
                        return: (cast: (@@) state\\depth_to[at])
                    at := at + 1U
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    return: Walk\\state_slot_to_ref_ref_quoted\\sign(state slot)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\depth
                    return: 0
""")

lay("""        state_slot_to_ref_ref_depthed:
""", """        state_slot_to_ref_ref_quoted:
            state :@WalkState
            slot :@@
            return: @@
            # `` `X`(…) `` where X is a sign and the program declares no `` `X` ``: the cell of the Frame headed X, the occurrence of the sign; else 0
            sign:
                arena :@KernelArena state\\arena
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: label = 0 || length(label) < 3U
                    return: 0
                chars :@char (cast: (@char) label\\storage)
                if: chars[0] != '`' || chars[length(label) - 1U] != '`'
                    return: 0
                inner :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + 1U length(label) - 2U)
                if: inner = 0
                    return: 0
                row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\ops inner)
                if: row = 0 || row\\kind = 0
                    return: 0
                # the program's own declaration of the exact name is the answer (OPERATION_FORMS 8.2). The statements of a body are cells named by their heads too,
                # so a cell of that name is a declaration only as a field, a record, or a block that declares or returns: a statement `` `+=`(x, 2) `` is none
                holder :@KernelLmx state\\method
                if: state\\origin != 0
                    holder := state\\origin
                returns :@KernelLmx Names\\arena_bytes_count\\intern(arena "return" 6U)
                while: holder != 0
                    held_of :@@ (cast: (@@) holder\\storage)
                    each :size_t 0U
                    while: each < length(holder)
                        if: Names\\arena_slot\\lookup(arena held_of + each) = label
                            kind_of :int Printer\\arena_place\\field(arena held_of + each)
                            if: kind_of = Printer\\field\\declaration || kind_of = Printer\\field\\record
                                return: 0
                            under :@KernelLmx (cast: (@KernelLmx) held_of[each])
                            if: under != 0 && Records\\value\\type_of((cast: (@byte) under)) = Types\\arena_to_ref_lmx\\structure(arena)
                                under_cells :@@ (cast: (@@) under\\storage)
                                below :size_t 0U
                                while: below < length(under)
                                    under_kind :int Printer\\arena_place\\field(arena under_cells + below)
                                    if: under_kind = Printer\\field\\declaration || under_kind = Printer\\field\\record || Names\\arena_slot\\lookup(arena under_cells + below) = returns
                                        return: 0
                                    below := below + 1U
                        each := each + 1U
                    holder := holder\\parent
                call :@KernelLmx (cast: (@KernelLmx) slot@)
                copy :@KernelLmx Graph\\arena_parent_count\\create(arena call\\parent length(call))
                if: call = 0 || copy = 0 || Names\\arena_address_record\\bind(arena (cast: (@) copy) inner) != 0
                    return: 0
                Memory\\destination_source_count\\copy(copy\\storage call\\storage length(call) * sizeof(@))
                carrier :@KernelLmx Graph\\arena_parent_count\\create(arena call\\parent 1U)
                if: carrier = 0
                    return: 0
                kept :@@ (cast: (@@) carrier\\storage)
                kept[0] := (cast: (@) copy)
                # in an expression the occurrence stands in brackets, so that `` `+`(a, b) * 10 `` is `(a + b) * 10`; where it is a statement the brackets are taken off
                if: row\\kind != 0
                    bracketed :@KernelLmx Graph\\arena_parent_count\\create(arena call\\parent 1U)
                    if: bracketed = 0
                        return: 0
                    inside :@@ (cast: (@@) bracketed\\storage)
                    inside[0] := (cast: (@) copy)
                    kept[0] := (cast: (@) bracketed)
                if: state\\depth_count = state\\depth_room
                    wider :size_t state\\depth_room * 2U + 8U
                    froms :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    tos :@@ (cast: (@@) Memory\\count_size\\allocate(wider sizeof(@)))
                    if: froms = 0 || tos = 0
                        Memory\\address\\free(froms)
                        Memory\\address\\free(tos)
                        return: 0
                    at :size_t 0U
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
        state_slot_to_ref_ref_depthed:
""")
lay("""                dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state slot)
                if: dotted != 0
                    slot := dotted
                scoped_at :int""", """                dotted :@@ Walk\\state_slot_to_ref_ref_depthed\\call(state slot)
                if: dotted != 0
                    slot := dotted
                    if: Printer\\arena_place\\field(state\\arena slot) = Printer\\field\\group
                        slot := (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage)
                scoped_at :int""")

# a sign written by its canonical name writes as the sign does: else an Array that only `` `var++`(items[0]) `` writes is made a constant table, and the program dies writing it
lay("""                        if: Walk\\lmx_text_to_int\\among(label "@ var@ ++ --") != 0
                            below := 1
""", """                        if: length(label) > 2U && ((cast: (@char) label\\storage))[0] = '`'
                            written_sign :@KernelLmx Names\\arena_bytes_count\\intern(arena (cast: (@char) label\\storage) + 1U length(label) - 2U)
                            if: written_sign != 0 && Walk\\lmx_text_to_int\\among(written_sign "var++ ++var var-- --var ++ -- @ var@ := += -= *= /= %= &= |= ^= <<= >>= **=") != 0
                                below := 1
                        if: Walk\\lmx_text_to_int\\among(label "@ var@ ++ --") != 0
                            below := 1
""")

# the same in the other analysis of an Array that is only read (the one that makes it a constant table)
lay("""                field :int Printer\\arena_place\\field(arena slot)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\atom
                    return: (cast: (int) (Walk\\lmx_lmx_to_int_holds\\bounded(word name) = 0))
""", """                field :int Printer\\arena_place\\field(arena slot)
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\atom
                    return: (cast: (int) (Walk\\lmx_lmx_to_int_holds\\bounded(word name) = 0))
                if: word != 0 && field = Printer\\field\\frame && length(word) > 2U && ((cast: (@char) word\\storage))[0] = '`'
                    word := Names\\arena_bytes_count\\intern(arena (cast: (@char) word\\storage) + 1U length(word) - 2U)
""")

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)

pi = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
s = open(pi, newline="").read()
r = "\r\n" in s
if r:
    s = s.replace("\r\n", "\n")
old = "if: Printer\\arena_place\\field(arena slot) = Printer\\field\\depth\n"
assert s.count(old) == 3, s.count(old)
s = s.replace(old, "if: Printer\\arena_place\\field(arena slot) = Printer\\field\\depth || Printer\\arena_place\\field(arena slot) = Printer\\field\\frame\n")
if r:
    s = s.replace("\n", "\r\n")
open(pi, "w", newline="").write(s)
