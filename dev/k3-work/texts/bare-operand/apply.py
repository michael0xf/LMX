# apply.py KERNELFOLDER: a value found by name as an operand: beside a typed one, and beside a literal (../bare-value/DESIGN.md, slice C; over ../bare-value). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[(r"""            stated_count :size_t, stated_room :size_t, stated_serial :size_t, stated_steps :size_t
""",r"""            stated_count :size_t, stated_room :size_t, stated_serial :size_t, stated_steps :size_t
            stated_beside :int
""")])
edit('names.lm2',[(r"""            valued:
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
""",r"""            valued:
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
"""),
(r"""        arena_from_value_into_place:
""",r"""        # A FIELD FOUND BY NAME BESIDE A LITERAL: the literal takes the TYPE of the field, and the comparison gives an int (LMX_semantics 9.1.4). sign: 0 `=`, 1 `!=`, 2 `<`, 3 `>`, 4 `<=`, 5 `>=`;
        # the literal is given as an integer and as a floating number, written_real 1 where it is written as the second
        arena_structure_bytes_count_sign_literal_to_int:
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
        ---
        arena_from_value_into_place:
""")])
edit('walk.lm2',[(r"""                if: at = 29U
                    return: "Names\\arena_structure_bytes_count_spelled_place_to_ref"
""",r"""                if: at = 29U
                    return: "Names\\arena_structure_bytes_count_spelled_place_to_ref"
                if: at = 30U
                    return: "Names\\arena_structure_bytes_count_sign_literal_to_int"
"""),
(r"""        state_holder_type_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            return: int
            # the value at the cell goes to a place of the arithmetic TYPE `type`: 1 where it is such a path, and is kept; 0 otherwise
            taken:
                arena :@KernelArena state\arena
                if: state\flat = 0 || holder = 0 || type = 0 || ConversionTable\arithmetic_class\of(arena type) < 0 || Types\arena_type_to_ref_lmx\system_name(arena type) = 0
                    return: 0
                if: Walk\state_unknown_path_to_int\named(state holder) = 0
                    return: 0
                at :size_t 0U
                while: at < state\stated_count && state\stated_holders[at] != (cast: (@) holder)
                    at := at + 1U
                if: at = state\stated_count
                    if: state\stated_count = state\stated_room
                        wide :size_t state\stated_room * 2U + 8U
                        holders :@ Walk\address_size_to_ref\wider((cast: (@) state\stated_holders) state\stated_room * sizeof(size_t) wide * sizeof(size_t))
                        if: holders = 0
                            return: 0
                        state\stated_holders := (cast: (@@) holders)
                        types :@ Walk\address_size_to_ref\wider((cast: (@) state\stated_types) state\stated_room * sizeof(size_t) wide * sizeof(size_t))
                        if: types = 0
                            return: 0
                        state\stated_types := (cast: (@@) types)
                        state\stated_room := wide
                    state\stated_count := state\stated_count + 1U
                state\stated_holders[at] := (cast: (@) holder)
                state\stated_types[at] := (cast: (@) type)
                return: 1
""",r"""        state_holder_type_to_int_stated:
            state :@WalkState
            holder :@KernelLmx
            type :@KernelLmx
            return: int
            # the value at the cell goes to a place of the arithmetic TYPE `type`: 1 where it is such a path, and is kept; 0 otherwise
            taken:
                arena :@KernelArena state\arena
                if: state\flat = 0 || holder = 0 || type = 0 || ConversionTable\arithmetic_class\of(arena type) < 0 || Types\arena_type_to_ref_lmx\system_name(arena type) = 0
                    return: 0
                if: Walk\state_unknown_path_to_int\named(state holder) = 0
                    return: 0
                return: Walk\state_holder_type_to_int_stated\kept(state holder type)
            # the TYPE kept by the address `holder`: of a path, of the cell of a path beside a typed operand, or of a comparison with a literal. 1 kept, 0 where memory is short
            kept:
                at :size_t 0U
                while: at < state\stated_count && state\stated_holders[at] != (cast: (@) holder)
                    at := at + 1U
                if: at = state\stated_count
                    if: state\stated_count = state\stated_room
                        wide :size_t state\stated_room * 2U + 8U
                        holders :@ Walk\address_size_to_ref\wider((cast: (@) state\stated_holders) state\stated_room * sizeof(size_t) wide * sizeof(size_t))
                        if: holders = 0
                            return: 0
                        state\stated_holders := (cast: (@@) holders)
                        types :@ Walk\address_size_to_ref\wider((cast: (@) state\stated_types) state\stated_room * sizeof(size_t) wide * sizeof(size_t))
                        if: types = 0
                            return: 0
                        state\stated_types := (cast: (@@) types)
                        state\stated_room := wide
                    state\stated_count := state\stated_count + 1U
                state\stated_holders[at] := (cast: (@) holder)
                state\stated_types[at] := (cast: (@) type)
                return: 1
"""),
(r"""        state_unknown_path_to_int:
""",r"""        # AN OPERAND FOUND BY NAME (LMX_semantics 9.1.4): it takes the TYPE of the typed operand beside it; beside a literal the whole comparison is asked of the kernel, by the class of the field
        state_holder_left_right_to_int_beside:
            state :@WalkState
            holder :@KernelLmx
            left :@WalkType
            right :@WalkType
            kind :int
            return: int
            # which operand is such a path: 1 the left, 2 the right, 3 both, 0 none
            found:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) holder\storage)
                link :@KernelLmx Types\arena_to_ref_lmx\lmx_pointer(arena)
                sides :int 0
                if: state\flat = 0 || (left\type != link && right\type != link)
                    return: 0
                at :size_t 0U
                while: at < 2U
                    side_type :@KernelLmx left\type
                    if: at = 1U
                        side_type := right\type
                    if: side_type = link && Printer\arena_place\field(arena cells + at) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cells + at) "\\") != 0 && Walk\state_unknown_path_to_int\named(state (cast: (@KernelLmx) cells[at])) != 0
                        sides := sides + 1 + (cast: (int) at)
                    at := at + 1U
                return: sides
            # 0 nothing to do; 1 the operand has its TYPE now; 2 the comparison with a literal is kept for the kernel; 3 nothing states a TYPE
            resolved:
                arena :@KernelArena state\arena
                if: kind = Operations\kinds\assignment
                    return: 0
                sides :int found()
                if: sides = 0
                    return: 0
                if: sides = 3
                    return: 3
                cells :@@ (cast: (@@) holder\storage)
                other :@WalkType right
                mine :@WalkType left
                path_at :size_t 0U
                if: sides = 2
                    other := left
                    mine := right
                    path_at := 1U
                other_cell :@@ cells + (1U - path_at)
                literal :int (cast: (int) (Printer\arena_place\field(arena other_cell) = Printer\field\literal))
                if: kind = Operations\kinds\comparison && (literal != 0 || Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena other_cell) "nil") != 0)
                    if: Walk\state_holder_type_to_int_stated\kept(state holder Types\arena_to_ref_lmx\lmx_pointer(arena)) = 0
                        return: 3
                    return: 2
                if: literal != 0 || other\type = 0
                    return: 3
                if: Walk\arena_type_to_int\pointer(arena other\type) != 0 || Walk\arena_type_to_int\link(arena other\type) != 0
                    return: 0
                if: Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) cells[path_at]) other\type) = 0
                    return: 3
                if: Walk\state_holder_type_to_int_stated\kept(state (cast: (@KernelLmx) (cells + path_at)) other\type) = 0
                    return: 3
                mine\type := other\type
                return: 1
        ---
        state_holder_text_to_int_beside:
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
        ---
        state_unknown_path_to_int:
"""),
(r"""                if: outcome = 0 && (Walk\arena_type_to_int\link(arena left\type) != 0 || Walk\arena_type_to_int\link(arena right\type) != 0)
                    # a place of TYPE lmx""",r"""                if: outcome = 0
                    beside :int Walk\state_holder_left_right_to_int_beside\resolved(state holder left right kind)
                    if: beside = 2
                        state\top := state\top - 2U
                        out\sort := Operations\sorts\value
                        out\type := Literal\arena_spelled\system(arena "int")
                        state\rule := "a comparison gives an int"
                        return: 0
                    if: beside = 3
                        outcome := Walk\state_form_to_int\note(state "nothing states the TYPE of a value found by name in this operation: take it into a declared place first" 0)
                if: outcome = 0 && (Walk\arena_type_to_int\link(arena left\type) != 0 || Walk\arena_type_to_int\link(arena right\type) != 0)
                    # a place of TYPE lmx"""),
(r"""                if: use = 1
                    return: infix()
                if: use = 2
                    return: prefix()
                return: suffix()
""",r"""                if: use = 1 && state\stated_count != 0U && Walk\state_holder_to_ref_lmx_stated\type(state holder) != 0
                    return: Walk\state_holder_text_to_int_beside\written(state holder text)
                if: use = 1
                    return: infix()
                if: use = 2
                    return: prefix()
                return: suffix()
"""),
(r"""                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_spelled_place_to_ref" "valued")
""",r"""                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_spelled_place_to_ref" "valued")
                if: state\stated_beside != 0
                    search := Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count_spelled_place_to_ref" "valued_beside")
                state\stated_beside := 0
"""),
(r"""                    if: stated_as != 0
                        return: Walk\state_holder_type_text_to_int_stated\written(state holder stated_as text)
""",r"""                    if: stated_as != 0
                        state\stated_beside := (cast: (int) (Walk\state_holder_to_ref_lmx_stated\type(state (cast: (@KernelLmx) slot)) != 0))
                        return: Walk\state_holder_type_text_to_int_stated\written(state holder stated_as text)
""")])
