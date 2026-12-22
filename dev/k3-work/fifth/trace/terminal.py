"""The `]name` terminal leaves the kernel: the Reader makes the parts, the consumers read the next part of the head."""
import io
K = 'dev/k3-work/fifth/kernel-3/kernel/'
T = 'dev/k3-work/fifth/kernel-3/tests/'


def patch(path, pairs):
    s = io.open(path, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d of %r' % (path, s.count(a), a[:100]))
        s = s.replace(a, b)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


def cut(path, start, end, new):
    """replace from the line holding start up to (not including) end"""
    s = io.open(path, encoding='utf-8', newline='').read()
    a = s.index(start)
    b = s.index(end, a)
    s = s[:a] + new + s[b:]
    io.open(path, 'w', encoding='utf-8', newline='').write(s)


R = K + 'reader.lm2'
cut(R, "        # the end of the part of a composite head that starts at `at`, 0 where no part does:", "            named :size_t Reader\\state_at_stop_to_size_t\\path_end(state at past)\n",
    """        # the end of the part of a composite head that starts at `at`, 0 where no part does: a [...], a group, a run of @, a name. A square ends at its ]: brackets separate words
        # (LMX_grammar :148), so what stands glued after it is a part of its own, `]@int` the atoms `@` and `int` (`head ::= { prefix_form } head_base`)
        part_end:
            text :@char state\\text
            if: text[at] = '[' || text[at] = '('
                shut :size_t Reader\\state_at_stop_to_size_t\\closer(state at past)
                if: shut >= past
                    return: 0U
                return: shut + 1U
            if: text[at] = '@'
                m :size_t 0U
                while: at + m < past && text[at + m] = '@'
                    m := m + 1U
                return: at + m
""")
patch(R, [
    ("""            ended :size_t 0U
            if: shut_at + 1U < past
                ended := 1U
            made :@KernelLmx Graph\\arena_parent_count\\create(arena head holds + ended)
""", """            made :@KernelLmx Graph\\arena_parent_count\\create(arena head holds)
"""),
    ("""            if: ended != 0U
                terminal :@byte Reader\\state_at_past_to_ref_byte\\atom(state shut_at past)
                if: terminal = 0
                    return: 0
                inside[holds] := (cast: (@) terminal)
""", ""),
    ("# a Square of a head: the Structure named [ whose parent is the head, holding what the square at `at` holds (read as the square it is) and, after its ], the terminal",
     "# a Square of a head: the Structure named [ whose parent is the head, holding what the square at `at` holds (read as the square it is)"),
])
s = io.open(R, encoding='utf-8', newline='').read()
a = "# the terminal atom where a name or a run of @ is glued after its ]), the atom of a run of @, a Structure for a group (what it holds, as written), the atom of the base."
if a in s:
    patch(R, [(a, "# the atom of a run of @, a Structure for a group (what it holds, as written), the atom of the base.")])

B = K + 'builder.lm2'
patch(B, [
    ("""            # is [][]@@@ by value, and the walk starts from the bare pointer. In
            # the common square form the base is the ]word terminal of
            # the final square, not another physical field of the head.
""", """            # is [][]@@@ by value, and the walk starts from the bare pointer. In
            # the common square form the base is the word, the last part of the head.
"""),
    ("""            else:
                if: Builder\\arena_slot_to_size_t\\type_square(arena @slots[i]) != 0U
                    tail :@KernelLmx 0
                    tail_status :int SquareParts\\arena_square_output_to_int\\base(arena, (cast: (@KernelLmx) slots[i]), @tail)
                    if: tail_status = SquareParts\\status\\invalid || tail_status = SquareParts\\status\\allocation
                        status@ := tail_status
                        return: 0
                    if: tail_status = 0
                        made := Builder\\arena_word\\base(arena tail)
                        if: made = 0 && structure != 0
                            made := structure
                        i := length(head)
                else:
                    made := Builder\\arena_word\\base(arena Names\\arena_slot\\lookup(arena @slots[i]))
                    if: made = 0 && structure != 0
                        made := structure
""", """            else:
                # a head that ends in a square has no base
                if: Builder\\arena_slot_to_size_t\\type_square(arena @slots[i]) = 0U
                    made := Builder\\arena_word\\base(arena Names\\arena_slot\\lookup(arena @slots[i]))
                    if: made = 0 && structure != 0
                        made := structure
"""),
    ("""                    square_end :size_t 0U
                    if: SquareParts\\arena_square_end_to_int\\view(arena, (cast: (@KernelLmx) slots[i - 1U]), @square_end) = SquareParts\\status\\invalid
                        status@ := SquareParts\\status\\invalid
                        return: 0
                    # a square refused""", """                    # a square refused"""),
    ("""                check :size_t first
                while: check < i
                    square_end :size_t 0U
                    if: SquareParts\\arena_square_end_to_int\\view(arena, (cast: (@KernelLmx) slots[check]), @square_end) = SquareParts\\status\\invalid
                        status@ := SquareParts\\status\\invalid
                        return: 0
                    check := check + 1U
""", ""),
    ("""            end :size_t 0U
            view :int SquareParts\\arena_square_end_to_int\\view(arena square @end)
            if: view = SquareParts\\status\\invalid
                return: 0
            room :size_t 8U
""", """            end :size_t SquareParts\\arena_square_to_size_t\\index_count(arena square)
            room :size_t 8U
"""),
])
s = io.open(B, encoding='utf-8', newline='').read()
a = "            # every slot of the head is a square; the base is the terminal of the last square,\n            # read by the plain walk after this pass (the lead's data-flow facts of 12 December)\n"
if a in s:
    patch(B, [(a, "            # the squares and the groups of the head, in order; the atoms among them, `@` and the base, hold nothing and are passed over\n")])

W = K + 'walk.lm2'
patch(W, [
    ("""        # the base word of a head of squares, the terminal of its last square (`[]@KernelLmx`), as the TYPE it names where it names a Structure of the source (structure above, the pointers of the word over it): what
""", """        # the base word of a head of squares, its last part (`[]@KernelLmx`: the square, the `@`, the word), as the TYPE it names where it names a Structure of the source (structure above): what
"""),
    ("""            head_slots :@@ (cast: (@@) head\\storage)
            if: Builder\\arena_slot_to_size_t\\type_square(arena @head_slots[length(head) - 1U]) = 0U
                return: 0
            tail_word :@KernelLmx 0
            if: SquareParts\\arena_square_output_to_int\\base(arena, (cast: (@KernelLmx) head_slots[length(head) - 1U]), @tail_word) != 0 || tail_word = 0
                return: 0
""", """            head_slots :@@ (cast: (@@) head\\storage)
            # a head of squares: a square stands among its parts before the base, the last part, a word
            squares :int 0
            part_at :size_t 0U
            while: part_at + 1U < length(head)
                if: Builder\\arena_slot_to_size_t\\type_square(arena @head_slots[part_at]) != 0U
                    squares := 1
                part_at := part_at + 1U
            if: squares = 0 || Builder\\arena_slot_to_size_t\\type_square(arena @head_slots[length(head) - 1U]) != 0U
                return: 0
            tail_word :@KernelLmx Names\\arena_slot\\lookup(arena @head_slots[length(head) - 1U])
            if: tail_word = 0 || Records\\value\\type_of((cast: (@byte) tail_word)) != Types\\arena_to_ref_lmx\\characters(arena)
                return: 0
"""),
])

P = K + 'printer.lm2'
patch(P, [
    ("""                if: job\\kind = Printer\\job\\square_terminal
                    square :@KernelLmx job\\list
                    column :size_t job\\column
                    state\\count := state\\count - 1U
                    terminal :@@ SquareParts\\arena_square_to_ref_slot\\terminal(state\\arena square)
                    if: terminal = 0
                        state\\failed := 1
                    else:
                        Printer\\state_name_column\\written(state Names\\arena_slot\\lookup(state\\arena terminal) column)
                    continue
                if: job\\kind = Printer\\job\\inline && (job\\flags & Printer\\flag\\square_index) != 0
                    end :size_t 0U
                    if: SquareParts\\arena_square_end_to_int\\view(state\\arena job\\list @end) != SquareParts\\status\\present
                        state\\failed := 1
                        continue
                    if: job\\at >= end
                        state\\count := state\\count - 1U
                        continue
""", ""),
    ("""                end :size_t 0U
                view :int SquareParts\\arena_square_end_to_int\\view(arena body @end)
                if: view = SquareParts\\status\\invalid
                    state\\failed := 1
                    return
                if: view = SquareParts\\status\\present
                    Printer\\state_kind_list_column_flags\\push(state Printer\\job\\square_terminal body inner 0)
                    Printer\\state_kind_list_column_flags\\push(state Printer\\job\\inline body inner Printer\\flag\\square_index + Printer\\flag\\inline_operation)
                else:
                    Printer\\state_text\\push(state "]")
                    # a square without its terminal (a square of a head, before the last one) is inline as well: its operations stand inline
                    Printer\\state_kind_list_column_flags\\push(state Printer\\job\\inline body inner Printer\\flag\\inline_operation)
""", """                Printer\\state_text\\push(state "]")
                # a square is inline: its operations stand inline
                Printer\\state_kind_list_column_flags\\push(state Printer\\job\\inline body inner Printer\\flag\\inline_operation)
"""),
])
s = io.open(P, encoding='utf-8', newline='').read()
for a in ["        square_terminal :int 5\n", "        # The final terminal NAME is emitted separately after the index.\n        square_index :int 2\n"]:
    if a in s:
        s = s.replace(a, "")
io.open(P, 'w', encoding='utf-8', newline='').write(s)

X = K + 'writer.lm2'
patch(X, [
    ("""            if: form\\role = Writer\\role\\square
                end :size_t 0U
                if: SquareParts\\arena_square_end_to_int\\view(state\\page\\arena form\\node @end) != SquareParts\\status\\present
                    Printer\\state_word\\write(state\\page "]")
""", """            if: form\\role = Writer\\role\\square
                Printer\\state_word\\write(state\\page "]")
"""),
    ("""                end :size_t 0U
                if: SquareParts\\arena_square_end_to_int\\view(arena form\\node @end) > SquareParts\\status\\present
                    state\\page\\failed := Writer\\failure\\square
                    return
""", ""),
    ("""                if: Writer\\state_form_at_to_int\\terminal(state form form\\written - 1U) != 0
                    Printer\\state_bytes_count\\write(state\\page (cast: (@char) state\\walk\\name\\storage) length(state\\walk\\name))
                    return
""", ""),
    ("""            if: Writer\\state_form_at_to_int\\terminal(state form at) != 0
                return
            if: at != 0U
                Printer\\state_word\\write(state\\page ",")
""", """            if: at != 0U
                Printer\\state_word\\write(state\\page ",")
"""),
    ("""            if: Writer\\state_form_at_to_int\\terminal(state form at) != 0
                last := at
""", ""),
    ("""            if: form\\role = Writer\\role\\square && form\\written + 1U = length(form\\node)
                end :size_t 0U
                if: SquareParts\\arena_square_end_to_int\\view(state\\page\\arena form\\node @end) = SquareParts\\status\\present
                    return: 1
""", ""),
])
cut(X, "    state_form_at_to_int:\n", "    ---\n    state_form:\n", "")
s = io.open(X, encoding='utf-8', newline='').read()
for a in ["        # whether the cell the form is writing now is its last, the terminal of a square apart\n"]:
    s = s.replace(a, "        # whether the cell the form is writing now is its last\n")
io.open(X, 'w', encoding='utf-8', newline='').write(s)

D = T + 'graph_dump.lm2'
patch(D, [
    ("""                        if: square = 0
                            word\\add(")")
                        else:
                            # a square whose terminal ]name stands inside it already
                            # closes itself with it; no structural ] after the fields
                            end :size_t 0U
                            if: SquareParts\\arena_square_end_to_int\\view(arena (cast: (@KernelLmx) parts[i]) @end) != SquareParts\\status\\present
                                word\\add("]")
                            ---
                        ---
""", """                        if: square = 0
                            word\\add(")")
                        else:
                            word\\add("]")
"""),
    ("""                    # the final ]name atom of a square stands glued to the field before it
                    if: i != 0U && SquareParts\\arena_square_to_ref_slot\\terminal(arena (cast: (@KernelLmx) here)) != (cast: (@@) slots + i)
                        word\\add(" ")
""", """                    if: i != 0U
                        word\\add(" ")
"""),
])

Q = T + 'p0_square_terminal.lm2'
patch(Q, [
    ("""            if: head = 0 || length(head) != 2U || head\\storage = 0
                return: 11
            parts :@@ (cast: (@@) head\\storage)
            # the squares are the cells 1 and 2 of the parts Structure of the declaration, its first cell the colon
            owner :@KernelLmx parent((cast: (@KernelLmx) parts[0]))
            if: owner = 0 || length(owner) != 3U || owner\\storage = 0
                return: 13
""", """            if: head = 0 || length(head) != 3U || head\\storage = 0
                return: 11
            parts :@@ (cast: (@@) head\\storage)
            # the squares are the cells 1 and 2 of the parts Structure of the declaration, its first cell the colon, the base `int` its last
            owner :@KernelLmx parent((cast: (@KernelLmx) parts[0]))
            if: owner = 0 || length(owner) != 4U || owner\\storage = 0
                return: 13
"""),
    ("""                if: SquareParts\\arena_square_to_ref_slot\\terminal(arena square) != 0
                    return: 29
            else:
                # [m]int: the cell m, then the terminal ]int as the last cell of the square
                if: length(square) != 2U || P0SquareTerminalCheck\\arena_slot_text_to_int\\atom(arena @slots[0] "m") = 0 || P0SquareTerminalCheck\\arena_slot_text_to_int\\atom(arena @slots[1] "]int") = 0
                    return: 31
                if: SquareParts\\arena_square_to_ref_slot\\terminal(arena square) != slots + 1U
                    return: 32
""", """            else:
                # [m]int: the cell m and nothing after it, `int` being a part of the head
                if: length(square) != 1U || P0SquareTerminalCheck\\arena_slot_text_to_int\\atom(arena @slots[0] "m") = 0
                    return: 31
"""),
])
