# apply_inner.py KERNELFOLDER (over 230 with dev/k3-work/fifth/mix-decl, or 231): a Mix mark inside a declaration of one value stands before the declaration (fable_pc,
# 28 December: a ready declaration is one record of name, TYPE and value, and marks stand between cells; LMX_grammar 2.8.1, a leading mark takes the place before the
# element). `x :int {red} 7`, `x :int 7 {m} + 1` and `y :int x {m} + 2` are read so; a declaration of several values, or with a call as its value, keeps its marks among
# its own cells. With it: a mark on its own line in the code of a method is written with no comma (230 wrote `{n},`, which did not read back, and the program did not start)
import io, sys
p = sys.argv[1] + "/reader.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
sub('''                if: Fold\\list_to_int\\run(ops) != 0
                    Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
''', '''                if: Fold\\list_to_int\\run(ops) != 0
                    Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
                if: list\\declared != 0 && Reader\\state_list_to_int_out\\marks(state list) != 0
                    Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    return: 0
''')
group = '''        # a Mix mark inside a declaration of one value has no cell to stand in: a ready declaration is one record of name, TYPE and value, and marks stand between cells. It
        # takes the place before the declaration, which keeps its order against every other cell (fable_pc, 28 December; LMX_grammar 2.8.1). 0, or 1 where memory is short
        state_list_to_int_out:
            state :@ReadState
            list :@ReadList
            return: int
            marks:
                arena :@KernelArena state\\arena
                ops :@OperationList list\\ops
                below :@ReadList list\\below
                if: list\\kind != Reader\\kind\\body || list\\pholder != 0 || list\\mark_count != 0U || below = 0 || below\\ops = 0
                    return: 0
                values :size_t 0U
                noted :size_t 0U
                at :size_t 0U
                while: at < ops\\root_count
                    seen :int Printer\\arena_place\\field(arena ops\\roots + at)
                    if: seen = Printer\\field\\mark
                        noted := noted + 1U
                    else:
                        # the marks inside a string belong to the string and stay where they are
                        if: seen != Printer\\field\\comment && seen != Printer\\field\\string_mark
                            if: seen != Printer\\field\\literal && seen != Printer\\field\\record && seen != Printer\\field\\square && seen != Printer\\field\\atom && seen != Printer\\field\\group
                                # an operation is one expression too; a Frame headed by a word is a field of a body and keeps its marks
                                headed :@KernelLmx Names\\arena_slot\\lookup(arena ops\\roots + at)
                                if: seen != Printer\\field\\frame || headed = 0 || length(headed) = 0U
                                    return: 0
                                if: Text\\value\\is_sign(((cast: (@char) headed\\storage))[0]) = 0
                                    return: 0
                            values := values + 1U
                    at := at + 1U
                if: noted = 0U || values > 1U
                    return: 0
                parent :@OperationList below\\ops
                # the name of the declaration is the cell before it (`name :T value` is the name and the TYPE's Structure): the marks go before the name
                before :size_t list\\pindex
                if: before > 0U
                    named :int Printer\\arena_place\\field(arena parent\\roots + before - 1U)
                    if: named = Printer\\field\\atom || named = Printer\\field\\composite
                        before := before - 1U
                kept :size_t 0U
                at := 0U
                while: at < ops\\root_count
                    field :int Printer\\arena_place\\field(arena ops\\roots + at)
                    if: field != Printer\\field\\mark
                        ops\\roots[kept] := ops\\roots[at]
                        kept := kept + 1U
                    else:
                        if: Operations\\list_to_int\\room(parent) != 0
                            return: 1
                        j :size_t parent\\root_count
                        while: j > before
                            parent\\roots[j] := parent\\roots[j - 1U]
                            j := j - 1U
                        parent\\roots[before] := ops\\roots[at]
                        parent\\root_count := parent\\root_count + 1U
                        # what the list below keeps by the number of a root moves with its roots
                        if: parent\\holder = 0 && parent\\index >= before
                            parent\\index := parent\\index + 1U
                        if: parent\\root_index >= before
                            parent\\root_index := parent\\root_index + 1U
                        e :size_t 0U
                        while: e < below\\mark_count
                            event :size_t below\\marks[e]
                            if: (event % 2U = 1U && event / 2U >= before) || (event % 2U = 0U && event / 2U > before)
                                below\\marks[e] := event + 2U
                            e := e + 1U
                        list\\pindex := list\\pindex + 1U
                        before := before + 1U
                    at := at + 1U
                ops\\root_count := kept
                return: 0
        ---
'''
anchor = "        state_list_to_ref_lmx:\n            state :@ReadState\n"
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, group + anchor)
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
def mend(name, old, new):
    path = sys.argv[1] + "/" + name
    held = io.open(path, encoding="utf-8", newline="").read()
    ends = "\r\n" if "\r\n" in held else "\n"
    text = held.replace("\r\n", "\n")
    assert text.count(old) == 1, (name, text.count(old), old)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new).replace("\n", ends))
# A Mix mark stands between the cells of the lines form and is no item of them: its line ends with no comma (230 wrote `{n},`, which the reader refuses, so that a program
# with a mark line in a method did not start)
mend("writer.lm2", """                if: kind = Printer\\field\\skip
                    # a skip brings the separator that makes it on its own line: none is waited for before the next cell
                    form\\comma := 2
                    if: stands = 0
                        Printer\\state_column\\newline(state\\page deeper)
                    return
""", """                if: kind = Printer\\field\\skip
                    # a skip brings the separator that makes it on its own line: none is waited for before the next cell
                    form\\comma := 2
                    if: stands = 0
                        Printer\\state_column\\newline(state\\page deeper)
                    return
                if: kind = Printer\\field\\mark || kind = Printer\\field\\disabled_mark
                    form\\comma := 0
                    if: stands = 0
                        Printer\\state_column\\newline(state\\page deeper)
                    return
""")
print("ok a mark inside a declaration of one value stands before it; a mark line is written with no comma")
