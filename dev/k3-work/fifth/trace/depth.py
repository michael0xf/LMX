"""V1 of READER-FORMS-20261222: `.(exp)op` is one Structure headed `.` with two fields, the depth expression and the operation (LMX_grammar 5.6)."""
import io
K = 'dev/k3-work/fifth/kernel-3/kernel/'


def patch(name, pairs):
    path = K + name + '.lm2'
    s = io.open(path, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d of %r' % (name, s.count(a), a[:100]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


patch('layout', [
    ("""        tail :int, mark :int, declared :int, square :int
""", """        tail :int, mark :int, declared :int, square :int
        # 1 for the group of a depth modifier: it is no field of the list below, it waits there for its operation
        modifier :int
"""),
    ("""        waiting :@KernelLmx
        slot :@size_t
""" if False else """        waiting :@KernelLmx
        slot :size_t
""", """        waiting :@KernelLmx
        slot :size_t
        # of a depth modifier: the head `.`, the group that waits for its operation, and the Structure that the last value was put in by it
        dot :@KernelLmx, depth :@KernelLmx, wrapped :@KernelLmx
"""),
    ("""        outer :@KernelLmx
        stopped :int
        comma :int
""", """        outer :@KernelLmx
        stopped :int
        comma :int
        # the group of the depth modifier of this operation or call, or 0
        depth :@@
"""),
    ("""        walk :@GraphWalkState
        signs :@OperationList
""", """        walk :@GraphWalkState
        signs :@OperationList
        # the depth group of the form that begins now
        pending :@@
"""),
])

patch('operations', [
    ("""            list\\step := Names\\arena_bytes_count\\intern(arena "\\\\" 1U)
""", """            list\\step := Names\\arena_bytes_count\\intern(arena "\\\\" 1U)
            list\\dot := Names\\arena_bytes_count\\intern(arena "." 1U)
"""),
    ("""            list\\waiting := 0
            list\\slot := 0U
            return: list
""", """            list\\waiting := 0
            list\\slot := 0U
            list\\depth := 0
            list\\wrapped := 0
            return: list
"""),
    ("""        close:
            if: list\\waiting != 0
""", """        close:
            if: list\\depth != 0
                return: 7
            if: list\\waiting != 0
"""),
    ("""                list\\index := Operations\\list_node_to_size_t\\position(list outer)
""", """                # the operation of a depth modifier is climbed as itself, and the Structure headed `.` that holds it goes with it
                above :@KernelLmx outer\\parent
                if: above != 0 && length(above) = 2U && Names\\arena_address\\lookup(list\\arena (cast: (@) above)) = list\\dot
                    outer := above
                list\\index := Operations\\list_node_to_size_t\\position(list outer)
"""),
    ("""    list_node_to_size_t:
        list :@OperationList
""", """    list_group_to_int:
        list :@OperationList
        group :@KernelLmx
        return: int
        # the group of a depth modifier waits for the operation or the call that follows it; 0, or 7 where one waits already
        modifier:
            if: list\\depth != 0
                return: 7
            list\\depth := group
            return: 0
    ---
    list_node_to_size_t:
        list :@OperationList
"""),
    ("""        # where the operand of a prefix operation stands in it""", """        # where the operand of a prefix operation stands in it"""),
    ("""        # the operation takes the place of the last operand, which becomes its first operand""" if False else """        wrap:
            held :@ list\\last
""", """        modified:
            # the operation just made after a depth dot becomes the second field of the Structure headed `.`, its depth the first, and that Structure takes
            # its place (LMX_grammar 5.6)
            if: list\\depth = 0
                return: 0
            made :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(list list\\dot 2U)
            if: made = 0
                return: -1
            cells :@@ (cast: (@@) made\\storage)
            group :@KernelLmx list\\depth
            cells[0] := (cast: (@) group)
            cells[1] := (cast: (@) node)
            group\\parent := made
            outer :@KernelLmx node\\parent
            if: outer = 0
                list\\roots[list\\index] := (cast: (@) made)
            else:
                above :@@ (cast: (@@) outer\\storage)
                above[list\\index] := (cast: (@) made)
            made\\parent := outer
            node\\parent := made
            list\\depth := 0
            return: 0
        wrap:
            held :@ list\\last
"""),
    ("""        value:
            if: list\\waiting = 0 && list\\last != 0
                outcome :int Operations\\list_to_int\\unfinished(list)
                if: outcome != 0
                    return: outcome
            return: place()
""", """        value:
            if: list\\waiting = 0 && list\\last != 0
                outcome :int Operations\\list_to_int\\unfinished(list)
                if: outcome != 0
                    return: outcome
            if: list\\depth != 0
                return: deep()
            return: place()
        # a call after a depth dot: the Structure headed `.` stands where the call would, and holds the depth and then the call, whose place wrapped names
        deep:
            made :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(list list\\dot 2U)
            if: made = 0
                return: -1
            cells :@@ (cast: (@@) made\\storage)
            group :@KernelLmx list\\depth
            cells[0] := (cast: (@) group)
            cells[1] := item
            group\\parent := made
            list\\depth := 0
            outer :@KernelLmx list\\waiting
            if: Operations\\list_item_to_int\\place(list (cast: (@) made)) != 0
                return: -1
            made\\parent := outer
            list\\wrapped := made
            return: 0
"""),
    ("""            made\\parent := outer
            list\\last := 0
            list\\waiting := made
            list\\slot := Operations\\list_node_to_size_t\\operand(list made)
            return: 0
""", """            made\\parent := outer
            list\\last := 0
            list\\waiting := made
            list\\slot := Operations\\list_node_to_size_t\\operand(list made)
            return: Operations\\list_node_to_int\\modified(list made)
"""),
    ("""            Operations\\list_node_to_int\\wrap(list made)
            list\\last := 0
            list\\waiting := made
            list\\slot := 1U
            return: 0
        # a sign after its operand""", """            Operations\\list_node_to_int\\wrap(list made)
            list\\last := 0
            list\\waiting := made
            list\\slot := 1U
            return: Operations\\list_node_to_int\\modified(list made)
        # a sign after its operand"""),
])

patch('reader', [
    # the depth group is no field: it waits for its operation
    ("""            # the Structure takes the place kept for it: among the roots of the list below, or in the operation that holds that place
""", """            # the group of a depth modifier waits in the list below for the operation or the call that follows it
            if: list\\modifier != 0
                if: Operations\\list_group_to_int\\modifier(below\\ops made) != 0
                    return: Reader\\state_code_at_message\\refuse(state 207 at "a depth dot before what is no operation")
                return: 0
            # the Structure takes the place kept for it: among the roots of the list below, or in the operation that holds that place
""" if False else """            # the Structure takes the place kept for it: among the roots of the list below, or in the operation that holds that place
"""),
])

s = io.open(K + 'reader.lm2', encoding='utf-8', newline='').read()


def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit('reader: %d of %r' % (s.count(a), a[:100]))
    s = s.replace(a, b)


rep("""            # the Structure takes the place kept for it: among the roots of the list below, or in the operation that holds that place
""", """            # the group of a depth modifier is no field of the list below: it waits there for the operation or the call that follows it
            if: list\\modifier != 0
                if: Operations\\list_group_to_int\\modifier(below\\ops made) != 0
                    return: Reader\\state_code_at_message\\refuse(state 207 state\\at "an expression that the rules of the operations refuse")
                return: 0
            # the Structure takes the place kept for it: among the roots of the list below, or in the operation that holds that place
""")
rep("""                made\\place := (cast: (@) state\\hold)
                made\\pholder := made\\below\\ops\\holder
                made\\pindex := made\\below\\ops\\index
""", """                made\\place := (cast: (@) state\\hold)
                made\\pholder := made\\below\\ops\\holder
                made\\pindex := made\\below\\ops\\index
                # after a depth dot the call stands second in the Structure headed `.`
                if: made\\below\\ops\\wrapped != 0
                    made\\pholder := made\\below\\ops\\wrapped
                    made\\pindex := 1U
                    made\\below\\ops\\wrapped := 0
""")
rep("""        append:
            outcome :int Operations\\list_item_to_int\\value(list\\ops (cast: (@) value))
""", """        append:
            # only the place kept for a call takes a depth modifier
            if: list\\ops\\depth != 0 && value != (cast: (@byte) state\\hold)
                return: Reader\\state_code_at_message\\refuse(state 99 state\\at "form not written yet: a depth dot before what is no operation or call")
            outcome :int Operations\\list_item_to_int\\value(list\\ops (cast: (@) value))
""")
a = s.index("                    # a depth dot with a group and an operation after it (`.(0)+`) is the depth modifier that is not written yet, under its own name\n")
b = s.index("                    # a dot standing alone, with a space before it", a)
s = s[:a] + """                    # the depth modifier: its group is read as a group that waits for the operation behind it, a sign, a square operation or a call (LMX_grammar 5.6).
                    # A word that is no call stays not written: the Reader makes no operation of a word
                    if: at + 1U < stop && text[at + 1U] = '('
                        if: Reader\\state_at_past_to_int\\modified(state at) = 0
                            return: Reader\\state_code_at_message\\refuse(state 99 at "form not written yet: a depth dot before what is no operation or call")
                        list :@ReadList Reader\\state_kind_head_level_to_ref_list\\sign(state Reader\\kind\\bracket 0 state\\column_count)
                        if: list = 0
                            return: 1
                        list\\closer := ')'
                        list\\opened := at + 1U
                        list\\modifier := 1
                        state\\at := at + 2U
                        return: 0
""" + s[b:]
rep("""            else:
                use :int 0
                if: behind = 0 && ahead != 0
                    use := 1
""", """            else:
                use :int 0
                if: behind = 0 && ahead != 0
                    use := 1
""")
rep("""                if: use = 0
                    return: Reader\\state_code_at_message\\refuse(state 207 at "an expression that the rules of the operations refuse")
                name :@KernelLmx""", """                # behind a depth group the sign is the operation of the modifier: of two where an operand stands before the dot, of one where none does
                if: ops\\depth != 0 && text[at] != '\\\\'
                    use := 1
                    if: ops\\last != 0 && ops\\waiting = 0
                        use := 3
                if: use = 0
                    return: Reader\\state_code_at_message\\refuse(state 207 at "an expression that the rules of the operations refuse")
                name :@KernelLmx""")
rep("""    state_line_end_to_size_t:
""", """    state_at_past_to_int_modified_marker:
""" if False else """    state_line_end_to_size_t:
""")
io.open(K + 'reader.lm2', 'w', encoding='utf-8', newline='').write(s)

# the check of what follows the depth group, a method of the group of (state, at, past) readers
s = io.open(K + 'reader.lm2', encoding='utf-8', newline='').read()
a = s.index("    state_line_end_to_size_t:\n")
s = s[:a] + """    state_at_to_int:
        state :@ReadState
        at :size_t
        return: int
        # 1 where what follows the group of the depth dot at `at` is an operation: a sign, a square operation or a call; 1 also where the group goes on past its
        # line, whose reader sees what follows
        modified:
            text :@char state\\text
            stop :size_t state\\end
            depth :size_t 0U
            k :size_t at + 1U
            while: k < stop && Text\\value\\is_line_break(text[k]) = 0
                if: text[k] = '('
                    depth := depth + 1U
                if: text[k] = ')'
                    depth := depth - 1U
                    if: depth = 0U
                        break
                k := k + 1U
            if: k >= stop || Text\\value\\is_line_break(text[k]) != 0
                return: 1
            k := k + 1U
            while: k < stop && Text\\value\\is_horizontal_space(text[k]) != 0
                k := k + 1U
            if: k >= stop || Text\\value\\is_line_break(text[k]) != 0
                return: 0
            if: text[k] = '['
                return: (cast: (int) (k + 1U < stop && Text\\value\\is_sign(text[k + 1U]) != 0))
            if: Scan\\character\\is_word_start_byte(text[k]) != 0
                while: k < stop && (Text\\value\\is_word_byte(text[k]) != 0 || text[k] = '.')
                    k := k + 1U
                return: (cast: (int) (k < stop && text[k] = '('))
            return: (cast: (int) (Text\\value\\is_sign(text[k]) != 0 && text[k] != '.' && text[k] != ':' && text[k] != '?' && text[k] != '\\\\'))
    ---
""" + s[a:]
s = s.replace("Reader\\state_at_past_to_int\\modified(state at)", "Reader\\state_at_to_int\\modified(state at)")
io.open(K + 'reader.lm2', 'w', encoding='utf-8', newline='').write(s)

patch('reader', [("            if: list\\square != 1 && (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] != '@'", "            if: list\\square != 1 && list\\modifier = 0 && (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] != '@'"), ("            if: (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] = '['\n                return: Reader\\state_list_index_to_int\\reopen(state list at)", "            if: list\\modifier = 0 && (state\\text[at] = ')' || state\\text[at] = ']') && at + 1U < stop && state\\text[at + 1U] = '['\n                return: Reader\\state_list_index_to_int\\reopen(state list at)"), ("            if: glued_mark = 0 && Text\\value\\is_field_space(before) = 0 && before != ','", "            # behind a depth group its square operation or call stands glued to the )\n            if: glued_mark = 0 && state\\open\\ops\\depth = 0 && Text\\value\\is_field_space(before) = 0 && before != ','")])

patch('reader', [('            outcome :int 7\n            if: behind = 0 && ahead != 0\n                outcome := Operations\\list_name_to_int\\prefix(ops key)\n', '            # behind a depth group, whatever is glued, it is the operation of the modifier: of two where an operand stands before the dot, of one where none does\n            if: ops\\depth != 0\n                behind := 0\n                ahead := 1\n                if: ops\\last != 0 && ops\\waiting = 0\n                    ahead := 0\n            outcome :int 7\n            if: behind = 0 && ahead != 0\n                outcome := Operations\\list_name_to_int\\prefix(ops key)\n')])

patch('writer', [('                if: step = GraphWalk\\step\\begin && state\\walk\\kind = Printer\\field\\frame && length(state\\walk\\place) = 2U && Printer\\arena_name_word\\equals(state\\page\\arena state\\walk\\name ".") != 0\n', '                if: step = GraphWalk\\step\\begin && state\\walk\\kind = Printer\\field\\depth && length(state\\walk\\place) = 2U\n'), ('                if: kind != Printer\\field\\group && kind != Printer\\field\\square && kind != Printer\\field\\frame\n                    return: at\n', '                if: kind != Printer\\field\\group && kind != Printer\\field\\square && kind != Printer\\field\\frame && kind != Printer\\field\\depth\n                    return: at\n')])

patch('reader', [("            if: text[k] = '['\n                return: (cast: (int) (k + 1U < stop && Text\\value\\is_sign(text[k + 1U]) != 0))\n", "            # of the squares only a bare `[op]` is an operation\n            if: text[k] = '['\n                if: k + 1U >= stop || Text\\value\\is_sign(text[k + 1U]) = 0\n                    return: 0\n                closed :size_t Scan\\text_end_index_start_to_size_t\\scan_registry_compact_atom_piece(text stop k + 1U)\n                return: (cast: (int) (closed < stop && text[closed] = ']'))\n")])

patch('fold', [
    ("""            if: Operations\\list_name_to_ref_sign\\row(list name) = 0
                return: 0
            # the operands of any operation of the table""", """            # the operation of a depth modifier stays as written, its depth being an argument of it (OPERATOR_DEPTH 1); its operands are folded
            if: name = list\\dot && length(holder) = 2U
                both :@@ (cast: (@@) holder\\storage)
                modified :@KernelLmx (cast: (@KernelLmx) both[1])
                if: Records\\value\\type_of((cast: (@byte) modified)) = Types\\arena_to_ref_lmx\\structure(arena)
                    inside_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) modified))
                    if: inside_name != 0 && Operations\\list_name_to_ref_sign\\row(list inside_name) != 0
                        operands :@@ (cast: (@@) modified\\storage)
                        k :size_t 0U
                        while: k < length(modified)
                            if: Fold\\list_values_slot_operand_to_int\\folded(list values operands + k 1) < 0
                                return: -1
                            k := k + 1U
                return: 0
            if: Operations\\list_name_to_ref_sign\\row(list name) = 0
                return: 0
            # the operands of any operation of the table"""),
])

patch('writer', [
    ("""                if: form\\use = Writer\\use\\two && at = 1U
                    sign :@KernelLmx Names\\arena_slot\\lookup(state\\page\\arena form\\slot)""", """                if: form\\use = Writer\\use\\two && at = 1U
                    sign :@KernelLmx Names\\arena_slot\\lookup(state\\page\\arena form\\slot)
                    if: form\\depth != 0
                        Printer\\state\\space(state\\page)
                        Writer\\state_slot\\depth(state form\\depth)
                        Printer\\state_bytes_count\\write(state\\page (cast: (@char) sign\\storage) length(sign))
                        Printer\\state\\space(state\\page)
                        return"""),
    ("""                if: step = GraphWalk\\step\\begin
                    Writer\\state\\begin(state)
""", """                # the Structure headed `.` of a depth modifier is no form of its own: its operation or call is written where it stands, its depth with it
                if: step = GraphWalk\\step\\begin && state\\walk\\kind = Printer\\field\\frame && length(state\\walk\\place) = 2U && Printer\\arena_name_word\\equals(state\\page\\arena state\\walk\\name ".") != 0
                    Writer\\state\\lift(state)
                    continue
                if: step = GraphWalk\\step\\begin
                    Writer\\state\\begin(state)
"""),
    ("""        # what stands before a cell of the open form""", """        # the walk leaves the Structure of a depth modifier and goes into its operation, which begins with the depth
        lift:
            arena :@KernelArena state\\page\\arena
            walk :@GraphWalkState state\\walk
            wrapper :@KernelLmx walk\\place
            cells :@@ (cast: (@@) wrapper\\storage)
            GraphWalk\\walk\\skip(walk)
            inner :@KernelLmx (cast: (@KernelLmx) cells[1])
            walk\\slot := cells + 1U
            walk\\place := inner
            walk\\name := Names\\arena_slot\\lookup(arena walk\\slot)
            walk\\kind := Printer\\arena_place\\field(arena walk\\slot)
            walk\\value := (cast: (@byte) inner)
            walk\\type := Records\\value\\type_of(walk\\value)
            if: walk\\kind != Printer\\field\\frame || walk\\type != walk\\structure || GraphWalk\\walk_count_structure\\push(walk 16U inner) = 0
                state\\page\\failed := Writer\\failure\\kind
                return
            state\\pending := cells
            Writer\\state\\begin(state)
        # what stands before a cell of the open form"""),
    ("""            form\\flags := 0
            form\\outer := parent\\outer
""", """            form\\flags := 0
            form\\depth := state\\pending
            state\\pending := 0
            form\\outer := parent\\outer
"""),
    ("""            if: form\\role = 0
                state\\page\\failed := Writer\\failure\\kind + kind
                return
""", """            if: form\\role = 0
                state\\page\\failed := Writer\\failure\\kind + kind
                return
            # a call with a depth is written as a call: its short forms take no depth dot
            if: form\\depth != 0 && (form\\role = Writer\\role\\head || form\\role = Writer\\role\\assigned)
                form\\role := Writer\\role\\call
"""),
    ("""            if: role = Writer\\role\\call
                Writer\\state_name\\written(state name)""", """            if: role = Writer\\role\\call
                if: form\\depth != 0
                    Writer\\state_slot\\depth(state form\\depth)
                Writer\\state_name\\written(state name)"""),
    ("""            if: role = Writer\\role\\operation
                if: form\\use = Writer\\use\\prefix && Printer\\arena_name_word\\equals(arena name "@") != 0""", """            if: role = Writer\\role\\operation
                if: form\\depth != 0 && form\\use = Writer\\use\\prefix
                    Writer\\state_slot\\depth(state form\\depth)
                if: form\\depth != 0 && form\\use != Writer\\use\\prefix && form\\use != Writer\\use\\two
                    state\\page\\failed := Writer\\failure\\kind
                    return
                if: form\\use = Writer\\use\\prefix && Printer\\arena_name_word\\equals(arena name "@") != 0"""),
    ("""    state_form:
        state :@WriterState
""", """    state_slot:
        state :@WriterState
        slot :@@
        # `.(…)`: the dot and the group of a depth, written by the writer of the group itself
        depth:
            arena :@KernelArena state\\page\\arena
            holder :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
            if: holder = 0
                state\\page\\failed := Writer\\failure\\memory
                return
            held :@@ (cast: (@@) holder\\storage)
            held[0] := slot@
            written :@KernelLmx 0
            failing :@KernelLmx 0
            failed :int Writer\\arena_structure_to_int\\refusal(arena holder @written @failing)
            if: failed != 0 || written = 0
                state\\page\\failed := Writer\\failure\\kind
                return
            bytes :@char (cast: (@char) written\\storage)
            count :size_t length(written)
            while: count > 0U && (bytes[count - 1U] = '\\n' || bytes[count - 1U] = ' ')
                count := count - 1U
            Printer\\state_word\\write(state\\page ".")
            Printer\\state_bytes_count\\write(state\\page bytes count)
    ---
    state_form:
        state :@WriterState
"""),
])
