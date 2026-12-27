# Loaded by apply.py: the words for a declared value that is no number, fits no TYPE or has a fraction for an integer place, where that value is read.
UNFIT = r'''        state_cell_to_ref_char_unfit:
            state :@WalkState
            cell :@@
            return: @char
            # for a declaration `name :T value` with a system numeric TYPE: the words that refuse a READ of its written value, 0 where the value stands (LMX_grammar 1.3, LMX_semantics 2.6); state wanted then
            # names the spelling
            words:
                arena :@KernelArena state\arena
                if: cell = 0 || Printer\arena_place\field(arena cell) != Printer\field\declaration
                    return: 0
                return: Walk\state_node_to_ref_char_unfit\words(state (cast: (@KernelLmx) cell@))
        ---
        # the same asked of the declaration's Structure: its cells are the colon, the TYPE and what was written after it
        state_node_to_ref_char_unfit:
            state :@WalkState
            declared :@KernelLmx
            return: @char
            words:
                arena :@KernelArena state\arena
                if: declared = 0 || Records\value\type_of((cast: (@byte) declared)) != Types\arena_to_ref_lmx\structure(arena) || length(declared) < 3U
                    return: 0
                head :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) declared\storage) + 1U)
                if: head = 0 || Records\value\type_of((cast: (@byte) head)) != Types\arena_to_ref_lmx\characters(arena)
                    return: 0
                type :@KernelLmx Types\arena_spelling\system(arena head)
                if: type = 0
                    return: 0
                class :@KernelLmx Types\item_to_ref_lmx\numeric(type)
                floating_place :int (cast: (int) (class != 0 && class = Types\arena_to_ref_lmx\floating_class(arena)))
                integer_place :int (cast: (int) (class != 0 && (class = Types\arena_to_ref_lmx\signed_class(arena) || class = Types\arena_to_ref_lmx\unsigned_class(arena))))
                if: floating_place = 0 && integer_place = 0
                    return: 0
                value :@byte (cast: (@byte) ((cast: (@@) declared\storage))[2])
                text :@char 0
                count :size_t 0U
                left :int (cast: (int) (Records\value\type_of(value) = Types\arena_to_ref_lmx\literal_spelling(arena)))
                if: left != 0
                    held :@@ (cast: (@@) value)
                    characters :@KernelLmx (cast: (@KernelLmx) held@)
                    text := (cast: (@char) characters\storage)
                    count := length(characters)
                else:
                    written_type :@KernelLmx Types\arena_record_to_ref_lmx\numeric(arena value)
                    spelled :@KernelLmx 0
                    if: written_type != 0
                        spelled := Names\arena_address\lookup(arena (cast: (@) value))
                    if: spelled != 0 && Records\value\type_of((cast: (@byte) spelled)) = Types\arena_to_ref_lmx\characters(arena)
                        text := (cast: (@char) spelled\storage)
                        count := length(spelled)
                skip :size_t 0U
                if: count > 1U && text[0] = '-'
                    skip := 1U
                said :@char 0
                if: count > skip && Scan\text_end_index_start_to_int\number_at(text + skip count - skip 0U) != 0
                    if: Literal\text_count_written\number(text + skip count - skip) = 0
                        said := "a written number is no number: a digit its base has not, or an unknown suffix (LMX_grammar 1.3)"
                    else:
                        if: left != 0
                            radix :uint 0U
                            digits :ulonglong 0
                            ending :int 0
                            got :int Literal\text_count_radix_value_suffix\integer(text + skip count - skip @radix @digits @ending)
                            if: got = 2 && (ending != 0 || integer_place != 0)
                                said := "a written number fits no numeric TYPE (LMX_grammar 1.3)"
                            if: got = 0
                                precision :int 1
                                if: type = Literal\arena_spelled\system(arena "float")
                                    precision := 0
                                if: type = Literal\arena_spelled\system(arena "ldouble") || integer_place != 0
                                    precision := 2
                                real :ldouble 0
                                if: Literal\text_count_precision_value\floating(text + skip count - skip precision @real) = 2
                                    said := "a written number fits no numeric TYPE (LMX_grammar 1.3)"
                if: said = 0 && left = 0 && integer_place != 0
                    decimal_type :@KernelLmx Types\arena_record_to_ref_lmx\numeric(arena value)
                    if: decimal_type != 0 && Types\item_to_ref_lmx\numeric(decimal_type) = Types\arena_to_ref_lmx\written_decimal(arena)
                        negative :int 0
                        magnitude :ulonglong 0ULL
                        whole_kind :int Builder\arena_exact_whole\whole(arena value @negative @magnitude)
                        if: whole_kind = 0
                            said := "the conversion table has no route from a written number with a fraction into an integer TYPE (LMX_semantics 2.6: a loss is written, cast:)"
                        if: whole_kind < 0
                            said := "a written number fits no numeric TYPE (LMX_grammar 1.3)"
                if: said != 0
                    state\wanted := Names\arena_bytes_count\intern(arena text count)
                return: said
        ---
'''


def patch(edit):
    edit("walk.lm2", [(
        '''        state_default_text_to_int:
            state :@WalkState
''', UNFIT + '''        state_default_text_to_int:
            state :@WalkState
''', 1), (
        # an input the call leaves out reads the declared value
        '''                            graph_part :int -1
                            behind_pointer :int (cast: (int) (slot != 0 && slot = state\\view_frame))
''', '''                            refused_read :@char 0
                            if: formal_array = 0
                                refused_read := Walk\\state_cell_to_ref_char_unfit\\words(state formal_cell)
                            if: refused_read != 0
                                kept_reads_group :@KernelLmx state\\group
                                state\\group := group
                                refused_spelling :@KernelLmx state\\wanted
                                read_at_all :int Walk\\state_method_reads_to_int\\method(state saved formal_name)
                                state\\group := kept_reads_group
                                if: read_at_all != 0
                                    state\\wanted := refused_spelling
                                    return: Walk\\state_rule_to_int\\refuse(state refused_read)
                                if: LowerOut\\text_char_to_int\\put(text '0') != 0
                                    return: 2
                                at := at + 1U
                                continue
                            graph_part :int -1
                            behind_pointer :int (cast: (int) (slot != 0 && slot = state\\view_frame))
''', 1), (
        # a path to the field reads it
        '''                if: Printer\\arena_place\\field(arena met\\cell) = Printer\\field\\declaration
                    return: Walk\\state_form_to_int\\note(state "the field is a declaration that is not one record" 0)
''', '''                if: Printer\\arena_place\\field(arena met\\cell) = Printer\\field\\declaration
                    refused_field :@char Walk\\state_cell_to_ref_char_unfit\\words(state met\\cell)
                    if: refused_field != 0
                        return: Walk\\state_rule_to_int\\refuse(state refused_field)
                    return: Walk\\state_form_to_int\\note(state "the field is a declaration that is not one record" 0)
''', 1)])
    # the same field read as a place of the graph
    edit("walk.lm2", [(
        '''                    if: aimed_at != 0
                        return: Walk\\state_owner_text_to_int\\graph_node(state aimed_at text)
                    return: Walk\\state_form_to_int\\note(state "the field is a declaration that is not one record" 0)
''', '''                    if: aimed_at != 0
                        return: Walk\\state_owner_text_to_int\\graph_node(state aimed_at text)
                    refused_leaf :@char Walk\\state_cell_to_ref_char_unfit\\words(state leaf)
                    if: refused_leaf != 0
                        return: Walk\\state_rule_to_int\\refuse(state refused_leaf)
                    return: Walk\\state_form_to_int\\note(state "the field is a declaration that is not one record" 0)
''', 1)])
    # the interpreter says the same words where it meets the written value
    edit("interpreter.lm2", [(
        '''                    if: count > 1U
                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
''', '''                    if: count > 1U
                        unfit_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: unfit_walking != 0
                            unfit_words :@char Walk\\state_node_to_ref_char_unfit\\words(unfit_walking within)
                            if: unfit_words != 0
                                Interpreter\\state_rule_to_int\\refuse(state unfit_words)
                                return: 0
                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
''', 1), (
        '''                    if: answer\\state != Static\\states\\known
                        return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no number is not interpreted yet")
''', '''                    if: answer\\state != Static\\states\\known
                        written_as :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        if: written_as != 0 && length(written_as) != 0U && Scan\\text_end_index_start_to_int\\number_at((cast: (@char) written_as\\storage) length(written_as) 0U) != 0 && Literal\\text_count_written\\number((cast: (@char) written_as\\storage) length(written_as)) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a written number is no number: a digit its base has not, or an unknown suffix (LMX_grammar 1.3)")
                        return: Interpreter\\state_rule_to_int\\refuse(state "a value that is no number is not interpreted yet")
''', 1)])
