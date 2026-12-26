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
print('roundtrip laid')
