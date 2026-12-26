# apply.py KERNELFOLDER: a value read through a bare pointer, at a receiving place (DESIGN.md, slices A and B; over ../storage-once). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# every integer TYPE has its rank, so the table has a route between any two of them (opus, 26 December): schar, uchar, ushort, longlong, ulonglong, intptr_t and uintptr_t had none
edit('types.lm2',[(r"""                spelled_numeric\mark("schar" roots\signed_class 0)
""",r"""                spelled_numeric\mark("schar" roots\signed_class 16)
"""),
(r"""                spelled_numeric\mark("longlong" roots\signed_class 0)
""",r"""                spelled_numeric\mark("longlong" roots\signed_class 128)
"""),
(r"""                spelled_numeric\mark("intptr_t" roots\signed_class 0)
""",r"""                spelled_numeric\mark("intptr_t" roots\signed_class 127)
"""),
(r"""                spelled_numeric\mark("uchar" roots\unsigned_class 0)
""",r"""                spelled_numeric\mark("uchar" roots\unsigned_class 16)
"""),
(r"""                spelled_numeric\mark("ushort" roots\unsigned_class 0)
""",r"""                spelled_numeric\mark("ushort" roots\unsigned_class 32)
"""),
(r"""                spelled_numeric\mark("ulonglong" roots\unsigned_class 0)
""",r"""                spelled_numeric\mark("ulonglong" roots\unsigned_class 128)
"""),
(r"""                spelled_numeric\mark("uintptr_t" roots\unsigned_class 0)
""",r"""                spelled_numeric\mark("uintptr_t" roots\unsigned_class 127)
""")])
edit('conversion_table.lm2',[('no rank decides it, those of no rank (schar, uchar, ushort, longlong, ulonglong) pass too','no rank decides it')])
edit('layout.lm2',[(r"""            still_slot :@@, still_names :@@
""",r"""            # the paths by name whose value goes to a place of a stated TYPE (LMX_semantics 9.1.4): their Structures, those TYPEs, and the number of the locals that take a converted value
            stated_holders :@@, stated_types :@@
            stated_count :size_t, stated_room :size_t, stated_serial :size_t, stated_steps :size_t
            still_slot :@@, still_names :@@
""")])
edit('names.lm2',[(r"""        arena_structure_name_occurrence:
""",r"""        # THE VALUE OF A FIELD FOUND BY NAME (LMX_semantics 9.1.4, «A value read through a step by name»): `spelled` is the TYPE that the position of the read states, `place` a local of that TYPE.
        # The TYPE of the record is the stated one: the address of the field's own value. Another: the value converted by the route of the table of the arena that runs, in `place`. No route fails here
        arena_structure_bytes_count_spelled_place_to_ref:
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
        ---
        arena_from_value_into_place:
            arena :@KernelArena
            from :@KernelLmx
            value :@
            into :@KernelLmx
            place :@
            return: int
            # one arithmetic value as another TYPE, by the conversion of C: between integers the low bits stay. 0 made; 1 where one of the two is no arithmetic TYPE
            converted:
                from_class :int ConversionTable\arithmetic_class\of(arena from)
                into_class :int ConversionTable\arithmetic_class\of(arena into)
                if: from_class < 0 || into_class < 0
                    return: 1
                width :size_t Types\item\bytes(from)
                signed_from :int (cast: (int) (ConversionTable\arithmetic_sign\of(arena from) = 1))
                whole :ulonglong 0ULL
                real :ldouble (cast: (ldouble) 0)
                if: from_class = 2
                    if: width = sizeof(float)
                        real := (cast: (ldouble) (cast: (@float) value)@)
                    else:
                        if: width = sizeof(double)
                            real := (cast: (ldouble) (cast: (@double) value)@)
                        else:
                            real := (cast: (@ldouble) value)@
                else:
                    if: width = 1U
                        whole := (cast: (ulonglong) (cast: (@uint8_t) value)@)
                        if: signed_from != 0
                            whole := (cast: (ulonglong) (cast: (longlong) (cast: (@int8_t) value)@))
                    if: width = 2U
                        whole := (cast: (ulonglong) (cast: (@uint16_t) value)@)
                        if: signed_from != 0
                            whole := (cast: (ulonglong) (cast: (longlong) (cast: (@int16_t) value)@))
                    if: width = 4U
                        whole := (cast: (ulonglong) (cast: (@uint32_t) value)@)
                        if: signed_from != 0
                            whole := (cast: (ulonglong) (cast: (longlong) (cast: (@int32_t) value)@))
                    if: width = 8U
                        whole := (cast: (ulonglong) (cast: (@uint64_t) value)@)
                    real := (cast: (ldouble) whole)
                    if: signed_from != 0
                        real := (cast: (ldouble) (cast: (longlong) whole))
                room :size_t Types\item\bytes(into)
                if: into_class = 2
                    if: room = sizeof(float)
                        (cast: (@float) place)@ := (cast: (float) real)
                    else:
                        if: room = sizeof(double)
                            (cast: (@double) place)@ := (cast: (double) real)
                        else:
                            (cast: (@ldouble) place)@ := real
                    return: 0
                if: into_class = 0
                    truth :uint8_t (cast: (uint8_t) (whole != 0ULL))
                    if: from_class = 2
                        truth := (cast: (uint8_t) (real != (cast: (ldouble) 0)))
                    (cast: (@uint8_t) place)@ := truth
                    return: 0
                if: from_class = 2
                    whole := (cast: (ulonglong) (cast: (longlong) real))
                if: room = 1U
                    (cast: (@uint8_t) place)@ := (cast: (uint8_t) whole)
                if: room = 2U
                    (cast: (@uint16_t) place)@ := (cast: (uint16_t) whole)
                if: room = 4U
                    (cast: (@uint32_t) place)@ := (cast: (uint32_t) whole)
                if: room = 8U
                    (cast: (@uint64_t) place)@ := (cast: (uint64_t) whole)
                return: 0
        ---
        arena_structure_name_occurrence:
""")])
edit('walk.lm2',[(r"""                if: at = 28U
                    return: "Names\\arena_structure_bytes_count"
""",r"""                if: at = 28U
                    return: "Names\\arena_structure_bytes_count"
                if: at = 29U
                    return: "Names\\arena_structure_bytes_count_spelled_place_to_ref"
"""),
(r"""                Memory\address\free(state\call_from)
""",r"""                Memory\address\free(state\call_from)
                Memory\address\free((cast: (@) state\stated_holders))
                Memory\address\free((cast: (@) state\stated_types))
"""),
(r"""        state_unknown_path_to_int:
""",r"""        # A PATH BY NAME WHOSE VALUE IS READ: the TYPE that the receiving place states, kept by the Structure of the path (LMX_semantics 9.1.4)
        state_holder_type_to_int_stated:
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
        ---
        state_holder_to_ref_lmx_stated:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            type:
                at :size_t 0U
                while: at < state\stated_count
                    if: state\stated_holders[at] = (cast: (@) holder)
                        return: (cast: (@KernelLmx) state\stated_types[at])
                    at := at + 1U
                return: 0
        ---
        state_holder_type_text_to_int_stated:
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
        ---
        state_unknown_path_to_int:
"""),
(r"""            written:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) holder\storage)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count" "held")
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                kept_to :@KernelLmx state\callee
                at :size_t 1U
                while: at < length(holder)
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
                if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ") != 0
                    return: 2
                headed :int Walk\state_slot_text_to_int\node(state operands text)
                if: headed != 0
                    return: headed
                if: LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                at := 1U
                while: at < length(holder)
                    name :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                    if: name = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\" ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U))@)") != 0
                        return: 2
                    at := at + 1U
                return: 0
""",r"""            written:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) holder\storage)
                search :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_structure_bytes_count" "held")
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0
                    return: Walk\state_form_to_int\note(state "a step by name without the kernel's search" 0)
                # the steps that are taken: all of them, or those before the last one, whose value is read
                steps :size_t length(holder)
                if: state\stated_steps != 0U
                    steps := state\stated_steps
                kept_to :@KernelLmx state\callee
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
                if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ") != 0
                    return: 2
                headed :int Walk\state_slot_text_to_int\node(state operands text)
                if: headed != 0
                    return: headed
                if: LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                at := 1U
                while: at < steps
                    name :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                    if: name = 0
                        return: 2
                    if: LowerOut\text_word_to_int\add(text ", \"") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text "\" ") != 0 || LowerOut\text_number_to_int\write(text length(name)) != 0 || LowerOut\text_word_to_int\add(text "U))@)") != 0
                        return: 2
                    at := at + 1U
                return: 0
"""),
(r"""                if: outcome = 0 && Walk\state_unknown_path_to_int\named(state holder) != 0
                    state\pathtype := Types\arena_to_ref_lmx\lmx_pointer(arena)
""",r"""                if: outcome = 0 && Walk\state_unknown_path_to_int\named(state holder) != 0
                    state\pathtype := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    stated_here :@KernelLmx Walk\state_holder_to_ref_lmx_stated\type(state holder)
                    if: stated_here != 0
                        state\pathtype := stated_here
"""),
(r"""                if: state\flat != 0 && Walk\state_unknown_path_to_int\named(state holder) != 0
                    return: Walk\state_unknown_path_to_int\written(state holder text)
""",r"""                if: state\flat != 0 && Walk\state_unknown_path_to_int\named(state holder) != 0
                    stated_as :@KernelLmx Walk\state_holder_to_ref_lmx_stated\type(state holder)
                    if: stated_as != 0
                        return: Walk\state_holder_type_text_to_int_stated\written(state holder stated_as text)
                    return: Walk\state_unknown_path_to_int\written(state holder text)
"""),
(r"""            routed_into:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 1
""",r"""            routed_into:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 1
                # a field found by name while the program runs takes the TYPE of this place; its own TYPE is asked there, by the table of the actor
                if: Printer\arena_place\field(arena value) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena value) "\\") != 0 && Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) value@) into) != 0
                    return: 1
""")])
