# apply.py KERNELFOLDER: a step by name keeps its find in the frame (../bare-value/DESIGN.md, slice D; over ../bare-operand). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('names.lm2',[(r"""        arena_structure_bytes_count:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            return: @@
""",r"""        # A KEPT FIND (LMX_semantics 9.1.4; the conditions: the page of fable_pc on compiled code and the graph, «A kept find»). A place of a step by name in the code of a method keeps, in its frame,
        # the Structure it last found in, the NUMBER of the field there and the field's record. It is used again only where the Structure is the same, the number stands in it and the cell of the
        # number still holds that record; the storage may move, so no address of a cell is kept. Else the search is made anew. No arena is asked on the short way
        structure_bytes_count_kept_to_ref_ref:
            structure :@KernelLmx
            bytes :@char
            count :size_t
            kept_in :@@
            kept_at :@size_t
            kept_of :@@
            return: @@
            # the slot by the kept find, or 0
            again:
                if: structure = 0 || kept_in@ != (cast: (@) structure) || kept_at@ >= length(structure)
                    return: 0
                slot :@@ (cast: (@@) structure\storage) + kept_at@
                if: slot@ != kept_of@
                    return: 0
                return: slot
            step:
                slot :@@ again()
                if: slot != 0
                    return: slot
                slot := Names\arena_structure_bytes_count\step(Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current()) structure bytes count)
                kept_in@ := (cast: (@) structure)
                kept_at@ := (cast: (size_t) (slot - (cast: (@@) structure\storage)))
                kept_of@ := slot@
                return: slot
            # as `held` below: a record that was a Structure when it was kept is one
            held:
                slot :@@ again()
                if: slot != 0
                    return: slot
                slot := Names\arena_structure_bytes_count\held(Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current()) structure bytes count)
                kept_in@ := (cast: (@) structure)
                kept_at@ := (cast: (size_t) (slot - (cast: (@@) structure\storage)))
                kept_of@ := slot@
                return: slot
        ---
        arena_structure_bytes_count:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            return: @@
"""),
(r"""        arena_structure_bytes_count_spelled_place_to_ref:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            spelled :@char
            place :@
            return: @
            valued:
                slot_of :@@ Names\arena_structure_bytes_count\step(arena structure bytes count)
                into :@KernelLmx Types\arena_spelled_description\get(arena spelled)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                if: from != 0 && from = into
                    return: slot_of@
                # the table of the arena that runs decides, and nothing beside it
                routed :int 0
                if: from != 0 && into != 0
                    routed := ConversionTable\admits\allowed(arena from into)
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the conversion table has no route from the TYPE of the field to the TYPE of its place: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
            # the same beside a typed operand of an operation: only a route that widens without loss, for the interpreter would compute in the common TYPE of the two
            valued_beside:
                slot_of :@@ Names\arena_structure_bytes_count\step(arena structure bytes count)
                into :@KernelLmx Types\arena_spelled_description\get(arena spelled)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                if: from != 0 && from = into
                    return: slot_of@
                routed :int 0
                if: from != 0 && into != 0 && ConversionTable\admits\allowed(arena from into) != 0
                    kind :int ConversionTable\arithmetic_kind\of(arena from into)
                    # an integer fits a floating TYPE without loss where that TYPE is double or wider and the integer has 32 bits or fewer
                    # and an unsigned integer fits a signed one of more bytes: every value of it is there
                    if: kind = 0 || kind = 1 || (kind = 3 && ConversionTable\arithmetic_sign\of(arena from) = 2 && Types\item\bytes(from) < Types\item\bytes(into)) || (kind = 4 && Types\item\bytes(into) >= sizeof(double) && Types\item\bytes(from) <= 4U)
                        routed := 1
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the TYPE of the field does not widen without loss to the TYPE of the operand beside it: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
""",r"""        # `slot_of` is the slot that the find before it gave; `kept_type` keeps the TYPE of the field where it is the stated one: then the read is a load and one comparison
        slot_bytes_count_spelled_place_kept_to_ref:
            slot_of :@@
            bytes :@char
            count :size_t
            spelled :@char
            place :@
            kept_type :@@
            return: @
            valued:
                if: kept_type@ != 0 && slot_of@ != 0 && (cast: (@) Records\value\type_of((cast: (@byte) slot_of@))) = kept_type@
                    return: slot_of@
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                into :@KernelLmx Types\arena_spelled_description\get(arena spelled)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                if: from != 0 && from = into
                    kept_type@ := (cast: (@) from)
                    return: slot_of@
                # the table of the arena that runs decides, and nothing beside it
                routed :int 0
                if: from != 0 && into != 0
                    routed := ConversionTable\admits\allowed(arena from into)
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the conversion table has no route from the TYPE of the field to the TYPE of its place: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
            # the same beside a typed operand of an operation: only a route that widens without loss, for the interpreter would compute in the common TYPE of the two
            valued_beside:
                if: kept_type@ != 0 && slot_of@ != 0 && (cast: (@) Records\value\type_of((cast: (@byte) slot_of@))) = kept_type@
                    return: slot_of@
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                into :@KernelLmx Types\arena_spelled_description\get(arena spelled)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                if: from != 0 && from = into
                    kept_type@ := (cast: (@) from)
                    return: slot_of@
                routed :int 0
                if: from != 0 && into != 0 && ConversionTable\admits\allowed(arena from into) != 0
                    kind :int ConversionTable\arithmetic_kind\of(arena from into)
                    # an integer fits a floating TYPE without loss where that TYPE is double or wider and the integer has 32 bits or fewer
                    # and an unsigned integer fits a signed one of more bytes: every value of it is there
                    if: kind = 0 || kind = 1 || (kind = 3 && ConversionTable\arithmetic_sign\of(arena from) = 2 && Types\item\bytes(from) < Types\item\bytes(into)) || (kind = 4 && Types\item\bytes(into) >= sizeof(double) && Types\item\bytes(from) <= 4U)
                        routed := 1
                if: routed != 0
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ into place) = 0
                        return: place
                c.fputs("the TYPE of the field does not widen without loss to the TYPE of the operand beside it: " c.stderr)
                c.fwrite(bytes 1U count c.stderr)
                c.fputs(", from " c.stderr)
                from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                if: from_name != 0
                    c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                else:
                    c.fputs("a TYPE of the program" c.stderr)
                c.fputs(" to " c.stderr)
                c.fputs(spelled c.stderr)
                Platform\text\abort("\n")
                return: 0
"""),
(r"""        arena_structure_bytes_count_sign_literal_to_int:
            arena :@KernelArena
            structure :@KernelLmx
            bytes :@char
            count :size_t
            sign :int
            whole :longlong
            real :ldouble
            written_real :int
            return: int
            compared:
                slot_of :@@ Names\arena_structure_bytes_count\step(arena structure bytes count)
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                class :int -1
                if: from != 0
                    class := ConversionTable\arithmetic_class\of(arena from)
                less :int 0
                same :int 0
                known :int 0
                if: class = 2
                    wide :@KernelLmx Types\arena_spelled_description\get(arena "ldouble")
                    held :ldouble (cast: (ldouble) 0)
                    given :ldouble real
                    cell :ldouble (cast: (ldouble) 0)
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ wide (cast: (@) @held)) = 0 && Names\arena_from_value_into_place\converted(arena wide (cast: (@) @given) from (cast: (@) @cell)) = 0 && Names\arena_from_value_into_place\converted(arena from (cast: (@) @cell) wide (cast: (@) @given)) = 0
                        less := (cast: (int) (held < given))
                        same := (cast: (int) (held = given))
                        known := 1
                if: (class = 0 || class = 1) && written_real = 0
                    long_type :@KernelLmx Types\arena_spelled_description\get(arena "longlong")
                    held_whole :longlong 0LL
                    given_whole :longlong whole
                    cell_whole :longlong 0LL
                    if: class = 1 && Names\arena_from_value_into_place\converted(arena long_type (cast: (@) @given_whole) from (cast: (@) @cell_whole)) = 0
                        Names\arena_from_value_into_place\converted(arena from (cast: (@) @cell_whole) long_type (cast: (@) @given_whole))
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ long_type (cast: (@) @held_whole)) = 0
                        less := (cast: (int) (held_whole < given_whole))
                        if: ConversionTable\arithmetic_sign\of(arena from) = 2
                            less := (cast: (int) ((cast: (ulonglong) held_whole) < (cast: (ulonglong) given_whole)))
                        same := (cast: (int) (held_whole = given_whole))
                        known := 1
                # an address beside nil: that of a Structure, or the one a pointer holds
                if: class < 0 && from != 0 && written_real = 0 && whole = 0LL && sign < 2
                    if: from = Types\arena_to_ref_lmx\structure(arena)
                        known := 1
                    else:
                        pointed :@KernelLmx Types\arena_to_ref_lmx\pointer(arena)
                        if: from = pointed || (cast: (@KernelLmx) ((cast: (@KernelTypeFields) from\storage)\family)) = pointed
                            same := (cast: (int) ((cast: (@@) slot_of@)@ = 0))
                            known := 1
                if: known = 0
                    c.fputs("the literal does not take the TYPE of the field beside it: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                    if: from_name != 0
                        c.fputs(", of the TYPE " c.stderr)
                        c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                    Platform\text\abort("\n")
                if: sign = 0
                    return: same
                if: sign = 1
                    return: (cast: (int) (same = 0))
                if: sign = 2
                    return: less
                if: sign = 3
                    return: (cast: (int) (less = 0 && same = 0))
                if: sign = 4
                    return: (cast: (int) (less != 0 || same != 0))
                return: (cast: (int) (less = 0))
""",r"""        slot_bytes_count_sign_literal_to_int:
            slot_of :@@
            bytes :@char
            count :size_t
            sign :int
            whole :longlong
            real :ldouble
            written_real :int
            return: int
            compared:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                from :@KernelLmx 0
                if: slot_of@ != 0
                    from := Records\value\type_of((cast: (@byte) slot_of@))
                class :int -1
                if: from != 0
                    class := ConversionTable\arithmetic_class\of(arena from)
                less :int 0
                same :int 0
                known :int 0
                if: class = 2
                    wide :@KernelLmx Types\arena_spelled_description\get(arena "ldouble")
                    held :ldouble (cast: (ldouble) 0)
                    given :ldouble real
                    cell :ldouble (cast: (ldouble) 0)
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ wide (cast: (@) @held)) = 0 && Names\arena_from_value_into_place\converted(arena wide (cast: (@) @given) from (cast: (@) @cell)) = 0 && Names\arena_from_value_into_place\converted(arena from (cast: (@) @cell) wide (cast: (@) @given)) = 0
                        less := (cast: (int) (held < given))
                        same := (cast: (int) (held = given))
                        known := 1
                if: (class = 0 || class = 1) && written_real = 0
                    long_type :@KernelLmx Types\arena_spelled_description\get(arena "longlong")
                    held_whole :longlong 0LL
                    given_whole :longlong whole
                    cell_whole :longlong 0LL
                    if: class = 1 && Names\arena_from_value_into_place\converted(arena long_type (cast: (@) @given_whole) from (cast: (@) @cell_whole)) = 0
                        Names\arena_from_value_into_place\converted(arena from (cast: (@) @cell_whole) long_type (cast: (@) @given_whole))
                    if: Names\arena_from_value_into_place\converted(arena from slot_of@ long_type (cast: (@) @held_whole)) = 0
                        less := (cast: (int) (held_whole < given_whole))
                        if: ConversionTable\arithmetic_sign\of(arena from) = 2
                            less := (cast: (int) ((cast: (ulonglong) held_whole) < (cast: (ulonglong) given_whole)))
                        same := (cast: (int) (held_whole = given_whole))
                        known := 1
                # an address beside nil: that of a Structure, or the one a pointer holds
                if: class < 0 && from != 0 && written_real = 0 && whole = 0LL && sign < 2
                    if: from = Types\arena_to_ref_lmx\structure(arena)
                        known := 1
                    else:
                        pointed :@KernelLmx Types\arena_to_ref_lmx\pointer(arena)
                        if: from = pointed || (cast: (@KernelLmx) ((cast: (@KernelTypeFields) from\storage)\family)) = pointed
                            same := (cast: (int) ((cast: (@@) slot_of@)@ = 0))
                            known := 1
                if: known = 0
                    c.fputs("the literal does not take the TYPE of the field beside it: " c.stderr)
                    c.fwrite(bytes 1U count c.stderr)
                    from_name :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena from)
                    if: from_name != 0
                        c.fputs(", of the TYPE " c.stderr)
                        c.fwrite((cast: (@char) from_name\storage) 1U length(from_name) c.stderr)
                    Platform\text\abort("\n")
                if: sign = 0
                    return: same
                if: sign = 1
                    return: (cast: (int) (same = 0))
                if: sign = 2
                    return: less
                if: sign = 3
                    return: (cast: (int) (less = 0 && same = 0))
                if: sign = 4
                    return: (cast: (int) (less != 0 || same != 0))
                return: (cast: (int) (less = 0))
""")])
edit('walk.lm2',[(r""""Names\\arena_structure_bytes_count_spelled_place_to_ref"
""",r""""Names\\slot_bytes_count_spelled_place_kept_to_ref"
"""),
(r""""Names\\arena_structure_bytes_count_sign_literal_to_int"
""",r""""Names\\slot_bytes_count_sign_literal_to_int"
                if: at = 31U
                    return: "Names\\structure_bytes_count_kept_to_ref_ref"
"""),
(r"""        state_unknown_path_to_int:
""",r"""        # the text of one kept find: `step(` before the Structure it is made in, and after it the name and the three places of the frame that keep it (Names structure_bytes_count_kept_to_ref_ref)
        state_name_word_text_to_int_kept:
            state :@WalkState
            name :@KernelLmx
            word :@char
            text :@LowerText
            return: int
            begun:
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "structure_bytes_count_kept_to_ref_ref" word)
                if: search = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                kept_to :@KernelLmx state\callee
                state\callee := search
                named :int Walk\state_slot_text_to_int\named_path(state 0 text)
                state\callee := kept_to
                if: named != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                return: 0
            ended:
                if: name = 0
                    return: 2
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                state\stated_serial := state\stated_serial + 1U
                serial :size_t state\stated_serial
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_char_to_int\put(text 'U') != 0
                    return: 2
                part :int 0
                while: part < 3
                    tail :@char "_in :@ 0\n"
                    if: part = 1
                        tail := "_at :size_t 0U\n"
                    if: part = 2
                        tail := "_of :@ 0\n"
                    if: LowerOut\text_word_to_int\add(state\heads "    lm_find") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads tail) != 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text ", @lm_find") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_bytes_count_to_int\add(text tail 3U) != 0
                        return: 2
                    part := part + 1
                return: LowerOut\text_char_to_int\put(text ')')
        ---
        state_unknown_path_to_int:
"""),
(r"""                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count" "held")
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
""",r""""""),
(r"""                while: at < steps
                    name :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                    if: name = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\" ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U))@)") != 0
                        return: 2
""",r"""                while: at < steps
                    if: Walk\state_name_word_text_to_int_kept\ended(state Names\arena_slot\lookup(arena operands + at) "held" text) != 0 || LowerOut\text_word_to_int\add(text ")@)") != 0
                        return: 2
"""),
(r"""                kept_to :@KernelLmx state\callee
                at :size_t 1U
                while: at < steps
                    if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) (") != 0
                        return: 2
                    state\callee := search
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    state\callee := arena_get
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    state\callee := current_get
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "()), ") != 0
                        return: 2
                    at := at + 1U
                state\callee := kept_to
""",r"""                at :size_t 1U
                while: at < steps
                    if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) (") != 0
                        return: 2
                    begun :int Walk\state_name_word_text_to_int_kept\begun(state 0 "held" text)
                    if: begun != 0
                        return: begun
                    at := at + 1U
"""),
(r"""        state_holder_type_text_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            text :@LowerText
            return: int
            # `((cast: (@T) valued(arena, X, "name" N, "T", @lm_statedK)))@`, X the Structure that the steps before the last one find: 0 written, 1 refused, 2 no memory
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena cells + (length(holder) - 1U))
                spelling :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena type)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_spelled_place_to_ref" "valued")
                if: state\stated_beside != 0
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_spelled_place_to_ref" "valued_beside")
                state\stated_beside := 0
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0 || name = 0 || spelling = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                state\stated_serial := state\stated_serial + 1U
                serial :size_t state\stated_serial
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_lmx_to_int\add(state\heads spelling) != 0 || LowerOut\text_word_to_int\add(state\heads " 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := arena_get
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := current_get
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "()), ") != 0
                    return: 2
                state\callee := kept_to
                state\stated_steps := length(holder) - 1U
                before :int Walk\state_unknown_path_to_int\written(state holder text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, \"") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text "\", (cast: (@) @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "))))@") != 0
                    return: 2
                return: 0
""",r"""        state_holder_type_text_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            text :@LowerText
            return: int
            # `((cast: (@T) valued(step(X, "name", N, the kept find), "name", N, "T", @lm_statedK, @lm_statedK_as)))@`, X the Structure that the steps before the last one find: 0 written, 1 refused, 2 no memory
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                name :@KernelLmx Names\arena_slot\lookup(arena cells + (length(holder) - 1U))
                spelling :@KernelLmx Types\arena_type_to_ref_lmx\system_name(arena type)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued")
                if: state\stated_beside != 0
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_spelled_place_kept_to_ref" "valued_beside")
                state\stated_beside := 0
                if: search = 0 || name = 0 || spelling = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0
                    return: 2
                state\stated_serial := state\stated_serial + 1U
                serial :size_t state\stated_serial
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_lmx_to_int\add(state\heads spelling) != 0 || LowerOut\text_word_to_int\add(state\heads " 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(state\heads "    lm_stated") != 0 || LowerOut\text_number_to_int\write(state\heads serial) != 0 || LowerOut\text_word_to_int\add(state\heads "_as :@ 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    return: 2
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                if: begun != 0
                    return: begun
                state\stated_steps := length(holder) - 1U
                before :int Walk\state_unknown_path_to_int\written(state holder text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, \"") != 0 || LowerOut\text_lmx_to_int\add(text spelling) != 0 || LowerOut\text_word_to_int\add(text "\", (cast: (@) @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "), @lm_stated") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text "_as)))@") != 0
                    return: 2
                return: 0
"""),
(r"""        state_holder_text_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # `compared(arena, X, "name" N, sign, whole, real, written_real)`, the sign turned where the literal stands first
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                sign_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) holder))
                path_at :size_t 0U
                if: Printer\arena_place\field(arena cells) != Printer\field\frame
                    path_at := 1U
                path :@KernelLmx (cast: (@KernelLmx) cells[path_at])
                literal :@@ cells + (1U - path_at)
                sign :int 0
                if: Walk\lmx_text_to_int\among(sign_name "!=") != 0
                    sign := 1
                if: Walk\lmx_text_to_int\among(sign_name "<") != 0
                    sign := 2 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">") != 0
                    sign := 3 - (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name "<=") != 0
                    sign := 4 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">=") != 0
                    sign := 5 - (cast: (int) path_at)
                name :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) path\storage) + (length(path) - 1U))
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_sign_literal_to_int" "compared")
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0 || name = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                # a literal written with a point or an exponent is a floating one
                real :int 0
                if: Printer\arena_place\field(arena literal) = Printer\field\literal
                    word :@KernelLmx Names\arena_slot\lookup(arena literal)
                    if: word != 0 && length(word) > 0U && (cast: (@char) word\storage)[0] >= '0' && (cast: (@char) word\storage)[0] <= '9'
                        letters :@char (cast: (@char) word\storage)
                        hex :int (cast: (int) (length(word) > 1U && (letters[1] = 'x' || letters[1] = 'X')))
                        at :size_t 0U
                        while: at < length(word)
                            if: letters[at] = '.' || (hex = 0 && (letters[at] = 'e' || letters[at] = 'E'))
                                real := 1
                            at := at + 1U
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := arena_get
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := current_get
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "()), ") != 0
                    return: 2
                state\callee := kept_to
                state\stated_steps := length(path) - 1U
                before :int Walk\state_unknown_path_to_int\written(state path text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) sign)) != 0
                    return: 2
                turn :int 0
                while: turn < 2
                    if: LowerOut\text_word_to_int\add(text ", (cast: (") != 0
                        return: 2
                    if: turn = 0 && LowerOut\text_word_to_int\add(text "longlong) ") != 0
                        return: 2
                    if: turn = 1 && LowerOut\text_word_to_int\add(text "ldouble) ") != 0
                        return: 2
                    if: Printer\arena_place\field(arena literal) = Printer\field\literal
                        given :int Walk\state_slot_text_to_int\node(state literal text)
                        if: given != 0
                            return: given
                    else:
                        if: LowerOut\text_char_to_int\put(text '0') != 0
                            return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    turn := turn + 1
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) real)) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                return: 0
""",r"""        state_holder_text_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # `compared(step(X, "name", N, the kept find), "name", N, sign, whole, real, written_real)`, the sign turned where the literal stands first
            written:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                sign_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) holder))
                path_at :size_t 0U
                if: Printer\arena_place\field(arena cells) != Printer\field\frame
                    path_at := 1U
                path :@KernelLmx (cast: (@KernelLmx) cells[path_at])
                literal :@@ cells + (1U - path_at)
                sign :int 0
                if: Walk\lmx_text_to_int\among(sign_name "!=") != 0
                    sign := 1
                if: Walk\lmx_text_to_int\among(sign_name "<") != 0
                    sign := 2 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">") != 0
                    sign := 3 - (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name "<=") != 0
                    sign := 4 + (cast: (int) path_at)
                if: Walk\lmx_text_to_int\among(sign_name ">=") != 0
                    sign := 5 - (cast: (int) path_at)
                name :@KernelLmx Names\arena_slot\lookup(arena (cast: (@@) path\storage) + (length(path) - 1U))
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "slot_bytes_count_sign_literal_to_int" "compared")
                if: search = 0 || name = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                # a literal written with a point or an exponent is a floating one
                real :int 0
                if: Printer\arena_place\field(arena literal) = Printer\field\literal
                    word :@KernelLmx Names\arena_slot\lookup(arena literal)
                    if: word != 0 && length(word) > 0U && (cast: (@char) word\storage)[0] >= '0' && (cast: (@char) word\storage)[0] <= '9'
                        letters :@char (cast: (@char) word\storage)
                        hex :int (cast: (int) (length(word) > 1U && (letters[1] = 'x' || letters[1] = 'X')))
                        at :size_t 0U
                        while: at < length(word)
                            if: letters[at] = '.' || (hex = 0 && (letters[at] = 'e' || letters[at] = 'E'))
                                real := 1
                            at := at + 1U
                kept_to :@KernelLmx state\callee
                state\callee := search
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := kept_to
                begun :int Walk\state_name_word_text_to_int_kept\begun(state name "step" text)
                if: begun != 0
                    return: begun
                state\stated_steps := length(path) - 1U
                before :int Walk\state_unknown_path_to_int\written(state path text)
                state\stated_steps := 0U
                if: before != 0
                    return: before
                if: Walk\state_name_word_text_to_int_kept\ended(state name "step" text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) sign)) != 0
                    return: 2
                turn :int 0
                while: turn < 2
                    if: LowerOut\text_word_to_int\add(text ", (cast: (") != 0
                        return: 2
                    if: turn = 0 && LowerOut\text_word_to_int\add(text "longlong) ") != 0
                        return: 2
                    if: turn = 1 && LowerOut\text_word_to_int\add(text "ldouble) ") != 0
                        return: 2
                    if: Printer\arena_place\field(arena literal) = Printer\field\literal
                        given :int Walk\state_slot_text_to_int\node(state literal text)
                        if: given != 0
                            return: given
                    else:
                        if: LowerOut\text_char_to_int\put(text '0') != 0
                            return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    turn := turn + 1
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text (cast: (size_t) real)) != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                return: 0
"""),
(r"""                # in C an Array is already the address of its descriptor: `@u` of an Array held by its place is written `u`
""",r"""                # `@(p\field)` of a Structure found by name: what the find gives is its address already
                if: state\flat != 0 && length(holder) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "@") != 0
                    aimed :@@ (cast: (@@) holder\storage)
                    while: Printer\arena_place\field(arena aimed) = Printer\field\group && length((cast: (@KernelLmx) aimed@)) = 1U
                        aimed := (cast: (@@) ((cast: (@KernelLmx) aimed@))\storage)
                    if: Printer\arena_place\field(arena aimed) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena aimed) "\\") != 0 && Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) aimed@)) = 0 && Walk\state_unknown_path_to_int\named(state (cast: (@KernelLmx) aimed@)) != 0
                        return: Walk\state_unknown_path_to_int\written(state (cast: (@KernelLmx) aimed@) text)
                # in C an Array is already the address of its descriptor: `@u` of an Array held by its place is written `u`
""")])
