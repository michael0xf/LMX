# apply.py KERNELFOLDER: the address of the elements of an Array is read once before a loop that cannot move them (DESIGN.md; over ../pointer-index). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            array_serial :size_t
""",r"""            array_serial :size_t
            # the loop whose Arrays have the addresses of their elements in locals (lm_base1 ...), those Arrays by their names, and the numbers of the locals: one loop at a time, the outermost
            still_slot :@@, still_names :@@
            still_count :size_t, still_room :size_t, still_from :size_t, still_serial :size_t
""")])
edit('walk.lm2',[(r"""                Memory\address\free(state\call_from)
""",r"""                Memory\address\free(state\call_from)
                Memory\address\free((cast: (@) state\still_names))
"""),
(r"""        state_slot_indent_text_to_int:
""",r"""        # THE ADDRESS OF THE ELEMENTS IS READ ONCE BEFORE A LOOP (dev/k3-work/texts/storage-once/DESIGN.md). `a[i]` reads `a\storage` at every turn, and a compiler of C cannot take that read out of the loop: a store
        # of a byte, or the call that looks at `running`, might have changed it. Where nothing in the loop can move the elements, the outermost such loop is given a local with their address, `lm_base1`
        state_slot_indent_text_to_int_still:
            state :@WalkState
            slot :@@
            indent :size_t
            text :@LowerText
            return: int
            # 1 where nothing that stands at slot can move the elements of an Array, or give a name another Array: no call, no store of a whole Array, none through a pointer or a path. What is not known is no rest
            rests:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field = Printer\field\atom || field = Printer\field\literal || field = Printer\field\comment || field = Printer\field\string_mark
                    return: 1
                if: field = Printer\field\record
                    kept_type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                    return: (cast: (int) (kept_type != 0 && Walk\arena_type_to_int\array(arena kept_type) = 0 && Walk\arena_type_to_int\structure(arena kept_type) = 0))
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\square && field != Printer\field\declaration
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0 || Records\value\type_of((cast: (@byte) holder)) != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                if: field = Printer\field\declaration
                    # `m :size_t p * p`: the words of the TYPE, then the value; a local Array or a Structure made in the loop is no rest
                    declared_type :@KernelLmx Walk\state_cell_type_to_ref_lmx_still\of(state slot)
                    if: declared_type = 0 || Walk\arena_type_to_int\array(arena declared_type) != 0 || Walk\arena_type_to_int\structure(arena declared_type) != 0
                        return: 0
                if: field = Printer\field\frame
                    name :@KernelLmx Names\arena_slot\lookup(arena slot)
                    if: name = 0 || Printer\arena_name\composite(arena name) != 0 || length(name) = 0U
                        return: 0
                    index :int (cast: (int) (length(name) > 1U && (cast: (@char) name\storage)[length(name) - 1U] = '['))
                    if: index = 0 && Walk\lmx_text_to_int\among(name "while if elif else cast sizeof length \\ + - * / % = != < > <= >= && || ! & | ^ ~ << >> := += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") = 0
                        return: 0
                    if: index = 0 && length(holder) != 0U && Walk\lmx_text_to_int\among(name ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") != 0
                        # the place that is written: a name that holds no Array, or an element
                        target :int Printer\arena_place\field(arena cells)
                        target_name :@KernelLmx Names\arena_slot\lookup(arena cells)
                        if: target_name = 0
                            return: 0
                        if: target = Printer\field\atom
                            kept_wanted :@KernelLmx state\wanted
                            kept_found :@KernelLmx state\found
                            state\wanted := target_name
                            state\found := 0
                            whole :int (cast: (int) (Walk\state_to_int\find(state) = 1 && (state\found = 0 || Walk\arena_type_to_int\array(arena state\found) != 0)))
                            state\wanted := kept_wanted
                            state\found := kept_found
                            if: whole != 0
                                return: 0
                        else:
                            if: (target != Printer\field\frame && target != Printer\field\square) || Printer\arena_name\composite(arena target_name) != 0 || length(target_name) < 2U || (cast: (@char) target_name\storage)[length(target_name) - 1U] != '['
                                return: 0
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\state_slot_indent_text_to_int_still\rests(state cells + at 0U 0) = 0
                        return: 0
                    at := at + 1U
                return: 1
            # each Array that is indexed at slot gets its local, once, written at indent. 0; the note of a refusal; 2 where memory is short
            gathered:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field != Printer\field\frame && field != Printer\field\group && field != Printer\field\square && field != Printer\field\declaration
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: name != 0 && Printer\arena_name\composite(arena name) = 0 && length(name) > 1U && (cast: (@char) name\storage)[length(name) - 1U] = '['
                    base :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) name\storage) length(name) - 1U)
                    if: base = 0
                        return: 2
                    if: Walk\state_name_to_size_t_still\number(state base) = 0U
                        kept_wanted :@KernelLmx state\wanted
                        kept_found :@KernelLmx state\found
                        state\wanted := base
                        state\found := 0
                        type :@KernelLmx 0
                        if: Walk\state_to_int\find(state) = 1
                            type := state\found
                        state\wanted := kept_wanted
                        state\found := kept_found
                        if: type != 0 && Walk\arena_type_to_int\array(arena type) != 0
                            element :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) type\storage)\target)@)
                            # an Array of Structures is read by the slots of its instances, elsewhere
                            if: element != 0 && Walk\arena_type_to_int\structure(arena element) = 0 && Walk\state_model_to_ref_lmx\of_type(state element 0) = 0
                                written :int Walk\state_name_type_indent_text_to_int_still\local(state base element indent text)
                                if: written != 0
                                    return: written
                cells :@@ (cast: (@@) holder\storage)
                at :size_t 0U
                while: at < length(holder)
                    under :int Walk\state_slot_indent_text_to_int_still\gathered(state cells + at indent text)
                    if: under != 0
                        return: under
                    at := at + 1U
                return: 0
            # before the loop at slot: 0, the note, or 2 where memory is short. A loop inside one that has its locals takes them; a loop that is written a second time begins anew
            opened:
                if: state\still_slot != 0 && state\still_slot != slot
                    return: 0
                state\still_slot := 0
                state\still_count := 0U
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) body\storage)
                at :size_t 0U
                while: at < length(body)
                    if: Walk\state_slot_indent_text_to_int_still\rests(state cells + at 0U 0) = 0
                        return: 0
                    at := at + 1U
                state\still_slot := slot
                return: Walk\state_slot_indent_text_to_int_still\gathered(state slot indent text)
            closed:
                if: state\still_slot = slot
                    state\still_slot := 0
                    state\still_count := 0U
                return: 0
        ---
        state_cell_type_to_ref_lmx_still:
            state :@WalkState
            cell :@@
            return: @KernelLmx
            # the TYPE of the local that a declaration in the loop makes, by its name; 0 where it is not known
            of:
                name :@KernelLmx Names\arena_slot\lookup(state\arena cell)
                if: name = 0
                    return: 0
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                state\wanted := name
                state\found := 0
                type :@KernelLmx 0
                if: Walk\state_to_int\find(state) = 1
                    type := state\found
                state\wanted := kept_wanted
                state\found := kept_found
                return: type
        ---
        state_name_to_size_t_still:
            state :@WalkState
            name :@KernelLmx
            return: size_t
            # the number of the local that holds the address of the elements of the Array `name`; 0 where it has none
            number:
                at :size_t 0U
                while: at < state\still_count
                    if: state\still_names[at] = (cast: (@) name)
                        return: state\still_from + at + 1U
                    at := at + 1U
                return: 0U
        ---
        state_name_type_indent_text_to_int_still:
            state :@WalkState
            name :@KernelLmx
            element :@KernelLmx
            indent :size_t
            text :@LowerText
            return: int
            # `lm_base1 :@int 0`, then `if: a != 0` and the address: a loop that makes no turn may stand over a null pointer
            local:
                spelled_text :@LowerText LowerOut\to_ref_text\new()
                if: spelled_text = 0
                    return: 2
                spelled :int Walk\state_name_type_text_to_int_still\pointer_type(state name element spelled_text)
                if: spelled != 0
                    LowerOut\text_to_int\release(spelled_text)
                    # a TYPE that the text cannot spell keeps its reads as they were
                    if: spelled = 1
                        return: 2
                    return: 0
                if: state\still_count = state\still_room
                    wide :size_t state\still_room * 2U + 8U
                    grown :@ Walk\address_size_to_ref\wider((cast: (@) state\still_names) state\still_room * sizeof(size_t) wide * sizeof(size_t))
                    if: grown = 0
                        LowerOut\text_to_int\release(spelled_text)
                        return: 2
                    state\still_names := (cast: (@@) grown)
                    state\still_room := wide
                if: state\still_count = 0U
                    state\still_from := state\still_serial
                state\still_serial := state\still_serial + 1U
                serial :size_t state\still_serial
                short :int (cast: (int) (LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_base") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :") != 0 || LowerOut\text_bytes_count_to_int\add(text spelled_text\bytes spelled_text\used) != 0 || LowerOut\text_word_to_int\add(text " 0\n") != 0))
                if: short = 0
                    short := (cast: (int) (LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "if: ") != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text " != 0\n") != 0))
                if: short = 0
                    short := (cast: (int) (LowerOut\text_count_to_int\spaces(text indent + 4U) != 0 || LowerOut\text_word_to_int\add(text "lm_base") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " := ((cast: (") != 0 || LowerOut\text_bytes_count_to_int\add(text spelled_text\bytes spelled_text\used) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\\storage))\n") != 0))
                LowerOut\text_to_int\release(spelled_text)
                if: short != 0
                    return: 2
                state\still_names[state\still_count] := (cast: (@) name)
                state\still_count := state\still_count + 1U
                return: 0
        ---
        state_name_type_text_to_int_still:
            state :@WalkState
            name :@KernelLmx
            element :@KernelLmx
            text :@LowerText
            return: int
            # the TYPE of the address of an element: a pointer to an Array is that Array's record in C, one level. 0; what the speller answered; 1 where memory is short
            pointer_type:
                if: Walk\state_array_pointer_to_int\is(state element) != 0
                    return: LowerOut\text_word_to_int\add(text "@@KernelLmx")
                pointer :@KernelLmx Builder\arena_type_count\pointers(state\arena element 1U 0)
                if: pointer = 0
                    return: 1
                return: Walk\state_model_text_to_int\spelled(state pointer text)
            # the address of the elements of the Array `name`: its local where a loop gave it one, else the read of its storage. 0; what the speller of the TYPE answered; 1 where memory is short
            address:
                number :size_t Walk\state_name_to_size_t_still\number(state name)
                if: number != 0U
                    return: (cast: (int) (LowerOut\text_word_to_int\add(text "lm_base") != 0 || LowerOut\text_number_to_int\write(text number) != 0))
                if: LowerOut\text_word_to_int\add(text "((cast: (") != 0
                    return: 1
                spelled :int pointer_type()
                if: spelled != 0
                    return: spelled
                return: (cast: (int) (LowerOut\text_word_to_int\add(text ") ") != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\\storage))") != 0))
        ---
        state_slot_indent_text_to_int:
"""),
(r"""                    held_pointer :@KernelLmx Builder\arena_type_count\pointers(arena held_element 1U 0)
                    if: held_pointer = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text "((cast: (") != 0
                        return: 2
                    held_spelled :int 0
                    if: Walk\state_array_pointer_to_int\is(state held_element) != 0
                        # a pointer to an Array is that Array's record in C: one level
                        held_spelled := LowerOut\text_word_to_int\add(text "@@KernelLmx")
                    else:
                        held_spelled := Walk\state_model_text_to_int\spelled(state held_pointer text)
                    if: held_spelled = 1
                        return: 2
                    if: held_spelled != 0
                        return: Walk\state_form_to_int\note(state "an Array whose element TYPE the text route cannot spell" 0)
                    if: LowerOut\text_word_to_int\add(text ") ") != 0 || LowerOut\text_name_to_int\add(text base) != 0 || LowerOut\text_word_to_int\add(text "\\storage))") != 0
                        return: 2
""",r"""                    held_spelled :int Walk\state_name_type_text_to_int_still\address(state base held_element text)
                    if: held_spelled = 1
                        return: 2
                    if: held_spelled != 0
                        return: Walk\state_form_to_int\note(state "an Array whose element TYPE the text route cannot spell" 0)
"""),
(r"""                pointer :@KernelLmx Builder\arena_type_count\pointers(arena element 1U 0)
                if: pointer = 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (") != 0
                    return: 2
                pointer_spelled :int 0
                if: Walk\state_array_pointer_to_int\is(state element) != 0
                    pointer_spelled := LowerOut\text_word_to_int\add(text "@@KernelLmx")
                else:
                    pointer_spelled := Walk\state_model_text_to_int\spelled(state pointer text)
                if: pointer_spelled != 0 || LowerOut\text_word_to_int\add(text ") ") != 0 || LowerOut\text_name_to_int\add(text base) != 0 || LowerOut\text_word_to_int\add(text "\\storage))[(") != 0
""",r"""                if: Walk\state_name_type_text_to_int_still\address(state base element text) != 0 || LowerOut\text_word_to_int\add(text "[(") != 0
"""),
(r"""                    whole_pointer :@KernelLmx Builder\arena_type_count\pointers(arena whole_element 1U 0)
                    if: whole_pointer = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text "((cast: (") != 0 || Walk\state_model_text_to_int\spelled(state whole_pointer text) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0 || LowerOut\text_name_to_int\add(text deep_base) != 0 || LowerOut\text_word_to_int\add(text "\\storage))[") != 0
""",r"""                    if: Walk\state_name_type_text_to_int_still\address(state deep_base whole_element text) != 0 || LowerOut\text_word_to_int\add(text "[") != 0
"""),
(r"""                    LowerOut\text_count_to_int\spaces(text indent)
                    LowerOut\text_lmx_to_int\add(text name)
                    LowerOut\text_word_to_int\add(text ": ")
                    state\list := body
                    state\index := 0U
                    condition :int Walk\state_slot_indent_text_to_int\expression(state inner indent text)
""",r"""                    if: said = Builder\cells\word_while
                        still_opened :int Walk\state_slot_indent_text_to_int_still\opened(state slot indent text)
                        if: still_opened != 0
                            return: still_opened
                    LowerOut\text_count_to_int\spaces(text indent)
                    LowerOut\text_lmx_to_int\add(text name)
                    LowerOut\text_word_to_int\add(text ": ")
                    state\list := body
                    state\index := 0U
                    condition :int Walk\state_slot_indent_text_to_int\expression(state inner indent text)
"""),
(r"""                        outcome :int Walk\state_slot_indent_text_to_int_piece\statement(state inner + at indent + 4U text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
                    if: said = Builder\cells\word_while
                        return: Walk\state_region_from_indent_text_to_int_label\ended(state body 1U indent + 4U text)
                    return: 0
""",r"""                        outcome :int Walk\state_slot_indent_text_to_int_piece\statement(state inner + at indent + 4U text)
                        if: outcome != 0
                            return: outcome
                        at := at + 1U
                    if: said = Builder\cells\word_while
                        Walk\state_slot_indent_text_to_int_still\closed(state slot 0U 0)
                        return: Walk\state_region_from_indent_text_to_int_label\ended(state body 1U indent + 4U text)
                    return: 0
""")])
