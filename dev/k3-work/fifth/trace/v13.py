"""V13 (READER-FORMS 9): a matrix operation with arguments, the operands, then args := (the cells as written), then the settings (LMX_grammar 5.7, TENSOR_EXPRESSIONS)."""
import io

D = 'dev/k3-work/fifth/kernel-3/kernel/'


def edit(name, a, b):
    p = D + name
    s = io.open(p, encoding='utf-8', newline='').read()
    if s.count(a) != 1:
        raise SystemExit('%s: %d of %r' % (name, s.count(a), a[:100]))
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))


edit('layout.lm2', """        # 1 for the group of a depth modifier: it is no field of the list below, it waits there for its operation
        modifier :int
""", """        # 1 for the group of a depth modifier: it is no field of the list below, it waits there for its operation
        modifier :int
        # of a matrix operation with arguments: 1 while the list after `op:` is read (every sign is a cell), 2 in its settings behind the `;`; where the `)` of
        # `[op(args)]` stands, 0 for none; the cells of the arguments once the settings began
        args :int, skip :size_t, cells :@KernelLmx
""")
edit('layout.lm2', """        dot :@KernelLmx, depth :@KernelLmx, wrapped :@KernelLmx
""", """        dot :@KernelLmx, depth :@KernelLmx, wrapped :@KernelLmx
        # the cells that the next operation takes behind its operands: of a matrix operation, its arguments and settings
        appended :@KernelLmx
""")

edit('operations.lm2', """            made :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(list name 2U)
            if: made = 0
                return: -1
            outer :@KernelLmx list\\waiting""", """            extra :size_t 0U
            if: list\\appended != 0
                extra := length(list\\appended)
            made :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(list name 2U + extra)
            if: made = 0
                return: -1
            if: extra != 0U
                Operations\\list_node_to_int\\appended(list made 2U)
            outer :@KernelLmx list\\waiting""")
edit('operations.lm2', """            made :@KernelLmx Operations\\list_name_to_ref_lmx\\prefixed(list name)
            if: made = 0
                return: -1
            outer :@KernelLmx list\\waiting""", """            made :@KernelLmx 0
            if: list\\appended = 0
                made := Operations\\list_name_to_ref_lmx\\prefixed(list name)
            else:
                made := Operations\\list_name_count_to_ref_lmx\\make(list name 1U + length(list\\appended))
            if: made = 0
                return: -1
            if: list\\appended != 0
                Operations\\list_node_to_int\\appended(list made 1U)
            outer :@KernelLmx list\\waiting""")

edit('reader.lm2', """            behind :int Reader\\text_index_stop_to_int\\glued_before(state\\text list\\opened stop)
            ahead :int Reader\\text_index_stop_to_int\\glued_after(state\\text at + 1U stop)
            ops :@OperationList below\\ops
""", """            behind :int Reader\\text_index_stop_to_int\\glued_before(state\\text list\\opened stop)
            ahead :int Reader\\text_index_stop_to_int\\glued_after(state\\text at + 1U stop)
            ops :@OperationList below\\ops
            # with arguments, the operation takes behind its operands `args := (cells)` and then each setting
            if: list\\args != 0
                cells :@KernelLmx list\\cells
                settings :@KernelLmx 0
                if: list\\args = 1
                    cells := Reader\\state_list_to_ref_lmx\\made(state list)
                else:
                    settings := Reader\\state_list_to_ref_lmx\\made(state list)
                    if: settings = 0
                        return: 1
                if: cells = 0
                    return: 1
                text :@char state\\text
                state\\text := "args"
                word :@byte Reader\\state_at_past_to_ref_byte\\value(state 0U 4U)
                state\\text := text
                count :size_t 1U
                if: settings != 0
                    count := 1U + length(settings)
                assign :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena ":=" 2U)
                frame :@KernelLmx Operations\\list_name_count_to_ref_lmx\\make(ops assign 2U)
                taken :@KernelLmx Graph\\arena_parent_count\\create(state\\arena 0 count)
                if: word = 0 || assign = 0 || frame = 0 || taken = 0
                    return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                pair :@@ (cast: (@@) frame\\storage)
                pair[0] := (cast: (@) word)
                pair[1] := (cast: (@) cells)
                cells\\parent := frame
                into :@@ (cast: (@@) taken\\storage)
                into[0] := (cast: (@) frame)
                if: settings != 0
                    from :@@ (cast: (@@) settings\\storage)
                    k :size_t 0U
                    while: k < length(settings)
                        into[1U + k] := from[k]
                        k := k + 1U
                ops\\appended := taken
""")

# what the square is and where its arguments begin
edit('reader.lm2', """                if: sign_end > at + 1U && sign_end < stop && text[sign_end] = ']'
""", """                form :int argued()
                if: sign_end > at + 1U && sign_end < stop && (text[sign_end] = ']' || form != 0)
""")
edit('reader.lm2', """            list\\closer := closing
            list\\opened := at
            list\\square := square
""", """            list\\closer := closing
            list\\opened := at
            list\\square := square
            # the list of arguments begins behind the sign: its `:`, or the ( whose ) is passed over when it is reached
            begin :size_t (at + 1U)
            if: square = 1 && closing = ']' && argued() != 0
                list\\args := 1
                signs_end :size_t Scan\\text_end_index_start_to_size_t\\scan_registry_compact_atom_piece(text stop at + 1U)
                if: text[signs_end] = '('
                    list\\skip := Reader\\state_at_stop_to_size_t\\closer(state signs_end stop)
                begin := signs_end + 1U
""")
edit('reader.lm2', """            if: closing = '}' && (k = 0U || Text\\value\\is_line_break(text[k - 1U]) != 0)
                list\\tail := 1
            state\\at := at + 1U
            return: 0
""", """            if: closing = '}' && (k = 0U || Text\\value\\is_line_break(text[k - 1U]) != 0)
                list\\tail := 1
            state\\at := begin
            return: 0
""")

edit('reader.lm2', """        # what stands at the position: a bracket, a closer, a separator, or a piece
        element:
""", """        # 1 where the [ at `at` opens a matrix operation with arguments written `[op: args]`, 2 where `[op(args)]`, 0 otherwise (LMX_grammar 5.7): the sign is one of the
        # table, and the square stands where a sign does (a left operand before it or, for the colon form, the operand glued behind it); elsewhere it is what it was
        argued:
            text :@char state\\text
            if: at + 2U >= stop || text[at] != '[' || Text\\value\\is_sign(text[at + 1U]) = 0 || text[at + 1U] = '.'
                return: 0
            sign_end :size_t Scan\\text_end_index_start_to_size_t\\scan_registry_compact_atom_piece(text stop at + 1U)
            if: sign_end <= at + 1U || sign_end >= stop
                return: 0
            form :int 0
            if: text[sign_end] = ':' && (sign_end + 1U >= stop || (text[sign_end + 1U] != ':' && text[sign_end + 1U] != '='))
                form := 1
            if: text[sign_end] = '('
                form := 2
            if: form = 0
                return: 0
            size_t: width := sign_end - at + 1U
            spelled :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(state\\scratch width 1U))
            if: spelled = 0
                return: 0
            spelled[0] := '['
            Memory\\destination_source_count\\copy(spelled + 1U text + at + 1U width - 2U)
            spelled[width - 1U] := ']'
            key :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena spelled width)
            if: key = 0 || Operations\\list_name_to_ref_sign\\row(state\\open\\ops key) = 0
                return: 0
            shut_at :size_t Reader\\state_at_stop_to_size_t\\closer(state at stop)
            if: shut_at >= stop
                return: 0
            behind :int Reader\\text_index_stop_to_int\\glued_before(text at stop)
            ahead :int Reader\\text_index_stop_to_int\\glued_after(text shut_at + 1U stop)
            ops :@OperationList state\\open\\ops
            if: behind = 0 && ahead = 0 && ops\\last != 0 && ops\\waiting = 0
                return: form
            if: form = 1 && behind = 0 && ahead != 0
                return: form
            return: 0
        # what stands at the position: a bracket, a closer, a separator, or a piece
        element:
            # the ) of `[op(args)]` ends the list of arguments, which its ] then closes
            if: state\\open\\skip != 0U && at = state\\open\\skip
                state\\at := at + 1U
                return: 0
            if: state\\open\\args != 0
                first :char state\\text[at]
                # the `;` ends the arguments; what follows is read as any field, a setting an ordinary named actual
                if: first = ';' && state\\open\\args = 1
                    state\\open\\cells := Reader\\state_list_to_ref_lmx\\made(state state\\open)
                    if: state\\open\\cells = 0
                        return: 1
                    Operations\\list_to_int\\release(state\\open\\ops)
                    state\\open\\ops := Operations\\list_to_ref_list\\fresh(state\\template)
                    if: state\\open\\ops = 0
                        return: Reader\\state_code_at_message\\refuse(state 1 0U "out of memory while building the graph")
                    state\\open\\args := 2
                    state\\at := at + 1U
                    return: 0
                # inside the list every sign is a cell and nothing is grouped (the sign of a link describes coordinates, TENSOR_EXPRESSIONS)
                if: state\\open\\args = 1 && Text\\value\\is_sign(first) != 0 && first != '.' && first != '\\\\' && !(first = '-' && at + 1U < stop && Text\\value\\is_decimal_digit(state\\text[at + 1U]) != 0)
                    cell_end :size_t Scan\\text_end_index_start_to_size_t\\scan_registry_compact_atom_piece(state\\text stop at)
                    state\\at := cell_end
                    return: Reader\\state_at_past_to_int\\word(state at cell_end)
""")
# a colon glued to a name heads a Frame inside the arguments too (a pair of names is one cell, LMX_grammar :1006)
edit('reader.lm2', """            if: next = ':' && (past + 1U >= stop || (text[past + 1U] != ':' && text[past + 1U] != '=')) && state\\open\\square != 1
                parent :int state\\open\\square""", """            if: next = ':' && (past + 1U >= stop || (text[past + 1U] != ':' && text[past + 1U] != '=')) && (state\\open\\square != 1 || state\\open\\args = 1)
                parent :int state\\open\\square""")
