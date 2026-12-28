# apply_slice.py KERNEL_FOLDER (WALK-NOTES-20261222.md, sections 66 and 71; TERNARY_AND_SLICES sections 3 and 8; over join228 with method-node): the bracket slice on the
# interpreter — read with start, stop and step, omitted ones and a negative step, the store into a slice with the copy before the write, SequenceStep as its failure — and
# the bounds of both roads clipped to the interval of the step's direction, never refused
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:100], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

edit("arrays.lm2", [
(r"""                from :longlong 0LL
                if: step < 0LL
                    from := have - 1LL
                if: flags % 2 != 0
                    from := start
                    if: from < 0LL
                        from := from + have
                    if: from < 0LL || from > have || (step < 0LL && from = have)
                        Platform\text\abort("lmx: a slice bound is outside the Array\n")
                return: (cast: (size_t) from)
""", r"""                # a bound below zero counts from the end and is then clipped to the interval of the step's direction, [0, N] or [-1, N - 1] (TERNARY_AND_SLICES section 8)
                least :longlong 0LL
                most :longlong have
                if: step < 0LL
                    least := 0LL - 1LL
                    most := have - 1LL
                from :longlong 0LL
                if: step < 0LL
                    from := have - 1LL
                if: flags % 2 != 0
                    from := start
                    if: from < 0LL
                        from := from + have
                    if: from < least
                        from := least
                    if: from > most
                        from := most
                return: (cast: (size_t) from)
"""),
(r"""                if: flags >= 2
                    to := stop
                    if: to < 0LL
                        to := to + have
                    if: to < 0LL || to > have
                        Platform\text\abort("lmx: a slice bound is outside the Array\n")
                selected :longlong 0LL
                if: step > 0LL && to > from
                    selected := (to - from + step - 1LL) / step
                if: step < 0LL && from > to
                    selected := (from - to - step - 1LL) / (0LL - step)
                return: (cast: (size_t) selected)
""", r"""                if: flags >= 2
                    least :longlong 0LL
                    most :longlong have
                    if: step < 0LL
                        least := 0LL - 1LL
                        most := have - 1LL
                    to := stop
                    if: to < 0LL
                        to := to + have
                    if: to < least
                        to := least
                    if: to > most
                        to := most
                selected :longlong 0LL
                if: step > 0LL && to > from
                    selected := 1LL + (to - from - 1LL) / step
                if: step < 0LL && from > to
                    if: step < 0LL - 9223372036854775807LL
                        selected := 1LL
                    else:
                        selected := 1LL + (from - to - 1LL) / (0LL - step)
                return: (cast: (size_t) selected)
"""),
(r"""                while: done < taken
                    Memory\destination_source_count\copy(into + done * width, of + (cast: (size_t) from) * width, width)
                    from := from + step
                    done := done + 1U
""", r"""                while: done < taken
                    Memory\destination_source_count\copy(into + done * width, of + (cast: (size_t) from) * width, width)
                    done := done + 1U
                    # no index past the last is made: with a huge step it would leave the range of the number
                    if: done < taken
                        from := from + step
"""),
])

GROUPS = r"""        # THE BRACKET SLICE `a[start:stop:step]` (TERNARY_AND_SLICES sections 3 and 8; WALK-NOTES-20261222.md, sections 66 and 71)
        state_slot_to_int_slice:
            state :@InterpreterState
            slot :@@
            return: int
            # whether the cell is a slice: the square of one name with a separator, `:` or `::`, among its cells
            written:
                arena :@KernelArena state\arena
                if: Interpreter\state_slot_to_int\subscript(state slot) = 0
                    return: 0
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: word = 0 || Printer\arena_name_word\equals(arena word "var[]") != 0
                    return: 0
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\atom
                        part :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: part != 0 && (Printer\arena_name_word\equals(arena part ":") != 0 || Printer\arena_name_word\equals(arena part "::") != 0)
                            return: 1
                    at := at + 1U
                return: 0
            # the value of a slice: a new Array of the selected elements, the elements' own TYPE and an extent left open, into state answer
            value:
                arena :@KernelArena state\arena
                source :@byte 0
                from :longlong 0LL
                count :size_t 0U
                step :longlong 1LL
                flow :int Interpreter\state_slot_source_from_count_step_to_int_slice\taken(state slot @source @from @count @step)
                if: flow != Interpreter\flows\next
                    return: flow
                kind :@KernelLmx Records\value\type_of(source)
                element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state kind)
                if: Arrays\arena_description_to_int\owns(arena kind) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a slice of an Array that owns its instances is not interpreted yet")
                open_type :@KernelLmx Builder\arena_element_count_to_ref_lmx\array(arena element 1U 0)
                if: open_type = 0
                    return: Interpreter\flows\memory
                made :@KernelLmx Arrays\arena_description_parent_count_source\create(arena open_type 0 count 0)
                if: made = 0
                    return: Interpreter\flows\memory
                if: count = 0U && Arrays\arena_array_to_int\written_empty(arena made) != 0
                    return: Interpreter\flows\memory
                width :size_t Types\item\bytes(Arrays\arena_description\stored(arena kind))
                into :@byte (cast: (@byte) made\storage)
                of :@byte (cast: (@byte) ((cast: (@KernelLmx) source))\storage)
                at :longlong from
                k :size_t 0U
                while: k < count
                    Memory\destination_source_count\copy(into + k * width, of + (cast: (size_t) at) * width, width)
                    k := k + 1U
                    if: k < count
                        at := at + step
                return: Interpreter\state_value_object_to_int\handed(state state\answer (cast: (@byte) made))
        ---
        state_slot_source_from_count_step_to_int_slice:
            state :@InterpreterState
            slot :@@
            source :@@byte
            from :@longlong
            count :@size_t
            step :@longlong
            return: int
            # the Array the slice at slot selects of and which elements: start, stop and step are each obtained once, the Array read after them; a step of zero is the
            # failure SequenceStep (section 3; its absence is not zero)
            taken:
                arena :@KernelArena state\arena
                label :@KernelLmx Names\arena_slot\lookup(arena slot)
                named :@KernelLmx Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                if: named = 0
                    return: Interpreter\flows\memory
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\storage)
                bound_start :longlong 0LL
                bound_stop :longlong 0LL
                bound_step :longlong 1LL
                flags :int 0
                part_of :int 0
                at :size_t 0U
                while: at < length(holder)
                    field :int Printer\arena_place\field(arena cells + at)
                    if: field != Printer\field\comment && field != Printer\field\string_mark
                        part :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                        if: field = Printer\field\atom && part != 0 && Printer\arena_name_word\equals(arena part ":") != 0
                            part_of := part_of + 1
                        else:
                            if: field = Printer\field\atom && part != 0 && Printer\arena_name_word\equals(arena part "::") != 0
                                part_of := part_of + 2
                            else:
                                if: part_of > 2
                                    return: Interpreter\state_rule_to_int\refuse(state "a slice has three bounds at most")
                                flow :int Interpreter\state_slot_to_int\computed(state cells + at)
                                if: flow != Interpreter\flows\next
                                    return: flow
                                answer :@StaticValue state\answer
                                if: answer\state = Static\states\none || answer\floating != 0 || Interpreter\state_type_to_int\pointered(state answer\type) != 0
                                    return: Interpreter\state_rule_to_int\refuse(state "a slice bound that is no integer is not interpreted yet")
                                magnitude :ulonglong answer\magnitude
                                if: magnitude > 9223372036854775807ULL
                                    magnitude := 9223372036854775807ULL
                                said :longlong (cast: (longlong) magnitude)
                                if: answer\negative != 0
                                    said := 0LL - said
                                if: part_of = 0
                                    bound_start := said
                                    flags := flags + 1
                                if: part_of = 1
                                    bound_stop := said
                                    flags := flags + 2
                                if: part_of = 2
                                    bound_step := said
                    at := at + 1U
                if: bound_step = 0LL
                    failed :@KernelLmx Names\arena_bytes_count\intern(arena "SequenceStep" 12U)
                    if: failed = 0
                        return: Interpreter\flows\memory
                    state\skip_to := 0
                    Memory\address\free(state\payload)
                    state\payload := 0
                    state\payload_count := 0U
                    state\thrown := failed
                    state\failure_rule := "lmx: a slice step of zero"
                    return: Interpreter\flows\thrown
                found :@@ Interpreter\state_name_to_ref_ref\visible(state named)
                if: found = 0 || found@ = 0 || Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) found@))) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a slice of what is no Array is not interpreted yet")
                record :@KernelLmx (cast: (@KernelLmx) found@)
                source@ := (cast: (@byte) record)
                from@ := (cast: (longlong) Arrays\slice_source_flags_bounds_to_size_t\first(record flags bound_start bound_stop bound_step))
                count@ := Arrays\slice_source_flags_bounds_to_size_t\count(record flags bound_start bound_stop bound_step)
                step@ := bound_step
                return: Interpreter\flows\next
        ---
        state_target_value_broadcast_to_int_slice:
            state :@InterpreterState
            target :@@
            value :@@
            broadcast :int
            return: int
            # `a[start:stop:step] := value` and `.: value` (section 4): the places selected and every value wanted are had before the first write, so a source that overlaps the
            # places is read as it was. An Array of as many elements is written element by element, a scalar fills; `.:` repeats an Array of one element
            stored:
                arena :@KernelArena state\arena
                source :@byte 0
                from :longlong 0LL
                count :size_t 0U
                step :longlong 1LL
                flow :int Interpreter\state_slot_source_from_count_step_to_int_slice\taken(state target @source @from @count @step)
                if: flow != Interpreter\flows\next
                    return: flow
                record :@KernelLmx (cast: (@KernelLmx) source)
                kind :@KernelLmx Records\value\type_of(source)
                element :@KernelLmx Interpreter\state_type_to_ref_lmx\element(state kind)
                if: Arrays\arena_description_to_int\owns(arena kind) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "a store into a slice of an Array that owns its instances is not interpreted yet")
                width :size_t Types\item\bytes(Arrays\arena_description\stored(arena kind))
                base :@byte (cast: (@byte) record\storage)
                given :@byte Interpreter\state_slot_to_ref_byte\arrayed(state value)
                if: given = 0
                    flow := Interpreter\state_slot_to_int\computed(state value)
                    if: flow != Interpreter\flows\next
                        return: flow
                    if: state\answer\state = Static\states\none
                        return: Interpreter\state_rule_to_int\refuse(state "a call that gives no value is used as a value")
                    if: Interpreter\state_type_to_ref_lmx\element(state state\answer\type) != 0
                        given := (cast: (@byte) (cast: (uintptr_t) state\answer\magnitude))
                at :longlong from
                k :size_t 0U
                if: given != 0
                    others :@KernelLmx (cast: (@KernelLmx) given)
                    if: Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(given)) != element
                        return: Interpreter\state_rule_to_int\refuse(state "an assignment between Arrays of different TYPEs is not interpreted yet")
                    if: length(others) != count && (broadcast = 0 || length(others) != 1U)
                        return: Interpreter\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                    held :@byte (cast: (@byte) Memory\count_size\allocate(count * width + 1U 1U))
                    if: held = 0
                        return: Interpreter\flows\memory
                    of :@byte (cast: (@byte) others\storage)
                    while: k < count
                        one :size_t k
                        if: length(others) = 1U
                            one := 0U
                        Memory\destination_source_count\copy(held + k * width, of + one * width, width)
                        k := k + 1U
                    k := 0U
                    while: k < count
                        Memory\destination_source_count\copy(base + (cast: (size_t) at) * width, held + k * width, width)
                        k := k + 1U
                        if: k < count
                            at := at + step
                    Memory\address\free(held)
                    return: Interpreter\flows\next
                filling :@StaticValue (cast: (@StaticValue) Memory\count_size\allocate(2U sizeof(StaticValue)))
                if: filling = 0
                    return: Interpreter\flows\memory
                Memory\destination_source_count\copy((cast: (@byte) filling) (cast: (@byte) state\answer) sizeof(StaticValue))
                while: k < count && flow = Interpreter\flows\next
                    Memory\destination_source_count\copy((cast: (@byte) (filling + 1)) (cast: (@byte) filling) sizeof(StaticValue))
                    flow := Interpreter\state_type_record_value_to_int\stored(state element base + (cast: (size_t) at) * width (filling + 1))
                    k := k + 1U
                    if: k < count
                        at := at + step
                Memory\address\free(filling)
                return: flow
        ---
"""
edit("interpreter.lm2", [
# a slice as a value
(r"""                if: subscript() != 0
                    reached :int element()
""", r"""                if: Interpreter\state_slot_to_int_slice\written(state slot) != 0
                    return: Interpreter\state_slot_to_int_slice\value(state slot)
                if: subscript() != 0
                    reached :int element()
"""),
# `.:` into a slice
(r"""                    size :size_t length(word)
                    if: size > 1U && ((cast: (@char) word\storage))[size - 1U] = '=' && Printer\arena_name_word\equals(arena word "!=") = 0""",
 r"""                    if: Printer\arena_name_word\equals(arena word ".:") != 0
                        spread :@KernelLmx (cast: (@KernelLmx) slot@)
                        if: length(spread) = 2U && Interpreter\state_slot_to_int_slice\written(state (cast: (@@) spread\storage)) != 0
                            return: Interpreter\state_target_value_broadcast_to_int_slice\stored(state (cast: (@@) spread\storage) (cast: (@@) spread\storage) + 1U 1)
                    size :size_t length(word)
                    if: size > 1U && ((cast: (@char) word\storage))[size - 1U] = '=' && Printer\arena_name_word\equals(arena word "!=") = 0"""),
# `:=` into a slice
(r"""                if: Printer\arena_place\field(arena cells) = Printer\field\group && Printer\arena_name_word\equals(arena word ":=") != 0
                    return: grouped()
""", r"""                if: Printer\arena_name_word\equals(arena word ":=") != 0 && Interpreter\state_slot_to_int_slice\written(state cells) != 0
                    return: Interpreter\state_target_value_broadcast_to_int_slice\stored(state cells cells + 1U 0)
                if: Printer\arena_place\field(arena cells) = Printer\field\group && Printer\arena_name_word\equals(arena word ":=") != 0
                    return: grouped()
"""),
# the groups, before the method that reads a value into a place
(r"""        state_destination_source_to_int:
            state :@InterpreterState
            destination :@byte
            source :@byte
""", GROUPS + r"""        state_destination_source_to_int:
            state :@InterpreterState
            destination :@byte
            source :@byte
"""),
])
print("ok the slice on the interpreter, bounds clipped on both roads")
