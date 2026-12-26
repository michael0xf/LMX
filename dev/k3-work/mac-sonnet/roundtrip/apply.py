# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over 223 and the shares of texts owner-active, array-forms, reader-doors, array-group). writer.lm2.
# THE WRITER OF sys.toLmx: what it writes reads back to the same graph (cloud-opus-3, FINDS.md 8-10 and 14). NOT PROVEN yet.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# FINDS 14: a numeral written with its own sign is read back as a prefix operation on its digits (`-2 ** k` is -(2 ** k)): under a sign that binds
# tighter than that prefix takes (`**`, `\`), as the first operand, it gets a bracket
lay('writer.lm2', '''            leaf:
                Writer\\state\\before(state)
                if: state\\page\\failed != 0
                    return
                form :@WriterForm state\\forms + (state\\count - 1U)
                form\\written := form\\written + 1U
''', '''            leaf:
                Writer\\state\\before(state)
                if: state\\page\\failed != 0
                    return
                form :@WriterForm state\\forms + (state\\count - 1U)
                form\\written := form\\written + 1U
                # a numeral written with its own sign reads as that sign over its digits: as the first operand of a sign that binds tighter it needs
                # a bracket
                signed :int 0
                if: form\\role = Writer\\role\\operation && form\\written = 1U && Writer\\arena_slot_to_int_signed\\numeral(state\\page\\arena state\\walk\\slot) != 0
                    under :@ExpressionSign Writer\\arena_node_list_to_ref_sign\\row(state\\page\\arena state\\signs form\\node)
                    minus :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\signs Names\\arena_bytes_count\\intern(state\\page\\arena "-" 1U))
                    if: under != 0 && minus != 0 && under\\priority > minus\\threshold
                        signed := 1
                        Printer\\state_word\\write(state\\page "(")
''')
lay('writer.lm2', '''                else:
                    Writer\\state_cell\\cell(state)
                if: (form\\flags & Writer\\flag\\lines) != 0
                    Writer\\form\\comma(state form)
''', '''                else:
                    Writer\\state_cell\\cell(state)
                if: signed != 0
                    Printer\\state_word\\write(state\\page ")")
                if: (form\\flags & Writer\\flag\\lines) != 0
                    Writer\\form\\comma(state form)
''')
lay('writer.lm2', '''        arena_node_list_to_ref_sign:
            arena :@KernelArena
''', '''        arena_slot_to_int_signed:
            arena :@KernelArena
            slot :@@
            return: int
            numeral:
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0 || length(word) < 2U
                    return: 0
                first :char ((cast: (@char) word\\storage))[0]
                second :char ((cast: (@char) word\\storage))[1]
                return: (cast: (int) ((first = '-' || first = '+') && ((second >= '0' && second <= '9') || second = '.')))
        ---
        arena_node_list_to_ref_sign:
            arena :@KernelArena
''')
# FINDS 8.11: the body of a declaration written without brackets: the declaration has already broken the line and stands one level in, so the group's first
# cell needs no break of its own and its cells stand at that level, not one deeper (a second break left an empty line, which closes the declaration)
lay('writer.lm2', '''                kind :int Printer\\arena_place\\field(state\\page\\arena cells + at)
                # the marks of a string are not written: the last cell written may stand before them
''', '''                kind :int Printer\\arena_place\\field(state\\page\\arena cells + at)
                deeper :size_t form\\column + 4U
                stands :int 0
                if: (form\\flags & Writer\\flag\\unbracketed) != 0
                    deeper := form\\column
                    if: at = 0U
                        stands := 1
                # the marks of a string are not written: the last cell written may stand before them
''')
lay('writer.lm2', '''                    form\\comma := 0
                    Printer\\state_column\\newline(state\\page form\\column + 4U)
                    return
                if: kind = Printer\\field\\skip
                    # a skip brings the separator that makes it on its own line: none is waited for before the next cell
                    form\\comma := 2
                    Printer\\state_column\\newline(state\\page form\\column + 4U)
                    return
                Printer\\state_column\\newline(state\\page form\\column + 4U)
''', '''                    form\\comma := 0
                    if: stands = 0
                        Printer\\state_column\\newline(state\\page deeper)
                    return
                if: kind = Printer\\field\\skip
                    # a skip brings the separator that makes it on its own line: none is waited for before the next cell
                    form\\comma := 2
                    if: stands = 0
                        Printer\\state_column\\newline(state\\page deeper)
                    return
                if: stands = 0
                    Printer\\state_column\\newline(state\\page deeper)
''')
# FINDS 8.7: a comment separates nothing; where only comments stand before a line that begins with a sign, no comma is written (it made an empty position);
# with an item before them, the comma keeps the sign from joining it
lay('writer.lm2', '''                if: Printer\\arena_place\\field(arena cells + (at - 1U)) = Printer\\field\\skip || Writer\\arena_slot_list_to_int_side\\test(arena cells + (at - 1U) state\\signs 1U) != 0
                    return
                Printer\\state_word\\write(state\\page ",")
''', '''                back :size_t at
                while: back != 0U && Printer\\arena_place\\field(arena cells + (back - 1U)) = Printer\\field\\comment
                    back := back - 1U
                if: back = 0U
                    return
                if: Printer\\arena_place\\field(arena cells + (back - 1U)) = Printer\\field\\skip || Writer\\arena_slot_list_to_int_side\\test(arena cells + (back - 1U) state\\signs 1U) != 0
                    return
                Printer\\state_word\\write(state\\page ",")
''')
# FINDS 8.4: a head that begins with a square (`[]a:`) is written with its colon under another head too
lay('writer.lm2', '''                if: Printer\\arena_place\\field(arena parts) = Printer\\field\\group
                    return: 1
''', '''                if: Printer\\arena_place\\field(arena parts) = Printer\\field\\group || Printer\\arena_place\\field(arena parts) = Printer\\field\\square
                    return: 1
''')
# FINDS 8.5: the steps of a TYPE path are atoms `\`; a value that begins with `\` is no step, so the body below does not move to the value's line
lay('writer.lm2', '''                while: at + 1U < length(list) && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "\\\\") != 0
''', '''                while: at + 1U < length(list) && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\atom && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "\\\\") != 0
''')
print('roundtrip laid')
