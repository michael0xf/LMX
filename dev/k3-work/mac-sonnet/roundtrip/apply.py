# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over 223 and the shares of texts owner-active, array-forms, reader-doors, array-group). writer.lm2.
# THE WRITER OF sys.toLmx: what it writes reads back to the same graph (cloud-opus-3, FINDS.md 8-10 and 14). NOT PROVEN yet.
# The heads written with a colon (colon_headed: 8.4 `[]a:`, `@[]@:`) are mac-numbers' place and are not touched here.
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
# FINDS 8.5: the steps of a TYPE path are atoms `\`; a value that begins with `\` is no step, so the body below does not move to the value's line
lay('writer.lm2', '''                while: at + 1U < length(list) && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "\\\\") != 0
''', '''                while: at + 1U < length(list) && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\atom && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) "\\\\") != 0
''')
# FINDS 8.3: after a glued `@` the first bracket is the form's own, so an operand that is a group gets a second pair
lay('writer.lm2', '''                if: kind = Printer\\field\\skip && at + 1U != length(parent\\node)
''', '''                if: use = Writer\\use\\prefix && kind = Printer\\field\\group
                    of_sign :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) parent\\node))
                    if: of_sign != 0 && length(of_sign) = 1U && Printer\\arena_name_word\\equals(arena of_sign "@") != 0
                        Printer\\state_word\\write(state\\page "(")
                        form\\flags := Writer\\flag\\bracket
                        form\\outer := parent\\node
                        form\\stopped := 0
                        return
                if: kind = Printer\\field\\skip && at + 1U != length(parent\\node)
''')
# FINDS 8.1: after the value of a declaration a deeper line is read as a group. So only a body (a group, a comment) goes below the value; where further plain cells
# follow the value, the value goes below the TYPE with them (`x :int` over `5`, `6`), as the source that makes such cells writes it
lay('writer.lm2', '''                        if: at > Writer\\arena_list_to_size_t\\valued(state\\page\\arena form\\node)
                            Printer\\state_column\\newline(state\\page form\\column + 4U)
                            return
''', '''                        valued_at :size_t Writer\\arena_list_to_size_t\\valued(state\\page\\arena form\\node)
                        body_cells :@@ (cast: (@@) form\\node\\storage)
                        value_at :size_t valued_at
                        if: value_at < length(form\\node) && Printer\\arena_place\\field(state\\page\\arena body_cells + value_at) = Printer\\field\\atom
                            colon_word :@KernelLmx Names\\arena_slot\\lookup(state\\page\\arena body_cells + value_at)
                            if: colon_word != 0 && Printer\\arena_name_word\\equals(state\\page\\arena colon_word ":") != 0
                                value_at := value_at + 1U
                        plain_after :int 0
                        each :size_t value_at + 1U
                        while: each < length(form\\node)
                            of_each :int Printer\\arena_place\\field(state\\page\\arena body_cells + each)
                            if: of_each != Printer\\field\\group && of_each != Printer\\field\\comment && of_each != Printer\\field\\string_mark && of_each != Printer\\field\\skip
                                plain_after := 1
                            each := each + 1U
                        if: plain_after != 0 && at >= value_at
                            Printer\\state_column\\newline(state\\page form\\column + 4U)
                            return
                        if: at > valued_at
                            if: state\\walk\\kind = Printer\\field\\group || state\\walk\\kind = Printer\\field\\comment || Printer\\arena_place\\field(state\\page\\arena body_cells + (at - 1U)) = Printer\\field\\group || Printer\\arena_place\\field(state\\page\\arena body_cells + (at - 1U)) = Printer\\field\\comment
                                Printer\\state_column\\newline(state\\page form\\column + 4U)
                                return
''')
# FINDS 8.1: what follows a `:` of a declaration is glued to it, its value as its TYPE (`a :int :x`)
lay('writer.lm2', '''                    if: at != 0U && (form\\flags & Writer\\flag\\glued) = 0 && (role != Writer\\role\\declaration || (at != 1U && Writer\\state_to_int\\mark(state) = 0))
                        Printer\\state\\space(state\\page)
''', '''                    if: at != 0U && (form\\flags & Writer\\flag\\glued) = 0 && (role != Writer\\role\\declaration || (at != 1U && Writer\\state_to_int\\mark(state) = 0))
                        glue :int 0
                        if: role = Writer\\role\\declaration
                            marks :@@ (cast: (@@) form\\node\\storage)
                            before_word :@KernelLmx Names\\arena_slot\\lookup(state\\page\\arena marks + (at - 1U))
                            if: before_word != 0 && Printer\\arena_name_word\\equals(state\\page\\arena before_word ":") != 0 && Printer\\arena_place\\field(state\\page\\arena marks + (at - 1U)) = Printer\\field\\atom
                                glue := 1
                        if: glue = 0
                            Printer\\state\\space(state\\page)
''')
print('roundtrip laid')
