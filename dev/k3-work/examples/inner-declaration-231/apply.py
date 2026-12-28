#!/usr/bin/env python3
# A DECLARATION INSIDE AN EXPRESSION (LMX_semantics :1221: «A declaration executed inside an expression retains ordinary declaration/admission and scope rules; its value
# is the value assigned»). One part; it replaces inner-declaration and inner-declaration-all. Translator: before the statement the name is declared, and in the
# expression the assignment or the read of the name stands at the declaration's place; the graph is not changed, the statement is read through copies, and nothing is
# made where there is nothing to lift. Interpreter: nothing is lifted — the declaration met where an expression is computed runs as a statement and yields the place.
# Base: 229 (96304a03b) and what follows it. Usage: apply.py KERNELFOLDER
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


SCAN = r'''                if: into\hits = hits_before && state\lift_used != 0U && container = state\lift_method
                    lifted_cells :@@ (cast: (@@) state\lift_scope\storage)
                    seen :size_t 0U
                    while: seen < state\lift_used
                        if: Names\arena_slot\lookup(state\arena lifted_cells + seen) = state\wanted
                            Walk\state_container_cell_into_to_int\visit(state state\lift_scope seen into)
                        seen := seen + 1U
'''
HOOK = r'''                lifted_count :size_t 0U
                lifted :@KernelLmx Walk\state_statement_to_ref_lmx\lifted(state slot @lifted_count)
                if: lifted != 0
                    parts :@@ (cast: (@@) lifted\storage)
                    each :size_t 0U
                    while: each < lifted_count
                        before :int Walk\state_slot_indent_text_to_int\statement(state parts + each indent text)
                        if: before != 0
                            return: before
                        each := each + 1U
                    Walk\state_lifted_to_int\remembered(state lifted lifted_count)
                    slot := parts + lifted_count
'''
GROUPS = r'''        state_slot_under_to_int:
            state :@WalkState
            slot :@@
            under :int
            return: int
            # WHERE A DECLARATION IS EXECUTED (LMX_semantics :1221): `under` is 0 at the level of a statement, 1 inside an operand (lifted), 2 at an actual of a call,
            # 3 inside an operand of an actual. An actual starts afresh: a declaration there is data and a group there is a piece, whose statements are lifted each in its
            # own place when the piece is written; so is the operand of a named actual `name := (…)`, where `:=` names the input (7.6.1); a literal Structure `@(…)`
            # holds fields. In an operand of an actual `name := value` would write the CALLEE's place (:1217), so there the whole declaration is made before the statement.
            # 4 inside DATA (a group of several fields, `@(…)`, the value under a bare `:@` or a Structure's declaration): its declarations are fields and declare nothing
            # in the method; an operand inside a field's value is computed by the method, so a declaration there is lifted
            # what the cell passes down to its parts
            below:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: field = Printer\field\group && under != 2
                    several :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: several != 0 && length(several) != 1U
                        return: 4
                if: field != Printer\field\frame || label = 0 || Printer\arena_name_word\equals(arena label "\\") != 0
                    return: under
                if: Printer\arena_name_word\equals(arena label "@") != 0
                    return: 4
                if: Printer\arena_name_word\equals(arena label ":=") != 0
                    if: under = 2 || under = 3
                        return: under
                    return: 1
                if: (Operations\list_name_to_ref_sign\row(state\ops label) != 0 || Printer\arena_name_word\equals(arena label "return") != 0 || Printer\arena_name_word\equals(arena label "cast") != 0)
                    if: under = 2 || under = 3
                        return: 3
                    return: 1
                return: 2
            # 1 where a declaration under the cell is to be lifted; nothing is made and nothing copied
            holds:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field = Printer\field\group && under = 2
                    return: 0
                if: (field = Printer\field\declaration || field = Printer\field\record) && (under = 1 || under = 3)
                    return: 1
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\declaration
                    return: 0
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0
                    return: 0
                passed :int Walk\state_slot_under_to_int\below(state slot under)
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    if: Walk\state_slot_under_to_int\holds(state cells + at Walk\state_int_size_int_int_to_int\initial(state field at under passed node)) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_int_size_int_int_to_int:
            state :@WalkState
            field :int
            at :size_t
            under :int
            below :int
            node :@KernelLmx
            return: int
            # an initial value is an expression of the declaration that runs: it is lifted from; under a bare `:@`, `:lmx` or a Structure's TYPE it is data
            initial:
                if: field != Printer\field\declaration || at != 2U || under = 2
                    return: below
                arena :@KernelArena state\arena
                if: node != 0 && length(node) >= 2U
                    cells :@@ (cast: (@@) node\storage)
                    word :@KernelLmx Names\arena_slot\lookup(arena cells + 1U)
                    if: Printer\arena_place\field(arena cells + 1U) = Printer\field\atom && word != 0
                        bytes :@char (cast: (@char) word\storage)
                        i :size_t 0U
                        while: i < length(word) && bytes[i] = '@'
                            i := i + 1U
                        if: (i = length(word) && i != 0U) || Printer\arena_name_word\equals(arena word "lmx") != 0
                            return: 4
                        if: i = 0U && Types\arena_bytes_description\get(arena bytes length(word)) = 0 && Walk\state_name_to_ref_lmx\structure(state word) != 0
                            return: 4
                if: under = 3
                    return: 3
                return: 1
        ---
        state_slot_under_to_ref_ref:
            state :@WalkState
            slot :@@
            under :int
            found :@KernelLmx
            count :@size_t
            return: @@
            # the cell at slot as it is read where declarations inside expressions are lifted: the same cell, or a cell holding a copy; 0 where no memory is left.
            # found takes the declarations to make before the statement, in the order of their evaluation; under is not 0 inside an operator's operand
            rewritten:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: field = Printer\field\group && under = 2
                    return: slot
                if: (field = Printer\field\declaration || field = Printer\field\record) && (under = 1 || under = 3)
                    return: declared()
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\declaration
                    return: slot
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0 || length(node) = 0U
                    return: slot
                # inside an operand of an operator a declaration is lifted; the actuals of a call start afresh (a declaration that is a whole actual stays data), a path and
                # `return:` are no operators, a group passes the question down
                below :int Walk\state_slot_under_to_int\below(state slot under)
                cells :@@ (cast: (@@) node\storage)
                copy :@KernelLmx 0
                at :size_t 0U
                while: at < length(node)
                    here :int Walk\state_int_size_int_int_to_int\initial(state field at under below node)
                    got :@@ Walk\state_slot_under_to_ref_ref\rewritten(state cells + at here found count)
                    if: got = 0
                        return: 0
                    if: got != cells + at
                        if: copy = 0
                            copy := Graph\arena_parent_count\create(arena node\parent length(node))
                            if: copy = 0 || (label != 0 && Names\arena_address_record\bind(arena (cast: (@) copy) label) != 0)
                                return: 0
                            Memory\destination_source_count\copy(copy\storage node\storage length(node) * sizeof(@))
                        fresh :@@ (cast: (@@) copy\storage)
                        fresh[at] := got@
                    at := at + 1U
                if: copy = 0
                    return: slot
                carried :@KernelLmx Graph\arena_parent_count\create(arena node\parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\storage)
                kept[0] := (cast: (@) copy)
                return: kept
            # the declaration at slot inside an expression: before the statement the name is declared by the declaration's own road, whatever its TYPE, and in the
            # expression `name := value` stands at its place. A declaration settled into a record holds a literal: the record runs as it is, its text gives the literal
            declared:
                arena :@KernelArena state\arena
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: name = 0 || slot@ = 0 || count@ + 1U >= length(found)
                    return: slot
                value :@ 0
                before :@ 0
                # a record holds a literal: what the statement read is the name, but a `while:` condition is made again at every check and assigns the literal again
                settled :int (cast: (int) (Printer\arena_place\field(arena slot) = Printer\field\record))
                if: Printer\arena_place\field(arena slot) = Printer\field\record
                    written :@KernelLmx WalkText\arena_slot_to_lmx\item(arena slot)
                    if: written = 0
                        return: slot
                    bytes :@char (cast: (@char) written\storage)
                    at :size_t length(name)
                    while: at < length(written) && bytes[at] = ' '
                        at := at + 1U
                    while: at < length(written) && bytes[at] != ' '
                        at := at + 1U
                    while: at < length(written) && bytes[at] = ' '
                        at := at + 1U
                    if: at >= length(written)
                        return: slot
                    literal :@byte Literal\arena_bytes_count\literal(arena bytes + at length(written) - at)
                    if: literal = 0 || Names\arena_address_record\bind(arena literal Names\arena_bytes_count\intern(arena bytes + at length(written) - at)) != 0
                        return: 0
                    value := (cast: (@) literal)
                    before := slot@
                else:
                    node :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(node) != 3U
                        return: slot
                    cells :@@ (cast: (@@) node\storage)
                    # a declaration inside the value is lifted first, in the order of evaluation
                    inner :@@ Walk\state_slot_under_to_ref_ref\rewritten(state cells + 2U Walk\state_int_size_int_int_to_int\initial(state Printer\field\declaration 2U under 1 node) found count)
                    if: inner = 0
                        return: 0
                    if: count@ + 1U >= length(found)
                        return: slot
                    bare :@KernelLmx Graph\arena_parent_count\create(arena node\parent 3U)
                    zero :@byte Literal\arena_bytes_count\literal(arena "0" 1U)
                    if: bare = 0 || zero = 0 || Names\arena_address_record\bind(arena (cast: (@) bare) name) != 0 || Names\arena_address_record\bind(arena zero Names\arena_bytes_count\intern(arena "0" 1U)) != 0
                        return: 0
                    bare_cells :@@ (cast: (@@) bare\storage)
                    bare_cells[0] := cells[0]
                    bare_cells[1] := cells[1]
                    bare_cells[2] := (cast: (@) zero)
                    if: under = 3
                        bare_cells[2] := inner@
                    value := inner@
                    before := (cast: (@) bare)
                taken :@@ (cast: (@@) found\storage)
                taken[count@] := before
                count@ := count@ + 1U
                named :@byte Records\arena_description\fresh(arena Types\arena_to_ref_lmx\name(arena))
                if: under = 3 || (settled != 0 && state\lift_repeats = 0)
                    read_carried :@KernelLmx Graph\arena_parent_count\create(arena state\method 1U)
                    if: named = 0 || read_carried = 0 || Names\arena_address_record\bind(arena named name) != 0
                        return: 0
                    read_kept :@@ (cast: (@@) read_carried\storage)
                    read_kept[0] := (cast: (@) named)
                    return: read_kept
                parent :@KernelLmx state\method
                assign :@KernelLmx Graph\arena_parent_count\create(arena parent 2U)
                if: named = 0 || assign = 0 || Names\arena_address_record\bind(arena named name) != 0 || Names\arena_address_record\bind(arena (cast: (@) assign) Names\arena_bytes_count\intern(arena ":=" 2U)) != 0
                    return: 0
                sides :@@ (cast: (@@) assign\storage)
                sides[0] := (cast: (@) named)
                sides[1] := value
                carried :@KernelLmx Graph\arena_parent_count\create(arena parent 1U)
                if: carried = 0
                    return: 0
                kept :@@ (cast: (@@) carried\storage)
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
                arena :@KernelArena state\arena
                if: state\lift_method != state\method
                    state\lift_method := state\method
                    state\lift_used := 0U
                if: state\lift_scope = 0
                    state\lift_scope := Graph\arena_parent_count\create(arena 0 64U)
                if: state\lift_scope = 0
                    return: 0
                kept :@@ (cast: (@@) state\lift_scope\storage)
                made :@@ (cast: (@@) found\storage)
                at :size_t 0U
                while: at < count && state\lift_used < 64U
                    kept[state\lift_used] := made[at]
                    state\lift_used := state\lift_used + 1U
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
                arena :@KernelArena state\arena
                count@ := 0U
                field :int Printer\arena_place\field(arena slot)
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: field != Printer\field\frame && field != Printer\field\declaration
                    return: 0
                # nothing is made until something to lift is found: a statement without such a declaration costs no cell of the arena
                if: Walk\state_slot_under_to_int\holds(state slot 0) = 0
                    return: 0
                found :@KernelLmx Graph\arena_parent_count\create(arena 0 17U)
                if: found = 0
                    return: 0
                got :@@ 0
                if: field = Printer\field\frame && label != 0 && (Printer\arena_name_word\equals(arena label "if") != 0 || Printer\arena_name_word\equals(arena label "while") != 0)
                    node :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: node = 0 || length(node) = 0U
                        return: 0
                    cells :@@ (cast: (@@) node\storage)
                    state\lift_repeats := (cast: (int) (Printer\arena_name_word\equals(arena label "while") != 0))
                    condition :@@ Walk\state_slot_under_to_ref_ref\rewritten(state cells 1 found count)
                    state\lift_repeats := 0
                    if: condition = 0 || count@ = 0U
                        return: 0
                    copy :@KernelLmx Graph\arena_parent_count\create(arena node\parent length(node))
                    if: copy = 0 || Names\arena_address_record\bind(arena (cast: (@) copy) label) != 0
                        return: 0
                    Memory\destination_source_count\copy(copy\storage node\storage length(node) * sizeof(@))
                    fresh :@@ (cast: (@@) copy\storage)
                    fresh[0] := condition@
                    taken :@@ (cast: (@@) found\storage)
                    taken[count@] := (cast: (@) copy)
                    return: found
                # a block is written like a call, `name:`; a frame that is no sign, no `return:` and no path is lifted from where it calls a method of another node
                if: field = Printer\field\frame && (label = 0 || (Printer\arena_name_word\equals(arena label "return") = 0 && Printer\arena_name_word\equals(arena label "\\") = 0 && Operations\list_name_to_ref_sign\row(state\ops label) = 0))
                    called :@KernelLmx 0
                    if: label != 0 && Builder\arena_word_to_int\statement(arena label) = 0
                        called := Walk\state_name_to_ref_lmx\structure(state label)
                    if: called = 0 || (cast: (@) called) = slot@
                        return: 0
                got := Walk\state_slot_under_to_ref_ref\rewritten(state slot 0 found count)
                if: got = 0 || count@ = 0U
                    return: 0
                whole :@@ (cast: (@@) found\storage)
                whole[count@] := got@
                return: found
        ---
'''

lay_in("walk.lm2", [
    ("                    entry := index\\next[entry - 1U]\n                return: 0\n        ---\n        state_known_cell_block_into_to_int:\n",
     "                    entry := index\\next[entry - 1U]\n" + SCAN + "                return: 0\n        ---\n        state_known_cell_block_into_to_int:\n"),
    ("                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)\n",
     HOOK + "                scoped_at :int Walk\\state_slot_indent_text_to_int_finally\\met(state slot indent text)\n"),
    ("        state_slot_to_int_array:\n", GROUPS + "        state_slot_to_int_array:\n"),
])

lay_in("layout.lm2", [
    ("""            held_count :size_t, held_room :size_t, held_serial :size_t
""", """            held_count :size_t, held_room :size_t, held_serial :size_t
            lift_method :@KernelLmx
            lift_scope :@KernelLmx
            lift_used :size_t
            lift_repeats :int
"""),
])

lay_in("interpreter.lm2", [
    ("""                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                if: what = Builder\\cells\\value
                    held :@byte (cast: (@byte) slot@)
                    answer :@StaticValue state\\answer
""", """                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a declaration executed inside an expression (LMX_semantics :1221): it declares in the activation as at a line of its own and yields what the place holds
                if: what = Builder\\cells\\declaration && Names\\arena_slot\\lookup(arena slot) != 0
                    made :int Interpreter\\state_slot_to_int\\statement(state slot)
                    if: made != Interpreter\\flows\\next
                        return: made
                    held_place :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena slot))
                    if: held_place = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "a declaration inside an expression whose place is not found is not interpreted yet")
                    return: Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) held_place@) state\\answer)
                if: what = Builder\\cells\\value
                    held :@byte (cast: (@byte) slot@)
                    answer :@StaticValue state\\answer
"""),
    ("""                        value_at :@@ (cast: (@@) holder\\storage) + 2U
                        if: Builder\\list_place_to_int\\cell(state\\list value_at) = Builder\\cells\\block && length((cast: (@KernelLmx) value_at@)) > 1U && Printer\\arena_name_word\\equals(arena head "@") != 0
""", """                        value_at :@@ (cast: (@@) holder\\storage) + 2U
                        # under a bare `:@` or `:lmx` the value is a Structure: a declaration there is its field, none of the method's (as the released kernel, no value of
                        # such a Structure of one field is interpreted)
                        written_value :@@ value_at
                        while: Printer\\arena_place\\field(arena written_value) = Printer\\field\\group && length((cast: (@KernelLmx) written_value@)) = 1U
                            written_value := (cast: (@@) ((cast: (@KernelLmx) written_value@))\\storage)
                        if: Builder\\list_place_to_int\\cell(state\\list written_value) = Builder\\cells\\declaration && (Printer\\arena_name_word\\equals(arena head "@") != 0 || Printer\\arena_name_word\\equals(arena head "lmx") != 0)
                            return: Interpreter\\state_rule_to_int\\refuse(state "an expression of this form is not interpreted yet")
                        if: Builder\\list_place_to_int\\cell(state\\list value_at) = Builder\\cells\\block && length((cast: (@KernelLmx) value_at@)) > 1U && Printer\\arena_name_word\\equals(arena head "@") != 0
"""),
])
