#!/usr/bin/env python3
# A DECLARATION INSIDE AN EXPRESSION (LMX_semantics :1221: «A declaration executed inside an expression follows ordinary declaration and type-checking rules and yields its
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
                if: (field = Printer\\field\\declaration || field = Printer\\field\\record) && under != 0
                    return: declared()
                if: field != Printer\\field\\frame && field != Printer\\field\\group && field != Printer\\field\\declaration
                    return: slot
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0 || length(node) = 0U
                    return: slot
                # inside an operand of an operator a declaration is lifted; the actuals of a call start afresh (a declaration that is a whole actual stays data), a path and
                # `return:` are no operators, a group passes the question down
                below :int under
                if: field = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label "\\\\") = 0 && Printer\\arena_name_word\\equals(arena label "return") = 0
                    below := (cast: (int) (Operations\\list_name_to_ref_sign\\row(state\\ops label) != 0))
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
            # the declaration at slot inside an expression, `name :TYPE value`, settled into a record where the value is a literal: its bare declaration with 0 goes to
            # found, the cell of `name := value` is given; int and double
            declared:
                arena :@KernelArena state\\arena
                name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: name = 0 || slot@ = 0 || count@ + 1U >= length(found)
                    return: slot
                whole_type :@KernelLmx Literal\\arena_spelled\\system(arena "int")
                real_type :@KernelLmx Literal\\arena_spelled\\system(arena "double")
                type :@KernelLmx 0
                value :@ 0
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\record
                    type := Records\\value\\type_of((cast: (@byte) slot@))
                    if: type != whole_type && type != real_type
                        return: slot
                    spelled :@char (cast: (@char) Memory\\count_size\\allocate(64U 1U))
                    if: spelled = 0
                        return: 0
                    if: type = whole_type
                        c.snprintf(spelled 64U "%d" (cast: (@int) slot@)@)
                    else:
                        c.snprintf(spelled 64U "%.17g" (cast: (@double) slot@)@)
                    written :size_t Memory\\text\\measure(spelled)
                    literal :@byte Literal\\arena_bytes_count\\literal(arena spelled written)
                    if: literal = 0 || Names\\arena_address_record\\bind(arena literal Names\\arena_bytes_count\\intern(arena spelled written)) != 0
                        return: 0
                    Memory\\address\\free(spelled)
                    value := (cast: (@) literal)
                else:
                    node :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(node) != 3U
                        return: slot
                    cells :@@ (cast: (@@) node\\storage)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)
                    if: Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\atom || word = 0
                        return: slot
                    if: Printer\\arena_name_word\\equals(arena word "int") != 0
                        type := whole_type
                    if: Printer\\arena_name_word\\equals(arena word "double") != 0
                        type := real_type
                    if: type = 0
                        return: slot
                    value := cells[2]
                whole_zero :int 0
                real_zero :double 0.0
                bare :@byte 0
                if: type = whole_type
                    bare := Records\\arena_description_source\\write(arena type @whole_zero)
                else:
                    bare := Records\\arena_description_source\\write(arena type @real_zero)
                if: bare = 0 || Names\\arena_address_record\\bind(arena bare name) != 0
                    return: 0
                taken :@@ (cast: (@@) found\\storage)
                taken[count@] := (cast: (@) bare)
                count@ := count@ + 1U
                named :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                parent :@KernelLmx state\\method
                assign :@KernelLmx Graph\\arena_parent_count\\create(arena parent 2U)
                if: named = 0 || assign = 0 || Names\\arena_address_record\\bind(arena named name) != 0 || Names\\arena_address_record\\bind(arena (cast: (@) assign) Names\\arena_bytes_count\\intern(arena ":=" 2U)) != 0
                    return: 0
                sides :@@ (cast: (@@) assign\\storage)
                sides[0] := (cast: (@) named)
                sides[1] := value
                carried :@KernelLmx Graph\\arena_parent_count\\create(arena parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\\storage)
                kept[0] := (cast: (@) assign)
                return: kept
        ---
        state_lifted_to_int:
            state :@WalkState
            found :@KernelLmx
            count :size_t
            return: int
            # the declarations lifted out of statements of the method, kept so that its block shows them to a later look for the name
            remembered:
                arena :@KernelArena state\\arena
                if: state\\lift_method != state\\method
                    state\\lift_method := state\\method
                    state\\lift_used := 0U
                if: state\\lift_scope = 0
                    state\\lift_scope := Graph\\arena_parent_count\\create(arena 0 64U)
                if: state\\lift_scope = 0
                    return: 0
                kept :@@ (cast: (@@) state\\lift_scope\\storage)
                made :@@ (cast: (@@) found\\storage)
                at :size_t 0U
                while: at < count && state\\lift_used < 64U
                    kept[state\\lift_used] := made[at]
                    state\\lift_used := state\\lift_used + 1U
                    at := at + 1U
                return: 0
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
                    Walk\\state_lifted_to_int\\remembered(state found count@)
                    return: found
                # a block is written like a call, `name:`; only these statements have expressions of their own here: an assignment or another sign, `return:`, a path, a declaration
                if: field = Printer\\field\\frame && (label = 0 || (Printer\\arena_name_word\\equals(arena label "return") = 0 && Printer\\arena_name_word\\equals(arena label "\\\\") = 0 && Operations\\list_name_to_ref_sign\\row(state\\ops label) = 0))
                    return: 0
                got := Walk\\state_slot_under_to_ref_ref\\rewritten(state slot 0 found count)
                if: got = 0 || count@ = 0U
                    return: 0
                Walk\\state_lifted_to_int\\remembered(state found count@)
                whole :@@ (cast: (@@) found\\storage)
                whole[count@] := got@
                return: found
        ---
        state_slot_to_int_array:
"""),
("""                    if: index\\keys[entry - 1U] = (cast: (@) state\\wanted)
                        if: index\\cells[entry - 1U] >= limit
                            break
                        if: index\\cells[entry - 1U] < length(container)
                            Walk\\state_container_cell_into_to_int\\visit(state container index\\cells[entry - 1U] into)
                    entry := index\\next[entry - 1U]
""", """                    if: index\\keys[entry - 1U] = (cast: (@) state\\wanted)
                        if: index\\cells[entry - 1U] >= limit
                            break
                        if: index\\cells[entry - 1U] < length(container)
                            Walk\\state_container_cell_into_to_int\\visit(state container index\\cells[entry - 1U] into)
                    entry := index\\next[entry - 1U]
                if: into\\hits = hits_before && state\\lift_used != 0U && container = state\\lift_method
                    lifted_cells :@@ (cast: (@@) state\\lift_scope\\storage)
                    seen :size_t 0U
                    while: seen < state\\lift_used
                        if: Names\\arena_slot\\lookup(state\\arena lifted_cells + seen) = state\\wanted
                            Walk\\state_container_cell_into_to_int\\visit(state state\\lift_scope seen into)
                        seen := seen + 1U
"""),
("""                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
""", """                lifted_count :size_t 0U
                lifted :@KernelLmx Walk\\state_statement_to_ref_lmx\\lifted(state slot @lifted_count)
                if: lifted != 0
                    parts :@@ (cast: (@@) lifted\\storage)
                    each :size_t 0U
                    while: each < lifted_count
                        # the local is declared by the translator's own line, `name :TYPE 0`: a record made here has no text of its own to write
                        made_name :@KernelLmx Names\\arena_slot\\lookup(state\\arena parts + each)
                        made_type :@KernelLmx Records\\value\\type_of((cast: (@byte) parts[each]))
                        if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_name_to_int\\add(text made_name) != 0
                            return: 2
                        if: made_type = Literal\\arena_spelled\\system(state\\arena "double")
                            if: LowerOut\\text_word_to_int\\add(text " :double 0\\n") != 0
                                return: 2
                        else:
                            if: LowerOut\\text_word_to_int\\add(text " :int 0\\n") != 0
                                return: 2
                        each := each + 1U
                    slot := parts + lifted_count
                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)
"""),
])

lay_in("layout.lm2", [
("""            held_count :size_t, held_room :size_t, held_serial :size_t
""", """            held_count :size_t, held_room :size_t, held_serial :size_t
            lift_method :@KernelLmx
            lift_scope :@KernelLmx
            lift_used :size_t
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
