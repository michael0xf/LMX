"""A declaration kept as written is the cells `:`, then the TYPE as ONE value, then what the source wrote after it (LMX_grammar :150, the colon is a boundary sign: there is no word `:T`)."""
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


s = io.open(K + 'builder.lm2', encoding='utf-8', newline='').read()
a = s.index("    # whether the cell is the Structure of the parts `:` and then pointer marks only")
b = s.index("    arena_name_to_ref_lmx:\n", a)
s = s[:a] + s[b:]
a = s.index("        # THE reader of a single declaration `name :T value` the Builder did not settle")
b = s.index("    arena_structure_index_declared_to_ref_lmx:\n", a)
s = s[:a] + """        # THE reader of a single declaration `name :T value` the Builder did not settle, for every pass that reads it after the Builder. It is ONE cell: a
        # Structure named by the declared name (the table, by its address), whose cells are the colon `:`, the TYPE as ONE value (a word, a composite
        # named by itself, or the one Frame or square it is) and then what was written after the head. The declared name comes from the table, never from
        # an atom beside the value. It gives the TYPE head: the word, the composite, or for a TYPE of one Structure the Structure of that one part; the
        # declared name through declared; the tail is the cells from the third. 0 where the cell at place is no such Structure (a record of a system TYPE
        # is read as a record). Where declared is 0 it only says whether the cell is such a declaration: the result is then no head.
        head:
            if: Records\\value\\type_of((cast: (@byte) place@)) != Types\\arena_to_ref_lmx\\structure(arena)
                return: 0
            name :@KernelLmx Names\\arena_slot\\lookup(arena place)
            if: name = 0 || length(name) = 0U || Records\\value\\type_of((cast: (@byte) name)) != Types\\arena_to_ref_lmx\\characters(arena)
                return: 0
            first :char ((cast: (@char) name\\storage))@
            if: first != '`' && Scan\\character\\is_word_start_byte(first) = 0
                return: 0
            body :@KernelLmx (cast: (@KernelLmx) place@)
            if: length(body) < 2U
                return: 0
            cells :@@ (cast: (@@) body\\storage)
            if: Records\\value\\type_of((cast: (@byte) cells[0])) != Types\\arena_to_ref_lmx\\name(arena)
                return: 0
            colon :@KernelLmx Names\\arena_slot\\lookup(arena @cells[0])
            if: colon = 0 || Records\\value\\type_of((cast: (@byte) colon)) != Types\\arena_to_ref_lmx\\characters(arena) || length(colon) != 1U || ((cast: (@char) colon\\storage))@ != ':'
                return: 0
            if: declared = 0
                return: colon
            declared@ := name
            written :@KernelLmx Names\\arena_slot\\lookup(arena @cells[1])
            if: Records\\value\\type_of((cast: (@byte) cells[1])) = Types\\arena_to_ref_lmx\\name(arena) || (cast: (@) written) = cells[1]
                return: written
            one :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
            if: one = 0
                return: 0
            held :@@ (cast: (@@) one\\storage)
            held[0] := cells[1]
            return: one
    ---
""" + s[b:]
a = s.index("                # a declaration the TYPE does not admit is ONE cell as well")
b = s.index("            slots[index - 1U] := record\n", a)
s = s[:a] + """                # a declaration the TYPE does not admit is ONE cell as well: a Structure named by the declared name (the table, by its address), whose
                # cells are the colon, the TYPE as one value and then what the Frame held. The pair exists in the output of P0 only.
                made :@KernelLmx Graph\\arena_parent_count\\create(arena structure length(frame) + 2U)
                mark :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                if: made = 0 || mark = 0 || Names\\arena_address_record\\bind(arena mark Names\\arena_bytes_count\\intern(arena ":" 1U)) != 0 || Names\\arena_address_record\\bind(arena made declared) != 0
                    status@ := 1
                    return: 3
                fields :@@ (cast: (@@) made\\storage)
                fields[0] := mark
                # the TYPE: a word as its atom, a TYPE of one Structure (a path) as that Structure, a composite as the value named by itself
                if: Records\\value\\type_of((cast: (@byte) head)) != Types\\arena_to_ref_lmx\\structure(arena)
                    word :@byte Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\name(arena))
                    if: word = 0 || Names\\arena_address_record\\bind(arena word head) != 0
                        status@ := 1
                        return: 3
                    fields[1] := word
                else:
                    if: length(head) = 1U
                        fields[1] := ((cast: (@@) head\\storage))@
                    else:
                        if: Names\\arena_address_record\\bind(arena head head) != 0
                            status@ := 1
                            return: 3
                        fields[1] := head
                    if: Records\\value\\type_of((cast: (@byte) fields[1])) = Types\\arena_to_ref_lmx\\structure(arena)
                        sys.changeParent((cast: (@KernelLmx) fields[1]) made)
                at := 0U
                while: at < length(frame)
                    fields[at + 2U] := inner[at]
                    if: Records\\value\\type_of((cast: (@byte) inner[at])) = Types\\arena_to_ref_lmx\\structure(arena)
                        sys.changeParent((cast: (@KernelLmx) inner[at]) made)
                    at := at + 1U
                slots[index - 1U] := made
                if: Graph\\arena_source_source_index_destination_destination_index_count\\copy_slots(arena, structure, index + 1U, structure, index, length(structure) - index - 1U) != 0
                    status@ := 1
                    return: 3
                structure\\length := length(structure) - 1U
                return: 1
""" + s[b:]
io.open(K + 'builder.lm2', 'w', encoding='utf-8', newline='').write(s)

patch('printer', [
    ("""        # a single declaration the Builder left as ONE cell (the reader is Builder\\arena_place_declared_to_ref_lmx): the declared name, the head with its
        # colon, then what the source wrote after it, as one short form.""", """        # a single declaration the Builder left as ONE cell (the reader is Builder\\arena_place_declared_to_ref_lmx): the declared name, the colon with its
        # TYPE glued, then what the source wrote after it, as one short form."""),
    ("""            if: length(body) > 1U
                Printer\\state_kind_list_column_flags\\push(state Printer\\job\\inline body column Printer\\flag\\led)
                if: state\\failed = 0
                    state\\jobs[state\\count - 1U]\\at := 1U
""", """            if: length(body) > 2U
                Printer\\state_kind_list_column_flags\\push(state Printer\\job\\inline body column Printer\\flag\\led)
                if: state\\failed = 0
                    state\\jobs[state\\count - 1U]\\at := 2U
"""),
    ("""            Printer\\state\\space(state)
            Printer\\state_name_column\\written(state Names\\arena_slot\\lookup(arena cells) column)
    ---
""", """            Printer\\state\\space(state)
            Printer\\state_name_column\\written(state Names\\arena_slot\\lookup(arena cells) column)
            Printer\\state_name_column\\written(state Names\\arena_slot\\lookup(arena cells + 1U) column)
    ---
"""),
])

patch('writer', [
    ("""                if: at != 0U && (form\\flags & Writer\\flag\\glued) = 0 && (role != Writer\\role\\declaration || Writer\\state_to_int\\mark(state) = 0)
""", """                # the TYPE of a kept declaration is written glued after its colon
                if: at != 0U && (form\\flags & Writer\\flag\\glued) = 0 && (role != Writer\\role\\declaration || (at != 1U && Writer\\state_to_int\\mark(state) = 0))
"""),
    ("""            # the place of the value of a declaration in its body: the cell after its TYPE and after the `\\` steps of a TYPE path
            at :size_t 1U
""", """            # the place of the value of a declaration in its body: the cell after its colon and its TYPE, and after the `\\` steps of a TYPE path
            at :size_t 2U
"""),
])

patch('walk', [
    ("""            if: body_cells < 1U || body_cells > 2U
                return: Walk\\state_form_to_int\\note(state "declaration_form")""", """            if: body_cells < 2U || body_cells > 3U
                return: Walk\\state_form_to_int\\note(state "declaration_form")"""),
    ("""                if: body_cells = 1U
                    whole :@KernelLmx""", """                if: body_cells = 2U
                    whole :@KernelLmx"""),
    ("""                        if: body_cells = 2U
                            LowerOut\\text_char_to_int\\put(text ' ')
                            valued :int Walk\\state_slot_indent_text_to_int\\expression(state inner + 1U indent text)""", """                        if: body_cells = 3U
                            LowerOut\\text_char_to_int\\put(text ' ')
                            valued :int Walk\\state_slot_indent_text_to_int\\expression(state inner + 2U indent text)"""),
    ("""                if: counted_cells = 2U
                    names_seen""", """                if: counted_cells = 3U
                    names_seen"""),
    ("""                if: counted_cells = 1U
                    if: LowerOut\\text_char_to_int\\put(text '0') != 0""", """                if: counted_cells = 2U
                    if: LowerOut\\text_char_to_int\\put(text '0') != 0"""),
    ("""                if: length(reference_body) < 2U
""", """                if: length(reference_body) < 3U
"""),
    ("""                reference_head :@KernelLmx Names\\arena_slot\\lookup(arena reference_cells + 1U)
                if: Printer\\arena_place\\field(arena reference_cells + 1U) !=""", """                reference_head :@KernelLmx Names\\arena_slot\\lookup(arena reference_cells + 2U)
                if: Printer\\arena_place\\field(arena reference_cells + 2U) !="""),
    ("""                if: Walk\\state_slot_text_to_int\\node(state reference_cells + 1U text) != 0""", """                if: Walk\\state_slot_text_to_int\\node(state reference_cells + 2U text) != 0"""),
    ("""                declared_at :size_t 0U
                while: declared_at < length(declared_holder)""", """                declared_at :size_t 2U
                while: declared_at < length(declared_holder)"""),
])
