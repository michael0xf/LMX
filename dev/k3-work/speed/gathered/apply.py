# speed, 25 December: the gathering of a method's list asks each cell of an outer level once, not once for every name of the code.
# apply.py [KERNEL_FOLDER]: by short exact anchors, each counted.
import sys
K = sys.argv[1] if len(sys.argv) > 1 else "lmx-dev/kernel-3/kernel"
def load(f):
    s = open(K + "/" + f, encoding="utf-8", newline="").read(); return s, ("\r\n" if "\r\n" in s else "\n")
def edit(f, pairs):
    s, nl = load(f)
    for old, new, n in pairs:
        old = old.replace("\n", nl); new = new.replace("\n", nl); assert s.count(old) == n, (f, s.count(old), old); s = s.replace(old, new)
    open(K + "/" + f, "w", encoding="utf-8", newline="").write(s)
edit("layout.lm2", [("""        InterpreterHead:
""", """        # the cells of one outer level as the gathering of a method's list has asked them: the name of each and whether it is a context block; they live for
        # that walk only, in which nothing is run and nothing named
        InterpreterOuter:
            level :@KernelLmx
            names :@@
            blocks :@int
            below :@InterpreterOuter
        InterpreterHead:
""", 1), ("""            heads :@InterpreterHead
""", """            heads :@InterpreterHead
            outers :@InterpreterOuter
""", 1)])
edit("interpreter.lm2", [
("""                                held :@@ (cast: (@@) here\\storage)
                                seen :size_t 0U
                                while: seen < length(here) && record = 0 && open = 0
                                    if: Interpreter\\arena_slot_to_int_context\\block(arena held + seen) != 0
""", """                                held :@@ (cast: (@@) here\\storage)
                                outer :@InterpreterOuter Interpreter\\state_level_to_ref_InterpreterOuter\\asked(state here)
                                if: outer = 0
                                    return: 1
                                seen :size_t 0U
                                while: seen < length(here) && record = 0 && open = 0
                                    if: outer\\blocks[seen] != 0
""", 1),
("""                                    if: Names\\arena_slot\\lookup(arena held + seen) = label && Printer\\arena_place\\field(arena held + seen) = Printer\\field\\record
""", """                                    if: (cast: (@KernelLmx) outer\\names[seen]) = label && Printer\\arena_place\\field(arena held + seen) = Printer\\field\\record
""", 1),
("""                                    own_at :size_t 0U
                                    declares :int 0
                                    while: own_at < length(level)
                                        own_field :int Printer\\arena_place\\field(arena own_cells + own_at)
                                        if: (own_field = Printer\\field\\record || own_field = Printer\\field\\declaration) && Names\\arena_slot\\lookup(arena own_cells + own_at) = label
                                            declares := 1
""", """                                    own_at :size_t 0U
                                    declares :int 0
                                    mine :@InterpreterOuter Interpreter\\state_level_to_ref_InterpreterOuter\\asked(state level)
                                    if: mine = 0
                                        return: 1
                                    while: own_at < length(level)
                                        if: (cast: (@KernelLmx) mine\\names[own_at]) = label
                                            own_field :int Printer\\arena_place\\field(arena own_cells + own_at)
                                            if: own_field = Printer\\field\\record || own_field = Printer\\field\\declaration
                                                declares := 1
                                            ---
""", 1),
("""        state_group_method_code_head_to_int:
""", """        state_level_to_ref_InterpreterOuter:
            state :@InterpreterState
            level :@KernelLmx
            return: @InterpreterOuter
            # what the cells of level are, asked once for the whole gathering; 0 where memory is short
            asked:
                met :@InterpreterOuter state\\outers
                while: met != 0 && met\\level != level
                    met := met\\below
                if: met != 0
                    return: met
                arena :@KernelArena state\\arena
                count :size_t length(level)
                made :@InterpreterOuter (cast: (@InterpreterOuter) Memory\\count_size\\allocate(1U sizeof(InterpreterOuter)))
                if: made = 0
                    return: 0
                made\\level := level
                made\\names := (cast: (@@) Memory\\count_size\\allocate(count + 1U sizeof(@)))
                made\\blocks := (cast: (@int) Memory\\count_size\\allocate(count + 1U sizeof(int)))
                if: made\\names = 0 || made\\blocks = 0
                    Memory\\address\\free(made\\names)
                    Memory\\address\\free(made\\blocks)
                    Memory\\address\\free(made)
                    return: 0
                cells :@@ (cast: (@@) level\\storage)
                at :size_t 0U
                while: at < count
                    made\\names[at] := (cast: (@) Names\\arena_slot\\lookup(arena cells + at))
                    made\\blocks[at] := (cast: (int) (Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0))
                    at := at + 1U
                made\\below := state\\outers
                state\\outers := made
                return: made
        ---
        state_outers_to_int:
            state :@InterpreterState
            return: int
            dropped:
                while: state\\outers != 0
                    gone :@InterpreterOuter state\\outers
                    state\\outers := gone\\below
                    Memory\\address\\free(gone\\names)
                    Memory\\address\\free(gone\\blocks)
                    Memory\\address\\free(gone)
                return: 0
        ---
        state_group_method_code_head_to_int:
""", 1),
("""                if: method\\parent != 0 && Interpreter\\state_group_method_code_head_to_int\\gathered(state group method method head) != 0
""", """                Interpreter\\state_outers_to_int\\dropped(state)
                if: method\\parent != 0 && Interpreter\\state_group_method_code_head_to_int\\gathered(state group method method head) != 0
                    Interpreter\\state_outers_to_int\\dropped(state)
""", 1),
("""                if: method\\parent != 0 && Interpreter\\state_group_method_head_to_int\\below(state group method head) != 0
""", """                Interpreter\\state_outers_to_int\\dropped(state)
                if: method\\parent != 0 && Interpreter\\state_group_method_head_to_int\\below(state group method head) != 0
                    Interpreter\\state_outers_to_int\\dropped(state)
""", 1),
("""                state\\age := 0U
""", """                state\\age := 0U
                state\\outers := 0
""", 1)])
s, nl = load("interpreter.lm2")
a = s.index("Interpreter\\state_group_method_head_to_int\\below(state group method head) != 0")
tail = "                    head\\cells := 0" + nl + "                    return: 0" + nl
i = s.index(tail, a) + len(tail)
assert i - a < 600
s = s[:i] + "                Interpreter\\state_outers_to_int\\dropped(state)" + nl + s[i:]
open(K + "/interpreter.lm2", "w", encoding="utf-8", newline="").write(s)
print("ok")
