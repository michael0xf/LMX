# Loaded by apply.py: one signature for every way of writing it (`->`, a `::` name, `signature(@m)`, `type(x)` of a method or of a place that holds one, `satisfies(@m S)`).
WALK_GROUPS = r'''        state_signature_canonical_to_int:
            state :@WalkState
            shape :@KernelLmx
            key :@LowerText
            return: int
            # THE CANONICAL TEXT of the signature of a group or of the Structure of a signature: `->(` the TYPE of each input in their order, `)` the result (LMX_semantics :1805: formal names,
            # initializer values and bodies are no part of it). 0 written, 1 where a TYPE is not known here, 2 where memory is short
            written:
                arena :@KernelArena state\arena
                kept_name :@KernelLmx state\want_name
                kept_cell :@@ state\want_cell
                kept_head :@KernelLmx state\want_head
                kept_on :int state\want_on
                kept_at :size_t state\want_at
                kept_stepped :int state\stepped
                counted :size_t 0U
                state\want_on := 0
                Walk\state_container_cell_size_to_int\before(state shape 0 @counted)
                outcome :int 0
                if: LowerOut\text_word_to_int\add(key "->(") != 0
                    outcome := 2
                index :size_t 0U
                while: outcome = 0 && index < counted
                    state\want_cell := 0
                    state\want_name := 0
                    state\want_head := 0
                    state\want_on := 1
                    state\want_at := index
                    total :size_t 0U
                    Walk\state_container_cell_size_to_int\before(state shape 0 @total)
                    state\want_on := 0
                    input_type :@KernelLmx 0
                    if: state\want_head != 0
                        status :int 0
                        input_type := Walk\state_view_to_ref_lmx\classify(state state\want_head @status 0 0 Walk\state_head_to_ref_lmx\base(state state\want_head))
                        if: status != 0
                            input_type := 0
                    else:
                        if: state\want_cell != 0
                            input_type := Walk\state_formal_to_ref_lmx\declared(state state\want_cell)
                    if: index != 0U && LowerOut\text_char_to_int\put(key ' ') != 0
                        outcome := 2
                    if: outcome = 0
                        outcome := Walk\state_signature_canonical_to_int\said(state input_type key)
                    index := index + 1U
                if: outcome = 0 && LowerOut\text_char_to_int\put(key ')') != 0
                    outcome := 2
                if: outcome = 0
                    state\stepped := 0
                    result_type :@KernelLmx Walk\state_group_to_ref_lmx\result(state shape)
                    if: result_type != 0
                        outcome := Walk\state_signature_canonical_to_int\said(state result_type key)
                    else:
                        if: state\stepped != 0
                            outcome := 1
                        else: if: LowerOut\text_word_to_int\add(key "void") != 0
                            outcome := 2
                state\want_name := kept_name
                state\want_cell := kept_cell
                state\want_head := kept_head
                state\want_on := kept_on
                state\want_at := kept_at
                state\stepped := kept_stepped
                return: outcome
            # one TYPE of it: a signature inside a signature in brackets, another TYPE by its canonical name
            said:
                arena :@KernelArena state\arena
                if: shape = 0
                    return: 1
                inner :@KernelLmx Walk\state_type_to_ref_lmx_signature\shape(state shape)
                if: inner != 0
                    if: LowerOut\text_char_to_int\put(key '(') != 0
                        return: 2
                    nested :int Walk\state_signature_canonical_to_int\written(state inner key)
                    if: nested != 0
                        return: nested
                    if: LowerOut\text_char_to_int\put(key ')') != 0
                        return: 2
                    return: 0
                if: Walk\state_type_text_to_int_words\said(state shape key) != 0
                    return: 2
                return: 0
        ---
        # the Structure of the signature that a TYPE points to (`f :@S`), or 0
        state_type_to_ref_lmx_signature:
            state :@WalkState
            type :@KernelLmx
            return: @KernelLmx
            shape:
                arena :@KernelArena state\arena
                if: type = 0 || Walk\arena_type_to_int\pointer(arena type) = 0
                    return: 0
                target :@KernelLmx Walk\arena_type_to_ref_lmx\target(arena type)
                if: target = 0
                    return: 0
                fields :@KernelTypeFields (cast: (@KernelTypeFields) target\storage)
                if: fields = 0 || fields\family != Types\arena_to_ref_lmx\structure(arena)
                    return: 0
                node :@KernelLmx (cast: (@KernelLmx) (fields\target)@)
                if: node = 0 || Walk\state_group_to_int\declares_result(state node) = 0
                    return: 0
                if: node\parent != 0 && Walk\state_group_to_int\declares_result(state node\parent) != 0 && Walk\state_holder_to_int_header\only(state node) = 0
                    node := node\parent
                return: node
        ---
        # what a name declared by `::` stands for as a value
        state_name_to_ref_lmx_arrowed:
            state :@WalkState
            name :@KernelLmx
            return: @KernelLmx
            # the Frame `->` at the right of the `::` of the name, from the method upward; 0 where there is none
            found:
                arena :@KernelArena state\arena
                holder :@KernelLmx state\method
                if: state\origin != 0
                    holder := state\origin
                colons :@KernelLmx Names\arena_bytes_count\intern(arena "::" 2U)
                while: holder != 0
                    cells :@@ (cast: (@@) holder\storage)
                    at :size_t 0U
                    while: at < length(holder)
                        if: Records\value\type_of((cast: (@byte) (cells + at)@)) = Types\arena_to_ref_lmx\structure(arena) && Names\arena_slot\lookup(arena cells + at) = colons && Printer\arena_place\field(arena cells + at) = Printer\field\frame
                            pair :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                            if: length(pair) = 2U
                                sides :@@ (cast: (@@) pair\storage)
                                if: Names\arena_slot\lookup(arena sides) = name
                                    right :@@ sides + 1U
                                    if: Printer\arena_place\field(arena right) = Printer\field\group && length((cast: (@KernelLmx) right@)) = 1U
                                        wrapped :@KernelLmx (cast: (@KernelLmx) right@)
                                        right := (cast: (@@) wrapped\storage)
                                    if: Printer\arena_place\field(arena right) = Printer\field\frame && Walk\lmx_text_to_int\among(Names\arena_slot\lookup(arena right) "-> `->`") != 0
                                        return: (cast: (@KernelLmx) right@)
                                    return: 0
                        at := at + 1U
                    holder := holder\parent
                return: 0
        ---
        state_signature_value_to_int:
            state :@WalkState
            slot :@@
            key :@LowerText
            return: int
            # whether the cell at slot denotes a signature that is known at translation: `->`, `signature(x)` and `type(x)` of a method or of a place that holds one. 1 with its canonical text in key, 0 where it
            # denotes none, 2 where it is refused in words or memory is short
            of:
                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: field = Printer\field\atom
                    return: named()
                if: field = Printer\field\group
                    wrapped :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(wrapped) != 1U
                        return: 0
                    return: Walk\state_signature_value_to_int\of(state (cast: (@@) wrapped\storage) key)
                if: field != Printer\field\frame
                    return: 0
                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: head = 0
                    return: 0
                if: Walk\lmx_text_to_int\among(head "-> `->`") != 0
                    if: Walk\state_arrow_to_int\keyed(state slot key) != 0
                        return: 2
                    return: 1
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 1U || Walk\lmx_text_to_int\among(head "signature type") = 0
                    return: 0
                operand :@@ (cast: (@@) holder\storage)
                node :@KernelLmx 0
                method :@KernelLmx Walk\state_slot_to_ref_lmx_signature\addressed(state operand)
                if: method != 0
                    node := method\parent
                else:
                    if: Printer\arena_place\field(arena operand) = Printer\field\atom
                        if: Walk\state_size_to_int\grown(state 1U) != 0
                            return: 0
                        at :@WalkType Walk\state_to_ref_type\cell(state)
                        kept_callee :@KernelLmx state\callee
                        outcome :int Walk\state_slot_out_to_int\type(state operand at)
                        held :@KernelLmx at\type
                        state\top := state\top - 1U
                        state\callee := kept_callee
                        if: outcome != 0
                            return: 2
                        node := Walk\state_type_to_ref_lmx_signature\shape(state held)
                if: node = 0
                    return: 0
                if: Walk\state_signature_canonical_to_int\written(state node key) != 0
                    return: 2
                return: 1
            # a name declared by `::` that is no place
            named:
                if: Walk\state_name_to_int_signature\only(state Names\arena_slot\lookup(state\arena slot)) = 0
                    return: 0
                name :@KernelLmx Names\arena_slot\lookup(state\arena slot)
                shape :@KernelLmx Walk\state_name_to_ref_lmx\signature(state name)
                if: shape != 0
                    if: Walk\state_signature_canonical_to_int\written(state shape key) != 0
                        return: 2
                    return: 1
                arrow :@KernelLmx Walk\state_name_to_ref_lmx_arrowed\found(state name)
                if: Walk\state_arrow_to_int\keyed(state (cast: (@@) @arrow) key) != 0
                    return: 2
                return: 1
            # `Names\arena_bytes_count\intern(the arena of the Thread, "text", n)`: the value of the signature whose canonical text is in key, written into text
            emitted:
                text :@LowerText (cast: (@LowerText) slot)
                intern :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Names" "arena_bytes_count" "intern")
                arena_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\state_text_text_text_to_ref_lmx\library(state "Thread" "ref_lmx" "current")
                if: intern = 0 || arena_get = 0 || current_get = 0
                    return: Walk\state_form_to_int\note(state "a signature as a value without the Thread library" 0)
                kept_to :@KernelLmx state\callee
                outcome :int 0
                state\callee := intern
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    outcome := 2
                state\callee := arena_get
                if: outcome = 0 && (Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0)
                    outcome := 2
                state\callee := current_get
                if: outcome = 0 && (Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "()), \"") != 0)
                    outcome := 2
                if: outcome = 0 && (LowerOut\text_bytes_count_to_int\add(text key\bytes key\used) != 0 || LowerOut\text_word_to_int\add(text "\", ") != 0)
                    outcome := 2
                if: outcome = 0 && (LowerOut\text_number_to_int\write(text key\used) != 0 || LowerOut\text_word_to_int\add(text "U)") != 0)
                    outcome := 2
                state\callee := kept_to
                return: outcome
            # `satisfies(@m S)` with a signature for its second operand: 1 or 0 by the two signatures, -1 where this is another form, -2 where it is refused
            satisfied:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                head :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: head = 0 || Printer\arena_name_word\equals(arena head "satisfies") = 0 || length(holder) != 2U
                    return: -1
                operands :@@ (cast: (@@) holder\storage)
                wanted_word :int of(state operands + 1U key)
                if: wanted_word = 2
                    return: -2
                if: wanted_word = 0
                    return: -1
                method :@KernelLmx Walk\state_slot_to_ref_lmx_signature\addressed(state operands)
                if: method = 0 || method\parent = 0
                    Walk\state_rule_to_int\refuse(state "`satisfies` of a signature takes a method by `@` (LMX_semantics :1805)")
                    return: -2
                theirs :@LowerText LowerOut\to_ref_text\new()
                if: theirs = 0
                    return: -2
                outcome :int -2
                if: Walk\state_signature_canonical_to_int\written(state method\parent theirs) = 0
                    outcome := (cast: (int) (theirs\used = key\used && Memory\left_right_count\compare(theirs\bytes key\bytes key\used) = 0))
                LowerOut\text_to_int\release(theirs)
                return: outcome
        ---
        # the method that `@m`, `@(G\go)` or a bare method name names, or 0
        state_slot_to_ref_lmx_signature:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            addressed:
                method :@KernelLmx Walk\state_slot_to_ref_lmx_addressed\value_method(state slot)
                if: method = 0
                    method := Walk\state_slot_to_ref_lmx_addressed\consumer(state slot)
                if: method = 0
                    method := Walk\state_slot_to_ref_lmx_addressed\structure(state slot)
                if: method = 0
                    method := stepped()
                if: method = 0 || method\parent = 0 || Walk\state_slot_to_int\callable(state (cast: (@@) @method)) = 0
                    return: 0
                return: method
            # `@G\go` written without brackets: a path whose first step carries the `@`
            stepped:
                arena :@KernelArena state\arena
                sign :@KernelLmx Names\arena_slot\lookup(arena slot)
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || sign = 0 || Printer\arena_name_word\equals(arena sign "\\") = 0
                    return: 0
                path :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(path) != 2U
                    return: 0
                steps :@@ (cast: (@@) path\storage)
                first :@KernelLmx Names\arena_slot\lookup(arena steps)
                if: Printer\arena_place\field(arena steps) != Printer\field\frame || first = 0 || Printer\arena_name_word\equals(arena first "@") = 0
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) steps@)
                if: length(over) != 1U
                    return: 0
                module :@KernelLmx Walk\state_name_to_ref_lmx\structure(state Names\arena_slot\lookup(arena (cast: (@@) over\storage)))
                wanted :@KernelLmx Names\arena_slot\lookup(arena steps + 1U)
                if: module = 0 || wanted = 0
                    return: 0
                inner :@@ (cast: (@@) module\storage)
                at :size_t 0U
                while: at < length(module)
                    if: Names\arena_slot\lookup(arena inner + at) = wanted && Records\value\type_of((cast: (@byte) (inner[at]))) = Types\arena_to_ref_lmx\structure(arena)
                        return: (cast: (@KernelLmx) inner[at])
                    at := at + 1U
                return: 0
        ---
        # 1 where the name is declared by `::` for a signature and is no place
        state_name_to_int_signature:
            state :@WalkState
            name :@KernelLmx
            return: int
            only:
                if: name = 0
                    return: 0
                if: Walk\state_name_to_ref_lmx\signature(state name) = 0 && Walk\state_name_to_ref_lmx_arrowed\found(state name) = 0
                    return: 0
                hit :c.NameHit sys.c\zero(c.NameHit)
                kept_wanted :@KernelLmx state\wanted
                state\wanted := name
                placed :int Walk\state_into_to_int\find(state @hit)
                state\wanted := kept_wanted
                return: (cast: (int) (placed = 0))
        ---
'''


def patch(edit):
    edit("walk.lm2", [(
        '''        state_slot_out_to_int:
            state :@WalkState
            slot :@@
            out :@WalkType
''', WALK_GROUPS + '''        state_slot_out_to_int:
            state :@WalkState
            slot :@@
            out :@WalkType
''', 1), (
        '''                    return: Walk\\state_arrow_to_int\\typed(state slot)
''', '''                    return: Walk\\state_arrow_to_int\\typed(state slot)
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "signature type satisfies") != 0
                    known_key :@LowerText LowerOut\\to_ref_text\\new()
                    if: known_key = 0
                        return: 2
                    answer_known :int -1
                    if: Printer\\arena_name_word\\equals(arena name "satisfies") != 0
                        answer_known := Walk\\state_signature_value_to_int\\satisfied(state slot known_key)
                    else:
                        known :int Walk\\state_signature_value_to_int\\of(state slot known_key)
                        if: known = 1
                            answer_known := 2
                        if: known = 2
                            answer_known := -2
                    LowerOut\\text_to_int\\release(known_key)
                    if: answer_known = -2
                        return: 1
                    if: answer_known = 2
                        out\\sort := Operations\\sorts\\value
                        out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        state\\rule := "the signature of a method or of a place is one value for one sequence of TYPEs (LMX_semantics :4067)"
                        return: 0
                    if: answer_known >= 0
                        out\\sort := Operations\\sorts\\value
                        out\\type := Literal\\arena_spelled\\system(arena "int")
                        state\\rule := "satisfies of a signature is an int (LMX_semantics :1805)"
                        return: 0
''', 1), (
        '''                    return: Walk\\state_arrow_to_int\\written_value(state slot text)
''', '''                    return: Walk\\state_arrow_to_int\\written_value(state slot text)
                if: arrow_word != 0 && Walk\\lmx_text_to_int\\among(arrow_word "signature type satisfies") != 0
                    known_key :@LowerText LowerOut\\to_ref_text\\new()
                    if: known_key = 0
                        return: 2
                    answered_known :int -3
                    if: Printer\\arena_name_word\\equals(state\\arena arrow_word "satisfies") != 0
                        verdict :int Walk\\state_signature_value_to_int\\satisfied(state slot known_key)
                        if: verdict >= 0
                            answered_known := (cast: (int) (LowerOut\\text_number_to_int\\write(text (cast: (size_t) verdict)) != 0)) * 2
                        if: verdict = -2
                            answered_known := 1
                    else:
                        known :int Walk\\state_signature_value_to_int\\of(state slot known_key)
                        if: known = 1
                            answered_known := Walk\\state_signature_value_to_int\\emitted(state (cast: (@@) text) known_key)
                        if: known = 2
                            answered_known := 1
                    LowerOut\\text_to_int\\release(known_key)
                    if: answered_known != -3
                        return: answered_known
''', 1), (
        '''                # the name of a Structure where a value is due stands for its contents in round brackets (grammar 3.7; LMX_semantics 6.2.1)
                if: seen = 0
''', '''                if: seen = 0 && Walk\\state_name_to_int_signature\\only(state name) != 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    state\\rule := "a name declared by `::` is the signature as a value"
                    return: 0
                # the name of a Structure where a value is due stands for its contents in round brackets (grammar 3.7; LMX_semantics 6.2.1)
                if: seen = 0
''', 1), (
        '''                if: seen = 0 && state\\held_name != 0 && state\\wanted = state\\held_name && state\\method = state\\held_method
''', '''                if: seen = 0 && Walk\\state_name_to_int_signature\\only(state state\\wanted) != 0
                    named_key :@LowerText LowerOut\\to_ref_text\\new()
                    if: named_key = 0
                        return: 2
                    wrote :int Walk\\state_signature_value_to_int\\of(state slot named_key)
                    if: wrote = 1
                        wrote := Walk\\state_signature_value_to_int\\emitted(state (cast: (@@) text) named_key)
                    else:
                        wrote := 1
                    LowerOut\\text_to_int\\release(named_key)
                    return: wrote
                if: seen = 0 && state\\held_name != 0 && state\\wanted = state\\held_name && state\\method = state\\held_method
''', 1)])
    edit("interpreter.lm2", [(
        '''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    arrow_name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''', '''                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame || (Printer\\arena_place\\field(arena slot) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena slot) != 0)
                    known_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                    if: known_walking != 0
                        known_key :@LowerText LowerOut\\to_ref_text\\new()
                        if: known_key = 0
                            return: Interpreter\\flows\\memory
                        known :int 0
                        verdict :int -1
                        said_word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                            if: Interpreter\\state_name_to_ref_ref\\visible(state said_word) = 0 && Walk\\state_name_to_int_signature\\only(known_walking said_word) != 0
                                known := Walk\\state_signature_value_to_int\\of(known_walking slot known_key)
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && said_word != 0 && Walk\\lmx_text_to_int\\among(said_word "signature type") != 0
                            asked_cell :@@ (cast: (@@) (cast: (@KernelLmx) slot@)\\storage)
                            placed_here :@@ 0
                            if: Printer\\arena_place\\field(arena asked_cell) = Printer\\field\\atom
                                placed_here := Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena asked_cell))
                            if: placed_here = 0 || placed_here@ = 0
                                known := Walk\\state_signature_value_to_int\\of(known_walking slot known_key)
                            else: if: Printer\\arena_name_word\\equals(arena said_word "signature") != 0
                                # the signature of what a place holds is that of its TYPE; `type(x)` of a place is told by the typed_of branch below
                                held_shape :@KernelLmx Walk\\state_type_to_ref_lmx_signature\\shape(known_walking Printer\\arena_value\\head(arena (cast: (@byte) placed_here@)))
                                if: held_shape != 0
                                    known := 2
                                    if: Walk\\state_signature_canonical_to_int\\written(known_walking held_shape known_key) = 0
                                        known := 1
                        if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && said_word != 0 && Printer\\arena_name_word\\equals(arena said_word "satisfies") != 0
                            verdict := Walk\\state_signature_value_to_int\\satisfied(known_walking slot known_key)
                        signature_of :@KernelLmx 0
                        if: known = 1
                            signature_of := Names\\arena_bytes_count\\intern(arena known_key\\bytes known_key\\used)
                        LowerOut\\text_to_int\\release(known_key)
                        if: known = 2 || verdict = -2
                            return: Interpreter\\state_rule_to_int\\refuse(state "this signature is not interpreted yet")
                        if: known = 1 || verdict >= 0
                            signed_value :@StaticValue state\\answer
                            signed_value\\state := Static\\states\\known
                            signed_value\\negative := 0
                            signed_value\\floating := 0
                            signed_value\\exponent := 0
                            if: known = 1
                                if: signature_of = 0
                                    return: Interpreter\\flows\\memory
                                signed_value\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                                signed_value\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) signature_of))
                            else:
                                signed_value\\type := Literal\\arena_spelled\\system(arena "int")
                                signed_value\\magnitude := (cast: (ulonglong) verdict)
                            return: Interpreter\\flows\\next
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\frame
                    arrow_name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
''', 1), (
        # `type(f)` of a place that holds a signature is that signature
        '''                of_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                marked :@byte Records\\arena_description_source\\write(arena of_type (cast: (@) @described))
''', '''                place_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: place_walking != 0
                    held_signature :@KernelLmx Walk\\state_type_to_ref_lmx_signature\\shape(place_walking described)
                    if: held_signature != 0
                        place_key :@LowerText LowerOut\\to_ref_text\\new()
                        if: place_key = 0
                            return: Interpreter\\flows\\memory
                        if: Walk\\state_signature_canonical_to_int\\written(place_walking held_signature place_key) = 0
                            described := Names\\arena_bytes_count\\intern(arena place_key\\bytes place_key\\used)
                        LowerOut\\text_to_int\\release(place_key)
                        if: described = 0
                            return: Interpreter\\flows\\memory
                        of_signature :@StaticValue state\\answer
                        of_signature\\state := Static\\states\\known
                        of_signature\\negative := 0
                        of_signature\\floating := 0
                        of_signature\\exponent := 0
                        of_signature\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                        of_signature\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) described))
                        return: Interpreter\\flows\\next
                of_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                marked :@byte Records\\arena_description_source\\write(arena of_type (cast: (@) @described))
''', 1)])
