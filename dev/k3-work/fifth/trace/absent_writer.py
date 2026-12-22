"""The Writer writes a skipped side so that it reads back: a left-less operation is first in its region (a comma ends what stands before it) and takes no bracket where it waits as an operand."""
import io
p = 'dev/k3-work/fifth/kernel-3/kernel/writer.lm2'
s = io.open(p, encoding='utf-8', newline='').read()


def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit('%d of %r' % (s.count(a), a[:100]))
    s = s.replace(a, b)


rep("""                form\\stopped := 0
                if: use = Writer\\use\\conditional && at = 1U
                    form\\stopped := 1
                if: own = Writer\\use\\prefix
                    return
""", """                form\\stopped := 0
                if: use = Writer\\use\\conditional && at = 1U
                    form\\stopped := 1
                # an operation with nothing on its left is read as the operand that waits, whatever its sign: a bracket would make a group of it
                if: own = Writer\\use\\prefix || Writer\\arena_slot_list_to_int\\headless(arena state\\walk\\slot state\\signs) != 0
                    return
""")
rep("""                if: at != 0U
                    if: (Printer\\arena_place\\field(state\\page\\arena (cast: (@@) form\\node\\storage) + (at - 1U)) = Printer\\field\\atom""",
    """                if: at != 0U
                    Writer\\state_form_at\\parted(state form at)
                    if: (Printer\\arena_place\\field(state\\page\\arena (cast: (@@) form\\node\\storage) + (at - 1U)) = Printer\\field\\atom""")
rep("""            if: role = Writer\\role\\head
                if: (form\\flags & Writer\\flag\\below) != 0""", """            if: role = Writer\\role\\head
                if: at != 0U
                    Writer\\state_form_at\\parted(state form at)
                if: (form\\flags & Writer\\flag\\below) != 0""")
rep("""        # a cell of the lines form: its line begins""", """        # the cell at at has nothing on its left: the field before it is ended by a comma, so that the sign does not take it (where that field ends with its own
        # comma, or is a skip, it is ended already)
        parted:
            arena :@KernelArena state\\page\\arena
            cells :@@ (cast: (@@) form\\node\\storage)
            if: Writer\\arena_slot_list_to_int\\headless(arena state\\walk\\slot state\\signs) = 0
                return
            if: Printer\\arena_place\\field(arena cells + (at - 1U)) = Printer\\field\\skip || Writer\\arena_slot_list_to_int\\trailing(arena cells + (at - 1U) state\\signs) != 0
                return
            Printer\\state_word\\write(state\\page ",")
        # a cell of the lines form: its line begins""")
rep("""    # whether the first token of the field at slot is a dot that stands alone""", """    # whether the cell at slot is an operation of two with its left position skipped (headless) or its right one (trailing)
    arena_slot_list_to_int_side:
        arena :@KernelArena
        slot :@@
        list :@OperationList
        side :size_t
        return: int
        test:
            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                return: 0
            node :@KernelLmx (cast: (@KernelLmx) slot@)
            if: length(node) != 2U || Writer\\arena_place_list_to_int\\use(arena list node) != Writer\\use\\two
                return: 0
            cells :@@ (cast: (@@) node\\storage)
            return: (cast: (int) (Printer\\arena_place\\field(arena cells + side) = Printer\\field\\skip))
    ---
    # whether the first token of the field at slot is a dot that stands alone""")
s = s.replace("Writer\\arena_slot_list_to_int\\headless(arena state\\walk\\slot state\\signs)", "Writer\\arena_slot_list_to_int_side\\test(arena state\\walk\\slot state\\signs 0U)")
s = s.replace("Writer\\arena_slot_list_to_int\\trailing(arena cells + (at - 1U) state\\signs)", "Writer\\arena_slot_list_to_int_side\\test(arena cells + (at - 1U) state\\signs 1U)")
io.open(p, 'w', encoding='utf-8', newline='').write(s)
