# apply.py KERNELFOLDER, over bare-local: a value stored into a field found by name, `p\n := value` (fable_pc, WALK-NOTES, 27 December, «a store by name»)
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:110]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('names.lm2',('''        # THE VALUE OF A FIELD FOUND BY NAME (LMX_semantics 9.1.4''','''        # A VALUE STORED INTO A FIELD FOUND BY NAME: `spelled` is the TYPE of the value at `value`, `0` a written zero. The field takes it by the route of the table of the arena that runs, from
        # that TYPE to the TYPE of the field, never by its bytes: 9 into a double is 9.0. No route: the program stops by words. `kept_type` keeps the TYPE of the field where it is that of the value
        slot_bytes_count_spelled_value_kept_to_int:
            slot_of :@@
            bytes :@char
            count :size_t
            spelled :@char
            value :@
            kept_type :@@
            inside :@@
            kept_free :@@
            return: int
            # `inside` holds the Structure the field was found in, `kept_free` the one that was asked last whether it stands under `immutable`
            stored:
                if: inside@ = 0 || kept_free@ != inside@
                    if: inside@ != 0 && Modifiers\\arena_node_to_int\\frozen(Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current()) (cast: (@KernelLmx) inside@)) != 0
                        c.fputs("the place is immutable: nothing writes it (LMX_semantics :1548): " c.stderr)
                        c.fwrite(bytes 1U count c.stderr)
                        Platform\\text\\abort("\\n")
                    kept_free@ := inside@
                into :@KernelLmx 0
                if: slot_of@ != 0
                    into := Records\\value\\type_of((cast: (@byte) slot_of@))
                if: into != 0 && kept_type@ = (cast: (@) into)
                    Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) value) Types\\item\\bytes(into))
                    return: 0
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: into != 0
                    fields :@KernelTypeFields (cast: (@KernelTypeFields) into\\storage)
                    if: fields\\family = Types\\arena_to_ref_lmx\\pointer(arena) && Types\\arena_type_to_int\\bigint_cell(arena into) = 0
                        # a place of an address: 0, an address where it is bare, else an address of its own TYPE
                        if: spelled[0] = '0'
                            ((cast: (@@) slot_of@))@ := 0
                            return: 0
                        if: spelled[0] = '@'
                            fits :int (cast: (int) (into = Types\\arena_to_ref_lmx\\pointer(arena)))
                            if: fits = 0 && spelled[1] != '\\0'
                                aims :@KernelLmx Types\\arena_spelled_description\\get(arena spelled + 1)
                                fits := (cast: (int) (aims != 0 && aims = (cast: (@KernelLmx) (fields\\target)@)))
                            if: fits != 0
                                ((cast: (@@) slot_of@))@ := ((cast: (@@) value))@
                                return: 0
                    else:
                        if: spelled[0] != '@'
                            named :@char spelled
                            if: spelled[0] = '0'
                                named := "int"
                            from :@KernelLmx Types\\arena_spelled_description\\get(arena named)
                            if: from != 0 && from = into && Types\\arena_type_to_int\\scalar(arena into) != 0
                                kept_type@ := (cast: (@) into)
                                Memory\\destination_source_count\\copy((cast: (@byte) slot_of@) (cast: (@byte) value) Types\\item\\bytes(into))
                                return: 0
                            if: from != 0 && ConversionTable\\admits\\allowed(arena from into) != 0
                                if: Names\\arena_from_value_into_place\\converted(arena from value into slot_of@) = 0
                                    return: 0
                c.fputs("the conversion table has no route from the TYPE of the value to the TYPE of the field: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                c.fputs(spelled c.stderr)
                c.fputs(" to " c.stderr)
                into_name :@KernelLmx 0
                if: into != 0
                    into_name := Types\\arena_type_to_ref_lmx\\system_name(arena into)
                if: into_name != 0
                    c.fwrite((cast: (@char) into_name\\storage) 1U length(into_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                Platform\\text\\abort("\\n")
                return: 1
        ---
        # THE VALUE OF A FIELD FOUND BY NAME (LMX_semantics 9.1.4'''))
ed('walk.lm2',('''                if: at = 37U
                    return: "Thread\\\\owner_index_made_record_to_ref"
''','''                if: at = 37U
                    return: "Thread\\\\owner_index_made_record_to_ref"
                if: at = 38U
                    return: "Names\\\\slot_bytes_count_spelled_value_kept_to_int"
'''),
('''                # the value of an assignment is converted to the TYPE of the place
                # `xs[k] := m` of an Array that owns its instances''','''                # a field found by name: the field takes the value while the program runs (state_slot_indent_text_to_int_named)
                if: state\\flat != 0 && Walk\\lmx_text_to_int\\among(word ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") != 0 && length(body) != 0U && Printer\\arena_place\\field(arena inner) = Printer\\field\\frame
                    path_of :@KernelLmx (cast: (@KernelLmx) inner@)
                    if: path_of != 0 && Walk\\state_unknown_path_to_int\\named(state path_of) != 0
                        if: Walk\\lmx_text_to_int\\among(word ":=") = 0 || length(body) != 2U
                            return: Walk\\state_form_to_int\\note(state "a store by this sign into a field found by name: `:=` is written alone" 0)
                        return: Walk\\state_slot_indent_text_to_int_named\\stored(state inner indent text)
                # the value of an assignment is converted to the TYPE of the place
                # `xs[k] := m` of an Array that owns its instances'''),
('''                if: Walk\\state_slot_to_int\\place(state place) = 0
                    return: Walk\\state_rule_to_int\\refuse(state "the left side of an assignment is a place (E8;''','''                if: Printer\\arena_place\\field(arena place) = Printer\\field\\frame && place@ != 0 && Walk\\state_unknown_path_to_int\\named(state (cast: (@KernelLmx) place@)) != 0
                    return: Walk\\state_form_to_int\\note(state "a field found by name among the places of a group assignment" 0)
                if: Walk\\state_slot_to_int\\place(state place) = 0
                    return: Walk\\state_rule_to_int\\refuse(state "the left side of an assignment is a place (E8;'''),
('''        # THE TYPE THAT A PLACE STATES GOES THROUGH ARITHMETIC to every found value under it''','''        # `p\\n := value`, n found by name: the value into a local of its own TYPE, then `stored(step(X, "n", N, the kept find), "n", N, "T", @lm_putK, @lm_putK_as)`: 0 written, 1 refused, 2 no memory
        state_slot_indent_text_to_int_named:
            state :@WalkState
            pair :@@
            indent :size_t
            text :@LowerText
            return: int
            stored:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) pair@)
                value :@@ pair + 1U
                name :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage) + (length(holder) - 1U))
                search :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "slot_bytes_count_spelled_value_kept_to_int" "stored")
                if: search = 0 || name = 0
                    return: Walk\\state_form_to_int\\note(state "a step by name without the kernel's search" 0)
                kept_callee :@KernelLmx state\\callee
                kept_wanted :@KernelLmx state\\wanted
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 2
                typed :int Walk\\state_slot_out_to_int\\type(state value shown)
                given :@KernelLmx shown\\type
                state\\top := state\\top - 1U
                state\\callee := kept_callee
                state\\wanted := kept_wanted
                if: typed != 0
                    return: typed
                zero :int Walk\\state_slot_to_int\\written_zero(state value)
                pointer :int 0
                spelling :@KernelLmx 0
                if: given != 0 && Walk\\arena_type_to_int\\pointer(arena given) != 0 && Walk\\arena_type_to_int\\link(arena given) = 0
                    pointer := 1
                    aims :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena given)
                    if: aims != 0
                        spelling := Types\\arena_type_to_ref_lmx\\system_name(arena aims)
                else:
                    if: given != 0
                        spelling := Types\\arena_type_to_ref_lmx\\system_name(arena given)
                    if: spelling = 0 || Walk\\arena_type_to_int\\link(arena given) != 0
                        return: Walk\\state_form_to_int\\note(state "a value whose TYPE is not told goes to a field found by name: take it into a declared place first" 0)
                if: state\\heads = 0
                    state\\heads := LowerOut\\to_ref_text\\new()
                if: state\\heads = 0
                    return: 2
                state\\stated_serial := state\\stated_serial + 1U
                serial :size_t state\\stated_serial
                if: LowerOut\\text_word_to_int\\add(state\\heads "    lm_put") != 0 || LowerOut\\text_number_to_int\\write(state\\heads serial) != 0 || LowerOut\\text_word_to_int\\add(state\\heads " :") != 0
                    return: 2
                if: pointer != 0
                    if: LowerOut\\text_word_to_int\\add(state\\heads "@ 0\\n") != 0
                        return: 2
                else:
                    if: LowerOut\\text_lmx_to_int\\add(state\\heads spelling) != 0 || LowerOut\\text_word_to_int\\add(state\\heads " 0\\n") != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(state\\heads "    lm_put") != 0 || LowerOut\\text_number_to_int\\write(state\\heads serial) != 0 || LowerOut\\text_word_to_int\\add(state\\heads "_as :@ 0\\n") != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(state\\heads "    lm_put") != 0 || LowerOut\\text_number_to_int\\write(state\\heads serial) != 0 || LowerOut\\text_word_to_int\\add(state\\heads "_in :@ 0\\n") != 0
                    return: 2
                if: LowerOut\\text_count_to_int\\spaces(text indent) != 0 || LowerOut\\text_word_to_int\\add(text "lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " := ") != 0
                    return: 2
                if: pointer != 0 && LowerOut\\text_word_to_int\\add(text "(cast: (@) ") != 0
                    return: 2
                written :int Walk\\state_slot_indent_text_to_int\\expression(state value indent text)
                if: written != 0
                    return: written
                if: pointer != 0 && LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                if: LowerOut\\text_char_to_int\\put(text '\\n') != 0 || LowerOut\\text_count_to_int\\spaces(text indent) != 0
                    return: 2
                state\\callee := search
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := kept_callee
                begun :int Walk\\state_name_word_text_to_int_kept\\begun(state name "step" text)
                if: begun != 0
                    return: begun
                state\\stated_steps := length(holder) - 1U
                before :int Walk\\state_unknown_path_to_int\\written(state holder text)
                state\\stated_steps := 0U
                if: before != 0
                    return: before
                if: Walk\\state_name_word_text_to_int_kept\\ended(state name "step" text) != 0
                    return: 2
                find :size_t state\\stated_serial
                if: LowerOut\\text_word_to_int\\add(text ", \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\", ") != 0 || LowerOut\\text_number_to_int\\write(text length(name)) != 0 || LowerOut\\text_word_to_int\\add(text "U, \\"") != 0
                    return: 2
                if: zero != 0
                    if: LowerOut\\text_char_to_int\\put(text '0') != 0
                        return: 2
                else:
                    if: pointer != 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                        return: 2
                    if: spelling != 0 && LowerOut\\text_lmx_to_int\\add(text spelling) != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text "\\", (cast: (@) @lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "), @lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "_as, @lm_find") != 0
                    return: 2
                if: LowerOut\\text_number_to_int\\write(text find) != 0 || LowerOut\\text_word_to_int\\add(text "_in, @lm_put") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text "_in)\\n") != 0
                    return: 2
                return: 0
        ---
        # THE TYPE THAT A PLACE STATES GOES THROUGH ARITHMETIC to every found value under it'''))
print('store-name lies')
