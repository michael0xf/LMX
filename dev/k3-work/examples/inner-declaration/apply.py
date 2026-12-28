#!/usr/bin/env python3
# A DECLARATION INSIDE AN EXPRESSION (LMX_semantics :606: «A declaration executed inside an expression follows ordinary declaration and type-checking rules and yields its
# assigned value»). Before the statement the place is declared, `name :TYPE 0`; in the expression the assignment `name := value` stands in the declaration's cell, so the
# order, the lazy branches, a `while:` condition and the conversion are those of an assignment. The graph is not changed: the statement is read through copies.
# Only a TYPE word of the system; a declaration that is a whole actual stays data, as before. Base: 6a9eb0ed1 (228). Usage: apply.py KERNELFOLDER
import pathlib, sys


def lay_in(name, pairs):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    if crlf:
        t = t.replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (name, old[:90], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    open(p, "w", newline="").write(t)


lay_in("walk.lm2", [
("""        state_slot_to_int_array:
""", """        state_slot_under_to_ref_ref:
            state :@WalkState
            slot :@@
            under :int
            found :@KernelLmx
            count :@size_t
            return: @@
            # the cell at slot as it is read where declarations inside expressions are lifted: the same cell, or a cell holding a copy; 0 where no memory is left.
            # found takes the declarations to make before the statement, in the order of their evaluation; under is not 0 inside an operator's operand
            rewritten:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field = Printer\\field\\declaration && under != 0
                    return: declared()
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\declaration
                    return: slot
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0 || length(node) = 0U
                    return: slot
                below :int under
                if: field = Printer\\field\\frame && label != 0 && Operations\\list_name_to_ref_sign\\row(state\\ops label) != 0
                    below := 1
                cells :@@ (cast: (@@) node\\storage)
                copy :@KernelLmx 0
                at :size_t 0U
                while: at < length(node)
                    got :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells + at below found count)
                    if: got = 0
                        return: 0
                    if: got != cells + at
                        if: copy = 0
                            copy := Graph\\arena_parent_count\\create(arena node\\parent length(node))
                            if: copy = 0 || (label != 0 && Names\\arena_address_record\\bind(arena (cast: (@) copy) label) != 0)
                                return: 0
                            Memory\\destination_source_count\\copy(copy\\storage node\\storage length(node) * sizeof(@))
                        fresh :@@ (cast: (@@) copy\\storage)
                        fresh[at] := got@
                    at := at + 1U
                if: copy = 0
                    return: slot
                carried :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\\storage)
                kept[0] := (cast: (@) copy)
                return: kept
            # the declaration at slot, `name :TYPE value` inside an expression: its bare declaration with 0 goes to found, the cell of `name := value` is given
            declared:
                arena :@KernelArena state\\arena
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: node = 0 || name = 0 || length(node) != 3U || count@ + 1U >= length(found)
                    return: slot
                cells :@@ (cast: (@@) node\\storage)
                type_name :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)
                if: Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\atom || type_name = 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) type_name\\storage) length(type_name)) = 0
                    return: slot
                bare :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent 3U)
                zero :@byte Literal\\arena_bytes_count\\literal(arena "0" 1U)
                if: bare = 0 || zero = 0 || Names\\arena_address_record\\bind(arena (cast: (@) bare) name) != 0 || Names\\arena_address_record\\bind(arena zero Names\\arena_bytes_count\\intern(arena "0" 1U)) != 0
                    return: 0
                bare_cells :@@ (cast: (@@) bare\\storage)
                bare_cells[0] := cells[0]
                bare_cells[1] := cells[1]
                bare_cells[2] := (cast: (@) zero)
                taken :@@ (cast: (@@) found\\storage)
                taken[count@] := (cast: (@) bare)
                count@ := count@ + 1U
                named :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                assign :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent 2U)
                if: named = 0 || assign = 0 || Names\\arena_address_record\\bind(arena named name) != 0 || Names\\arena_address_record\\bind(arena (cast: (@) assign) Names\\arena_bytes_count\\intern(arena ":=" 2U)) != 0
                    return: 0
                sides :@@ (cast: (@@) assign\\storage)
                sides[0] := (cast: (@) named)
                sides[1] := cells[2]
                carried :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\\storage)
                kept[0] := (cast: (@) assign)
                return: kept
        ---
        state_statement_to_ref_lmx:
            state :@WalkState
            slot :@@
            count :@size_t
            return: @KernelLmx
            # the statement at slot with the declarations inside its expressions lifted: its cells are the count declarations and then the statement; 0 where there is none.
            # Of an `if:` and a `while:` only the condition is the statement's own expression: the statements of the body are lifted each before itself
            lifted:
                arena :@KernelArena state\\arena
                count@ := 0U
                field :int Printer\\arena_place\\field(arena slot)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\declaration
                    return: 0
                found :@KernelLmx Graph\\arena_parent_count\\create(arena 0 17U)
                if: found = 0
                    return: 0
                got :@@ 0
                if: field = Printer\\field\\frame && label != 0 && (Printer\\arena_name_word\\equals(arena label "if") != 0 || Printer\\arena_name_word\\equals(arena label "while") != 0)
                    node :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: node = 0 || length(node) = 0U
                        return: 0
                    cells :@@ (cast: (@@) node\\storage)
                    condition :@@ Walk\\state_slot_under_to_ref_ref\\rewritten(state cells 0 found count)
                    if: condition = 0 || count@ = 0U
                        return: 0
                    copy :@KernelLmx Graph\\arena_parent_count\\create(arena node\\parent length(node))
                    if: copy = 0 || Names\\arena_address_record\\bind(arena (cast: (@) copy) label) != 0
                        return: 0
                    Memory\\destination_source_count\\copy(copy\\storage node\\storage length(node) * sizeof(@))
                    fresh :@@ (cast: (@@) copy\\storage)
                    fresh[0] := condition@
                    taken :@@ (cast: (@@) found\\storage)
                    taken[count@] := (cast: (@) copy)
                    return: found
                got := Walk\\state_slot_under_to_ref_ref\\rewritten(state slot 0 found count)
                if: got = 0 || count@ = 0U
                    return: 0
                whole :@@ (cast: (@@) found\\storage)
                whole[count@] := got@
                return: found
        ---
        state_slot_to_int_array:
"""),
("""                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
""", """                lifted_count :size_t 0U
                lifted :@KernelLmx Walk\\state_statement_to_ref_lmx\\lifted(state slot @lifted_count)
                if: lifted != 0
                    parts :@@ (cast: (@@) lifted\\storage)
                    each :size_t 0U
                    while: each < lifted_count
                        before :int Walk\\state_slot_indent_text_to_int\\statement(state parts + each indent text)
                        if: before != 0
                            return: before
                        each := each + 1U
                    slot := parts + lifted_count
                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
"""),
])

lay_in("interpreter.lm2", [
("""                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                # a cell of the frame's own group met as a statement""", """                walking_lift :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking_lift != 0
                    lifted_count :size_t 0U
                    lifted :@KernelLmx Walk\\state_statement_to_ref_lmx\\lifted(walking_lift slot @lifted_count)
                    if: lifted != 0
                        parts :@@ (cast: (@@) lifted\\storage)
                        each :size_t 0U
                        while: each < lifted_count
                            before :int Interpreter\\state_slot_to_int\\statement(state parts + each)
                            if: before != Interpreter\\flows\\next
                                return: before
                            each := each + 1U
                        slot := parts + lifted_count
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                # a cell of the frame's own group met as a statement"""),
])
