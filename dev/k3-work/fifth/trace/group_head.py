"""A Frame headed by a group heads only before a colon (LMX_grammar :497): where it does not stand alone the Writer writes `(a b): c`, and `;` ends it where a field follows."""
import io
p = 'dev/k3-work/fifth/kernel-3/kernel/writer.lm2'
s = io.open(p, encoding='utf-8', newline='').read()


def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit('%d of %r' % (s.count(a), a[:100]))
    s = s.replace(a, b)


rep("""        declaration :int 7
""", """        declaration :int 7
        # a Frame headed by a group that does not stand alone: the head, a colon and its cells on the line
        grouped :int 8
""")
rep("""            if: form\\role = 0
                state\\page\\failed := Writer\\failure\\kind + kind
                return
""", """            if: form\\role = 0
                state\\page\\failed := Writer\\failure\\kind + kind
                return
            # a group is a head before a colon only: such a Frame is never written as a call
            if: (form\\role = Writer\\role\\call || form\\role = Writer\\role\\assigned) && Writer\\arena_slot_to_int\\group_headed(arena slot) != 0
                form\\role := Writer\\role\\grouped
""")
rep("""            if: role = Writer\\role\\call
                if: form\\depth != 0""", """            if: role = Writer\\role\\grouped
                Writer\\state_name\\written(state name)
                if: state\\page\\failed != 0
                    return
                Printer\\state_word\\write(state\\page ":")
                Printer\\state\\space(state\\page)
                return
            if: role = Writer\\role\\call
                if: form\\depth != 0""")
# between two cells of a form on one line, a short form that a group heads is ended by a semicolon
rep("""            if: at != 0U
                Printer\\state_word\\write(state\\page ",")
                Printer\\state\\space(state\\page)
        # a Structure begins""", """            if: at != 0U
                Printer\\state_word\\write(state\\page Writer\\state_form_at_to_ref_char\\between(state form at))
                Printer\\state\\space(state\\page)
        # a Structure begins""")
rep("""                    if: state\\walk\\kind = Printer\\field\\skip || Printer\\arena_place\\field(state\\page\\arena cells + (at - 1U)) = Printer\\field\\skip
                        # a skip is an empty cell between two separators: the one before it ends the cell before, the one after it is its own
                        Printer\\state_word\\write(state\\page ",")
""", """                    if: state\\walk\\kind = Printer\\field\\skip || Printer\\arena_place\\field(state\\page\\arena cells + (at - 1U)) = Printer\\field\\skip
                        # a skip is an empty cell between two separators: the one before it ends the cell before, the one after it is its own
                        Printer\\state_word\\write(state\\page ",")
                    if: Writer\\arena_slot_to_int\\group_headed(state\\page\\arena cells + (at - 1U)) != 0
                        Printer\\state_word\\write(state\\page ";")
""")
rep("""    state_form_at:
        state :@WriterState
        form :@WriterForm
        at :size_t
""", """    state_form_at_to_ref_char:
        state :@WriterState
        form :@WriterForm
        at :size_t
        return: @char
        # the separator after the cell before at: a comma, or a semicolon where that cell is a short form that a group heads
        between:
            cells :@@ (cast: (@@) form\\node\\storage)
            if: Writer\\arena_slot_to_int\\group_headed(state\\page\\arena cells + (at - 1U)) != 0
                return: ";"
            return: ","
    ---
    arena_slot_to_int:
        arena :@KernelArena
        slot :@@
        return: int
        # whether the cell at slot is a Frame whose head begins with a group: the head is composite, its first part a group
        group_headed:
            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                return: 0
            name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: name = 0 || Printer\\arena_name\\composite(arena name) = 0
                return: 0
            parts :@@ (cast: (@@) name\\storage)
            return: (cast: (int) (length(name) != 0U && Printer\\arena_place\\field(arena parts) = Printer\\field\\group))
    ---
    state_form_at:
        state :@WriterState
        form :@WriterForm
        at :size_t
""")
io.open(p, 'w', encoding='utf-8', newline='').write(s)
