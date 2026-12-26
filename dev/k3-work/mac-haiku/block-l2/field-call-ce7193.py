# apply.py KERNELFOLDER: a method called through a field that holds its address (over 700447ced0, kernel 220; after ../nested-rows/apply.py). Exact lines; each edit must be found the said number of times.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('layout.lm2',[('            natives_sealed :@\n','''            natives_sealed :@
            # the records that the Builder made for the address of a method (`f :@ @(Other\\go)`), a chain of two words {record, next}: the start puts the machine address
            # into each of them after it has bound the rows (kernel/native_rows.lm2 completed); 0 where the graph has none
            aimed_methods :@
            # the least and the greatest entry of the program's functions, where a field of a method was completed; 0 else
            code_from :size_t, code_to :size_t
''')])
edit('arena.lm2',[('                arena\\natives_sealed := 0\n','                arena\\natives_sealed := 0\n                arena\\aimed_methods := 0\n                arena\\code_from := 0U\n                arena\\code_to := 0U\n')])
edit('builder.lm2',[
# a block of code of a language (`L2:`) with a `return:` in it is no method below the level
('"return if else while break continue throws throw catch post test os import"','"return if else while break continue throws throw catch post test os import L1 L2 L3"'),
('''            # one Structure, and a path that reaches another Structure than the TYPE names stay the expression they are. 0, or 1 where memory is short
            aimed:
''','''            # one Structure, and a path that reaches another Structure than the TYPE names stay the expression they are. 0, or 1 where memory is short
            # A bare `@` over the path of a method, `f :@ @(Other\\go)`, becomes a pointer record as well (LMX_blog/2026-12-25-builder-computes-static-addresses.md): it holds the
            # method's node, and is listed in the arena, so that the start of a program gives it the method's machine address (CALL-THROUGH-A-FIELD-20261225.md)
            aimed:
'''),
('''                if: word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0
                    return: 0
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
''','''                bare :int (cast: (int) (word = 0 && Printer\\arena_place\\field(arena cells + 1U) = Printer\\field\\atom && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + 1U) "@") != 0))
                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
                # the value: the Frame `@` over one name, or over the path of several steps `@(a\\b)`
'''),
('''                # the TYPE `@T` names the Structure that the path reaches, by the same levels
''','''                # the same where the TYPE names a signature, `f :@S @(Other\\go)`, `S :: @Shape`: a group with a `return:`, by its own name or by its alias, over the path of a method
                method_type :@KernelLmx 0
                if: bare != 0
                    if: reached = 0
                        return: 0
                    method_type := Types\\arena_to_ref_lmx\\pointer(arena)
                else:
                    if: reached != 0
                        told_signature :int 0
                        signature :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 word @told_signature)
                        if: signature = 0
                            signature := Builder\\arena_level_name_to_ref_lmx\\signed(arena structure word)
                        if: signature != 0 && signature != reached && Builder\\arena_level_name_to_ref_lmx\\answers(arena signature 0) != 0
                            signed_row :@KernelLmx Types\\arena_family_bytes_alignment_target_shape_requirements_template_rank\\intern(arena Types\\arena_to_ref_lmx\\structure(arena) sizeof(KernelLmx) sys.alignof(KernelLmx) signature 0 0 0 0)
                            if: signed_row = 0
                                return: 1
                            method_type := Builder\\arena_type_count\\pointers(arena signed_row 1U 0)
                            if: method_type = 0
                                return: 1
                if: method_type != 0
                    reached_at :@ (cast: (@) reached)
                    if: (UnitDeclarations\\arena_slot_to_int\\is_method(arena @reached_at) = 0 && Builder\\arena_level_to_int\\acts(arena reached) = 0) || Builder\\arena_level_to_int\\holds_method(arena reached) != 0
                        return: 0
                    method_at :@KernelLmx reached
                    method_record :@byte Records\\arena_description_source\\write(arena method_type (cast: (@) @method_at))
                    link :@@ (cast: (@@) Arena\\arena_count_alignment\\allocate(arena 2U * sizeof(@) sys.alignof(@)))
                    if: method_record = 0 || link = 0
                        return: 1
                    link[0] := (cast: (@) method_record)
                    link[1] := arena\\aimed_methods
                    arena\\aimed_methods := (cast: (@) link)
                    slot@ := (cast: (@) method_record)
                    return: Names\\arena_slot_record\\rename(arena slot declared)
                # the TYPE `@T` names the Structure that the path reaches, by the same levels
''')])
edit('native_rows.lm2',[('''        source_destination_from_to_to_int:
''','''        arena:
            arena :@KernelArena
            return: int
            # THE FIELDS THAT HOLD THE ADDRESS OF A METHOD: each record that the Builder listed takes the method's machine address where the program has its machine code, so that
            # `@(Other\\go)` is one value wherever it is written; a method without machine code keeps its node, which only the interpreter calls. Asked once, after the rows are bound
            completed:
                link :@@ (cast: (@@) arena\\aimed_methods)
                # where the functions of the program lie, for the test of an address (address_to_int standing)
                if: link != 0
                    kernel :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_native_rows)
                    kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                    program :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_program_rows)
                    total :size_t kernel_count + ((cast: (@size_t) c.lm_program_row_count))@
                    at :size_t 0U
                    while: at < total
                        row :@c.lm_native_row kernel + at
                        if: at >= kernel_count
                            row := program + (at - kernel_count)
                        entry :size_t (cast: (size_t) (cast: (uintptr_t) row\\entry))
                        if: entry != 0U && (arena\\code_from = 0U || entry < arena\\code_from)
                            arena\\code_from := entry
                        if: entry > arena\\code_to
                            arena\\code_to := entry
                        at := at + 1U
                while: link != 0
                    place :@@ (cast: (@@) link[0])
                    code :@ Interpreter\\arena_method_to_ref\\fielded(arena (cast: (@KernelLmx) place[0]))
                    if: code != 0
                        place[0] := code
                    link := (cast: (@@) link[1])
                arena\\aimed_methods := 0
                return: 0
        ---
        source_destination_from_to_to_int:
''')])
edit('stub.lm2',[('''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
''','''                NativeRows\\arena_root_from_to_to_int\\bound(arena root bound_already length(root) system_items)
                NativeRows\\arena\\completed(arena)
''')])
# STEP 3: THE CALL BY THE PATH
edit('layout.lm2',[('            piece_calls :int\n','''            piece_calls :int
            # a call through a field that holds the address of a method: the cell of the field and its owner, beside `callee`, the method written there; the methods that are called so, each
            # with a group `lm_field_N` of the unit, and the typedefs of their signatures
            called_field :@@
            called_owner :@KernelLmx
            # the Model of the pointer that the path of the call begins with, `p\\f(args)`; 0 where the path names the field's Structure itself
            called_model :@KernelLmx
            # the pointer TYPE of the signature of the field and the method written in it, where the field is `f :@S`; through_text: 1 where through_call writes the actuals alone
            called_shape :@KernelLmx, called_method :@KernelLmx
            through_text :int
            # the left side of the assignment that is written: a place to store into, not a value to read
            left_slot :@@
            field_methods :@@
            # how many inputs the helper of each takes behind the word of the field
            field_inputs :@size_t
            field_count :size_t, field_room :size_t
            field_shapes :@LowerText
''')])
edit('unit.lm2',[('                state\\piece_calls := 0\n','''                state\\piece_calls := 0
                state\\called_field := 0
                state\\called_owner := 0
                state\\called_model := 0
                state\\called_shape := 0
                state\\called_method := 0
                state\\through_text := 0
                state\\left_slot := 0
                state\\field_methods := 0
                state\\field_inputs := 0
                state\\field_count := 0U
                state\\field_room := 0U
                state\\field_shapes := 0
'''),
('''                if: outcome = 0 && declarations != 0 && state\\protos != 0 && state\\protos\\used != 0U
''','''                if: outcome = 0 && declarations != 0 && state\\field_shapes != 0 && LowerOut\\text_bytes_count_to_int\\add(declarations state\\field_shapes\\bytes state\\field_shapes\\used) != 0
                    outcome := 2
                if: outcome = 0 && declarations != 0 && state\\protos != 0 && state\\protos\\used != 0U
''')])
edit('native_rows.lm2',[('''        arena:
            arena :@KernelArena
            return: int
            # THE FIELDS THAT HOLD''','''        address_to_int:
            address :@
            return: int
            # A CALL THROUGH A FIELD THAT HOLDS ANOTHER ADDRESS than the method written in its declaration (a store has changed it): a method that has no machine code is a node of the
            # graph and is never jumped into. 0 where the address may be called as code; the program stops by words where it is none
            standing:
                if: address = 0
                    Platform\\text\\abort("a call through a field that holds no method")
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                # inside the functions of the program: code, by two comparisons; anything else is asked of the arena
                if: arena != 0 && arena\\code_from != 0U && (cast: (size_t) (cast: (uintptr_t) address)) >= arena\\code_from && (cast: (size_t) (cast: (uintptr_t) address)) <= arena\\code_to
                    return: 0
                if: arena != 0 && Arena\\arena_address\\held_value(arena (cast: (@byte) address)) != 0
                    Platform\\text\\abort("a call through a field of a method that has no machine code in this program is not written yet for compiled code")
                return: 0
        ---
        arena:
            arena :@KernelArena
            return: int
            # THE FIELDS THAT HOLD''')])
edit('walk.lm2',[
('''                out\\path_cell := 0
                out\\path_owner := 0
                state\\callee := 0
                asked :c.CellAsked sys.c\\zero(c.CellAsked)
''','''                out\\path_cell := 0
                out\\path_owner := 0
                state\\callee := 0
                state\\called_field := 0
                field_cell :@@ 0
                field_owner :@KernelLmx 0
                field_model :@KernelLmx 0
                field_shape :@KernelLmx 0
                field_method :@KernelLmx 0
                asked :c.CellAsked sys.c\\zero(c.CellAsked)
'''),
('''                through :int 0
                if: state\\named != 1
''','''                through :int 0
                # A FIELD THAT HOLDS THE ADDRESS OF A METHOD, `Model\\f(args)`: the inputs, the labels, the result and the failures are those of the method written in its declaration; what is called is what
                # the field holds when the call is reached (CALL-THROUGH-A-FIELD-20261225.md). A place of the method's own group is an input and stays one
                if: state\\named != 1 && state\\flat != 0 && group != state\\group
                    # the look at the group's fields counts what it meets: the count of the methods of the name stays as it was
                    counted_named :int state\\named
                    aimed :@KernelLmx Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state group name @field_cell)
                    state\\named := counted_named
                    if: aimed != 0
                        field_owner := group
                        callee := aimed
                        chosen := aimed
                        field_shape := state\\called_shape
                        field_method := aimed
                        if: field_shape != 0
                            # by the signature: as a call through a variable of it
                            through := 1
                            state\\found := field_shape
                        else:
                            group := Walk\\method_group_to_ref_lmx\\of(state aimed)
                        state\\named := 1
                    else:
                        # «call syntax requires a callable target» (html/LMX_semantics :452): a field of a number holds no method
                        met_field :c.NameHit sys.c\\zero(c.NameHit)
                        met_field\\level := 2
                        state\\wanted := name
                        state\\found := 0
                        Walk\\state_container_limit_into_to_int\\scan(state group (cast: (size_t) -1) @met_field)
                        state\\wanted := name
                        state\\named := counted_named
                        if: met_field\\hits = 1 && met_field\\unknown = 0 && met_field\\type != 0 && Walk\\arena_type_to_int\\number(arena met_field\\type) != 0
                            return: Walk\\state_rule_to_int\\refuse(state "the name is no method and no place that holds one")
                if: state\\named != 1
'''),
('''                state\\callee := callee
                state\\call_bound := bound
                if: through != 0
''','''                state\\callee := callee
                state\\called_field := field_cell
                state\\called_owner := field_owner
                state\\called_model := field_model
                state\\called_shape := field_shape
                state\\called_method := field_method
                state\\call_bound := bound
                if: through != 0
'''),
('''        state_entry_to_int:
            state :@WalkState
            method :@KernelLmx
            return: int
''','''        state_holder_name_cell_to_ref_lmx:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            cell :@@@
            return: @KernelLmx
            # the method whose address is written in the declaration of the field name of holder, `f :@ @(Other\\go)`: the Builder has made the field a pointer record that holds the method's node; the
            # field's cell in cell. 0 where the field is none such
            aimed:
                arena :@KernelArena state\\arena
                cell@ := 0
                state\\wanted := name
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state holder (cast: (size_t) -1) @met)
                state\\wanted := name
                if: met\\hits != 1 || met\\unknown != 0 || met\\cell = 0
                    return: 0
                if: Printer\\arena_place\\field(arena met\\cell) != Printer\\field\\record
                    return: 0
                value :@byte (cast: (@byte) (met\\cell)@)
                # a bare `@`, or a pointer to a signature: the field of a signature is called by its labels (state called_shape)
                state\\called_shape := 0
                its_type :@KernelLmx Records\\value\\type_of(value)
                if: its_type != Types\\arena_to_ref_lmx\\pointer(arena)
                    if: its_type = 0 || Walk\\arena_type_to_int\\pointer(arena its_type) = 0
                        return: 0
                    signature_type :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena its_type)
                    if: signature_type = 0
                        return: 0
                    signature_fields :@KernelTypeFields (cast: (@KernelTypeFields) signature_type\\storage)
                    if: signature_fields = 0 || signature_fields\\family != Types\\arena_to_ref_lmx\\structure(arena)
                        return: 0
                    if: Walk\\state_group_to_int\\declares_result(state (cast: (@KernelLmx) (signature_fields\\target)@)) = 0
                        return: 0
                    state\\called_shape := its_type
                held :@ ((cast: (@@) value))[0]
                if: held = 0 || Arena\\arena_address\\held_value(arena (cast: (@byte) held)) = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                method :@KernelLmx (cast: (@KernelLmx) held)
                if: Walk\\state_slot_to_int\\callable(state (cast: (@@) @method)) = 0
                    return: 0
                cell@ := met\\cell
                return: method
        ---
        state_method_number_to_int:
            state :@WalkState
            method :@KernelLmx
            number :@size_t
            return: int
            # THE GROUP OF THE UNIT THAT CALLS THROUGH A FIELD, one for each method written in such a field and called: `lm_field_N`, its method `call`, whose inputs are the word of the field and the
            # inputs of the method. The word is compared with the address of the written method; another one is asked for before the jump. 0 written (its number in number), 1 refused, 2 memory
            helper:
                arena :@KernelArena state\\arena
                at :size_t 0U
                while: at < state\\field_count
                    if: (cast: (@byte) state\\field_methods[at]) = (cast: (@byte) method)
                        number@ := at
                        return: 0
                    at := at + 1U
                if: state\\field_count >= state\\field_room
                    room :size_t state\\field_room * 2U + 16U
                    wide :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\field_methods) state\\field_count * sizeof(@) room * sizeof(@))
                    if: wide = 0
                        return: 2
                    counts :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\field_inputs) state\\field_count * sizeof(size_t) room * sizeof(size_t))
                    if: counts = 0
                        return: 2
                    state\\field_methods := (cast: (@@) wide)
                    state\\field_inputs := (cast: (@size_t) counts)
                    state\\field_room := room
                number@ := state\\field_count
                group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state method)
                module :@KernelLmx group
                while: module != 0 && module\\parent != 0 && Walk\\arena_rooted_to_int\\module_level(arena module) = 0
                    module := module\\parent
                header :@LowerText LowerOut\\to_ref_text\\new()
                made :@LowerText LowerOut\\to_ref_text\\new()
                sink :@LowerText LowerOut\\to_ref_text\\new()
                if: state\\field_shapes = 0
                    state\\field_shapes := LowerOut\\to_ref_text\\new()
                shapes :@LowerText state\\field_shapes
                if: module = 0 || header = 0 || made = 0 || sink = 0 || shapes = 0
                    return: 2
                headed :int Walk\\state_holder_text_to_int\\own(state group header 0U)
                if: headed != 0
                    return: headed
                # the places of a failure stand behind the inputs, as in the function of the method itself
                if: Walk\\state_holder_to_int_faults\\any(state group) != 0
                    if: LowerOut\\text_word_to_int\\add(header "lm_f :@size_t\\n") != 0
                        return: 2
                    valued :int Walk\\state_group_text_to_int_values\\formals(state group header)
                    if: valued != 0
                        return: valued
                inputs :@LowerText LowerOut\\to_ref_text\\new()
                if: inputs = 0
                    return: 2
                # the typedef, and the names of the inputs for the call, from the lines of the header, `name :TYPE` each and `return: TYPE`
                if: LowerOut\\text_word_to_int\\add(shapes "fnptr: lm_field_shape_") != 0 || LowerOut\\text_number_to_int\\write(shapes number@) != 0 || LowerOut\\text_word_to_int\\add(shapes " (") != 0
                    return: 2
                call :@LowerText LowerOut\\to_ref_text\\new()
                if: call = 0
                    return: 2
                size_t: line := 0U, given := 0U, result_from := 0U, result_to := 0U
                while: line < header\\used
                    stop :size_t line
                    while: stop < header\\used && header\\bytes[stop] != '\\n'
                        stop := stop + 1U
                    from :size_t line
                    while: from < stop && header\\bytes[from] = ' '
                        from := from + 1U
                    if: stop - from > 8U && Memory\\left_right_count\\compare(header\\bytes + from "return: " 8U) = 0
                        result_from := from + 8U
                        result_to := stop
                    else:
                        if: from < stop
                            name_to :size_t from
                            while: name_to < stop && header\\bytes[name_to] != ' '
                                name_to := name_to + 1U
                            if: given != 0U && (LowerOut\\text_word_to_int\\add(shapes "; ") != 0 || LowerOut\\text_word_to_int\\add(call ", ") != 0)
                                return: 2
                            if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + from stop - from) != 0 || LowerOut\\text_bytes_count_to_int\\add(call header\\bytes + from name_to - from) != 0
                                return: 2
                            given := given + 1U
                            if: LowerOut\\text_bytes_count_to_int\\add(inputs header\\bytes + from stop - from) != 0 || LowerOut\\text_char_to_int\\put(inputs '\\n') != 0
                                return: 2
                    line := stop + 1U
                state\\field_inputs[number@] := given
                if: LowerOut\\text_word_to_int\\add(shapes ") ") != 0
                    return: 2
                if: result_to = 0U
                    if: LowerOut\\text_word_to_int\\add(shapes "void\\n") != 0
                        return: 2
                else:
                    if: LowerOut\\text_bytes_count_to_int\\add(shapes header\\bytes + result_from result_to - result_from) != 0 || LowerOut\\text_char_to_int\\put(shapes '\\n') != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(made "call:\\n    lm_sent :lm_field_shape_") != 0 || LowerOut\\text_number_to_int\\write(made number@) != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(made " (cast: (lm_field_shape_") != 0 || LowerOut\\text_number_to_int\\write(made number@) != 0 || LowerOut\\text_word_to_int\\add(made ") lm_place)\\n    if: lm_place != (cast: (@) @") != 0
                    return: 2
                kept_callee :@KernelLmx state\\callee
                state\\callee := method
                addressed :int Walk\\state_text_to_int\\method_address(state made)
                if: addressed != 0
                    return: addressed
                if: LowerOut\\text_word_to_int\\add(made ")\\n        ") != 0
                    return: 2
                state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "NativeRows" "address_to_int" "standing")
                if: state\\callee = 0
                    return: Walk\\state_form_to_int\\note(state "the kernel holds no NativeRows\\\\address_to_int\\\\standing" 0)
                if: Walk\\state_slot_text_to_int\\named_path(state 0 made) != 0 || LowerOut\\text_word_to_int\\add(made "(lm_place)\\n    ") != 0
                    return: 2
                state\\callee := kept_callee
                if: result_to != 0U && LowerOut\\text_word_to_int\\add(made "return: ") != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(made "lm_sent(") != 0 || LowerOut\\text_bytes_count_to_int\\add(made call\\bytes call\\used) != 0 || LowerOut\\text_word_to_int\\add(made ")\\n") != 0
                    return: 2
                if: Walk\\state_module_text_to_int\\printed(state module sink) != 0 || LowerOut\\text_word_to_int\\add(sink ":\\n    lm_field_") != 0 || LowerOut\\text_number_to_int\\write(sink number@) != 0
                    return: 2
                if: LowerOut\\text_word_to_int\\add(sink ":\\n        lm_place :@\\n") != 0
                    return: 2
                if: result_to != 0U && (LowerOut\\text_word_to_int\\add(inputs "return: ") != 0 || LowerOut\\text_bytes_count_to_int\\add(inputs header\\bytes + result_from result_to - result_from) != 0 || LowerOut\\text_char_to_int\\put(inputs '\\n') != 0)
                    return: 2
                UnitText\\unit_text_to_int\\lines(sink inputs\\bytes inputs\\used 8U)
                LowerOut\\text_to_int\\release(inputs)
                UnitText\\unit_text_to_int\\lines(sink made\\bytes made\\used 8U)
                LowerOut\\text_to_int\\release(header)
                LowerOut\\text_to_int\\release(made)
                LowerOut\\text_to_int\\release(call)
                if: state\\piece_count = state\\piece_room
                    wider :size_t state\\piece_room * 2U + 8U
                    texts :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\piece_texts) state\\piece_count * sizeof(@) wider * sizeof(@))
                    modules :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\piece_modules) state\\piece_count * sizeof(@) wider * sizeof(@))
                    if: texts = 0 || modules = 0
                        return: 2
                    state\\piece_texts := (cast: (@@) texts)
                    state\\piece_modules := (cast: (@@) modules)
                    state\\piece_room := wider
                state\\piece_texts[state\\piece_count] := (cast: (@) sink)
                state\\piece_modules[state\\piece_count] := (cast: (@) module)
                state\\piece_count := state\\piece_count + 1U
                # only a helper that is written whole counts as written
                state\\field_methods[state\\field_count] := (cast: (@) method)
                state\\field_count := state\\field_count + 1U
                return: 0
        ---
        state_entry_to_int:
            state :@WalkState
            method :@KernelLmx
            return: int
'''),
('''                state\\callee := 0
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
                state\\top := state\\top - 1U
                if: outcome != 0 || state\\callee = 0
                    return: Walk\\state_form_to_int\\note(state "call_target" "A call whose target is not set here is not written yet.")
''','''                state\\callee := 0
                state\\called_field := 0
                outcome :int Walk\\state_slot_out_to_int\\type(state slot cell)
                state\\top := state\\top - 1U
                if: outcome != 0 || (state\\callee = 0 && state\\called_field = 0)
                    return: Walk\\state_form_to_int\\note(state "call_target" "A call whose target is not set here is not written yet.")
                if: state\\called_field != 0
                    field_shape :@KernelLmx state\\called_shape
                    if: field_shape != 0
                        state\\callee := state\\called_method
                    field_cell :@@ state\\called_field
                    field_owner :@KernelLmx state\\called_owner
                    field_model :@KernelLmx state\\called_model
                    written :@KernelLmx state\\callee
                    state\\called_field := 0
                    # an operand that is a pointer takes a cast of its TYPE in front, and a step goes on from the result: neither is written here
                    if: after != 0U || (want_cast != 0 && Walk\\arena_type_to_int\\pointer(arena Walk\\state_group_to_ref_lmx\\result(state Walk\\method_group_to_ref_lmx\\of(state written))) != 0)
                        return: Walk\\state_form_to_int\\note(state "a step after a call through a field that holds a method" 0)
                    number :size_t 0U
                    helped :int Walk\\state_method_number_to_int\\helper(state written @number)
                    if: helped != 0
                        return: helped
                    given :@LowerText LowerOut\\to_ref_text\\new()
                    if: given = 0
                        return: 2
                    state\\callee := written
                    actuals :int 0
                    if: field_shape != 0
                        state\\found := field_shape
                        state\\through_text := 1
                        actuals := Walk\\state_slot_text_to_int\\through_call(state frame given)
                        state\\through_text := 0
                    else:
                        actuals := Walk\\state_slot_text_to_int\\emit(state frame given)
                    if: actuals != 0
                        return: actuals
                    module :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state written)
                    while: module != 0 && module\\parent != 0 && Walk\\arena_rooted_to_int\\module_level(arena module) = 0
                        module := module\\parent
                    # the actuals that the call hands beside the inputs, a place of an owner above the method among them, are no part of what a field's address takes
                    size_t: written_at := 1U, handed := 0U, open := 0U
                    quote :char 0
                    while: written_at < given\\used
                        one :char given\\bytes[written_at]
                        if: quote != 0
                            if: one = 92
                                written_at := written_at + 1U
                            if: one = quote
                                quote := 0
                        else:
                            if: one = 34 || one = 39
                                quote := one
                            if: one = '(' || one = '['
                                open := open + 1U
                            if: (one = ')' || one = ']') && open != 0U
                                open := open - 1U
                            if: handed = 0U && one != ')' && one != ' '
                                handed := 1U
                            if: one = ',' && open = 0U
                                handed := handed + 1U
                        written_at := written_at + 1U
                    if: handed != state\\field_inputs[number]
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) written))
                        if: field_shape != 0
                            return: Walk\\state_form_to_int\\note(state "a field of a signature that holds a method of other inputs, or one that declares failures" 0)
                        return: Walk\\state_form_to_int\\note(state "a call through a field of a method that takes a place of an owner above it" 0)
                    # the C name of the helper, by its path, as an entry's is made
                    path :@LowerText LowerOut\\to_ref_text\\new()
                    if: path = 0 || Walk\\state_module_text_to_int\\printed(state module path) != 0 || LowerOut\\text_word_to_int\\add(path "\\\\lm_field_") != 0 || LowerOut\\text_number_to_int\\write(path number) != 0 || LowerOut\\text_word_to_int\\add(path "\\\\call") != 0
                        return: 2
                    c_name :@char L1CName\\name(0, 0U, 0U, path\\bytes, path\\used)
                    LowerOut\\text_to_int\\release(path)
                    if: c_name = 0
                        return: 2
                    named_so :int (cast: (int) (LowerOut\\text_word_to_int\\add(text c_name) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0))
                    Memory\\address\\free(c_name)
                    if: named_so != 0
                        return: 2
                    state\\graph_type := Types\\arena_to_ref_lmx\\pointer(arena)
                    placed :int 0
                    if: field_model != 0
                        # the place is that of the Structure the pointer points at now
                        if: length(holder) != 2U
                            return: Walk\\state_form_to_int\\note(state "a call through a field behind a pointer that stands deeper in a path" 0)
                        placed := Walk\\state_slot_owner_text_to_int\\pointed_field(state slot field_model text)
                    else:
                        placed := Walk\\state_owner_leaf_text_to_int\\graph_place(state field_owner field_cell text)
                    if: placed != 0
                        return: placed
                    if: given\\used > 2U && LowerOut\\text_word_to_int\\add(text ", ") != 0
                        return: 2
                    if: LowerOut\\text_bytes_count_to_int\\add(text given\\bytes + 1U given\\used - 1U) != 0
                        return: 2
                    LowerOut\\text_to_int\\release(given)
                    state\\callee := written
                    return: 0
''')])
edit('walk.lm2',[('''        state_text_to_int:
            state :@WalkState
            text :@LowerText
            return: int
''','''        state_text_to_int:
            state :@WalkState
            text :@LowerText
            return: int
            # the C name of the method in state callee where its ADDRESS is written: its own, or that of its entry where it takes the pointer to the graph; the work list takes it. 0, or 2
            method_address:
                if: Walk\\state_entry_to_int\\kept(state state\\callee) != 0
                    if: Walk\\state_to_int\\reached(state) != 0
                        return: 2
                    return: Walk\\state_entry_text_to_int\\name(state state\\callee text)
                named_from :size_t text\\used
                named_ref :int Walk\\state_slot_text_to_int\\named_path(state 0 text)
                marked_at :size_t named_from
                while: named_ref = 0 && marked_at < text\\used && text\\bytes[marked_at] != '\\001'
                    marked_at := marked_at + 1U
                if: named_ref = 0 && marked_at + 1U < text\\used && text\\bytes[marked_at + 1U] >= '0' && text\\bytes[marked_at + 1U] <= '9'
                    if: Walk\\state_entry_to_int\\address(state state\\callee) != 0 || LowerOut\\text_char_to_int\\put(text '\\001') != 0 || LowerOut\\text_char_to_int\\put(text 'A') != 0
                        return: 2
                    if: LowerOut\\text_number_to_int\\write(text marked_at - named_from) != 0 || LowerOut\\text_char_to_int\\put(text '\\002') != 0
                        return: 2
                    if: Walk\\state_entry_text_to_int\\name(state state\\callee text) != 0 || LowerOut\\text_char_to_int\\put(text '\\001') != 0
                        return: 2
                return: named_ref
''')])
# what a group NEEDS of an owner's places is what its code names: the name of its own method is a declaration there, and a name of C behind `c.` is no name of LMX. (A group that has a method
# of the place's name may still hand the place on to those it calls, so the shadowing itself stays as it is: parser_random.)
edit('walk.lm2',[('''                    cell_name :@KernelLmx Names\\arena_slot\\lookup(arena here)
                    if: cell_name != 0 && Printer\\arena_name\\composite(arena cell_name) = 0 && length(cell_name) != 0U
                        chars :@char (cast: (@char) cell_name\\storage)
                        size :size_t length(cell_name)
                        start :size_t 0U
''','''                    cell_name :@KernelLmx Names\\arena_slot\\lookup(arena here)
                    if: cell_name != 0 && Printer\\arena_name\\composite(arena cell_name) = 0 && length(cell_name) != 0U
                        chars :@char (cast: (@char) cell_name\\storage)
                        size :size_t length(cell_name)
                        start :size_t 0U
                        if: CDoor\\arena_name_to_int\\door(arena cell_name) != 0 || (depth = 1U && Printer\\arena_place\\field(arena here) = Printer\\field\\frame && UnitDeclarations\\arena_slot_to_int\\is_method(arena here) != 0)
                            start := size
''')])
edit('interpreter.lm2',[('''        # the machine code of a method of the source, where the running program holds it compiled and its C function takes nothing beside the values of its signature; 0 where it does not
        arena_method_to_ref:
            arena :@KernelArena
            method :@KernelLmx
            return: @
''','''        # the machine code of a method of the source, where the running program holds it compiled and its C function takes nothing beside the values of its signature; 0 where it does not
        arena_method_to_ref:
            arena :@KernelArena
            method :@KernelLmx
            return: @
            # the same for a field that is called by its path (kernel/native_rows.lm2 completed): the function of a method that declares failures has their places behind its inputs, and the call
            # gives them
            fielded:
                code :@ coded()
                if: code != 0
                    return: code
                held :@KernelLmx Tables\\arena_key\\native(arena method)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena) || length(held) != 1U
                    return: 0
                cells :@@ (cast: (@@) held\\storage)
                its_label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                if: its_label = 0 || Printer\\arena_name_word\\equals(arena its_label "row") = 0
                    return: 0
                number :size_t ((cast: (@size_t) cells[0]))@
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                rows :@KernelNativeRow (cast: (@KernelNativeRow) c.lm_native_rows)
                if: number >= kernel_count
                    number := number - kernel_count
                    if: number >= ((cast: (@size_t) c.lm_program_row_count))@
                        return: 0
                    rows := (cast: (@KernelNativeRow) c.lm_program_rows)
                row :@KernelNativeRow rows + number
                if: row\\takes != 4U
                    return: 0
                return: row\\entry
''')])
# STEP 5: THE INTERPRETER
edit('builder.lm2',[('''                    arena\\aimed_methods := (cast: (@) link)
                    slot@ := (cast: (@) method_record)
''','''                    arena\\aimed_methods := (cast: (@) link)
                    slot@ := (cast: (@) method_record)
                    # the method written in the declaration stays known by the field's record, whatever is stored there later: its inputs give the labels of a call (CALL-THROUGH-A-FIELD-20261225.md)
                    written_in :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
                    field_name :@KernelLmx Names\\arena_bytes_count\\intern(arena "field" 5U)
                    if: written_in = 0 || field_name = 0
                        return: 1
                    written_cells :@@ (cast: (@@) written_in\\storage)
                    written_cells[0] := (cast: (@) Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\pointer(arena) (cast: (@) @method_at)))
                    if: written_cells[0] = 0 || Names\\arena_slot_record\\rename(arena written_cells field_name) != 0 || Tables\\arena_key_value\\native(arena (cast: (@) method_record) written_in) != 0
                        return: 1
''')])
edit('native_rows.lm2',[('''        address_to_int:
            address :@
            return: int
            # A CALL THROUGH A FIELD''','''        arena_address_to_ref_lmx:
            arena :@KernelArena
            address :@
            return: @KernelLmx
            # the method written in the declaration of the field whose record stands at address; 0 where it is no such record
            declared:
                row :@KernelLmx Tables\\arena_key\\native(arena address)
                if: row = 0 || Records\\value\\type_of((cast: (@byte) row)) != Types\\arena_to_ref_lmx\\structure(arena) || length(row) != 1U
                    return: 0
                cells :@@ (cast: (@@) row\\storage)
                label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                if: label = 0 || Printer\\arena_name_word\\equals(arena label "field") = 0
                    return: 0
                return: (cast: (@KernelLmx) ((cast: (@@) cells[0]))[0])
            # the method whose machine code stands at address: the row that holds it, and the method that this row is bound to; 0 where the program has no such row
            coded:
                kernel :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_native_rows)
                kernel_count :size_t ((cast: (@size_t) c.lm_native_row_count))@
                program :@c.lm_native_row (cast: (@c.lm_native_row) c.lm_program_rows)
                total :size_t kernel_count + ((cast: (@size_t) c.lm_program_row_count))@
                at :size_t 0U
                found :size_t total
                while: at < total && found = total
                    row :@c.lm_native_row kernel + at
                    if: at >= kernel_count
                        row := program + (at - kernel_count)
                    if: (cast: (@) row\\entry) = address || (cast: (@) row\\address) = address
                        found := at
                    at := at + 1U
                if: found = total || arena = 0 || arena\\root = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                bound :@KernelLmx (cast: (@KernelLmx) (roots\\native)@)
                while: bound != 0
                    fields :@KernelAssociationFields (cast: (@KernelAssociationFields) bound\\storage)
                    held :@KernelLmx (cast: (@KernelLmx) fields\\value)
                    if: held != 0 && length(held) = 1U && held\\storage != 0
                        cells :@@ (cast: (@@) held\\storage)
                        label :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                        if: label != 0 && Printer\\arena_name_word\\equals(arena label "row") != 0 && ((cast: (@size_t) cells[0]))@ = found
                            return: (cast: (@KernelLmx) (fields\\key)@)
                    bound := (cast: (@KernelLmx) (fields\\next)@)
                return: 0
        ---
        address_to_int:
            address :@
            return: int
            # A CALL THROUGH A FIELD''')])
edit('interpreter.lm2',[('''                    if: base != 0 && counted_call = 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))
''','''                    if: base != 0 && counted_call = 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))
                    # A FIELD THAT HOLDS THE ADDRESS OF A METHOD, `Model\\f(args)`: what it holds now is called, the labels are those of the method written in its declaration
                    # (CALL-THROUGH-A-FIELD-20261225.md). The address is the machine code of the method, or its node where the program has none
                    field_base :@KernelLmx base
                    # `p\\f(args)`: the field of the Structure that p points at now
                    if: base = 0 && counted_call = 0 && length(holder) = 2U
                        pointer_at :@@ Interpreter\\state_name_to_ref_ref\\visible(state start)
                        if: pointer_at != 0 && pointer_at@ != 0 && Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of((cast: (@byte) pointer_at@))) != 0
                            aimed_at :@byte (cast: (@byte) ((cast: (@@) pointer_at@))[0])
                            if: aimed_at != 0 && Arena\\arena_address\\held_value(arena aimed_at) != 0 && Records\\value\\type_of(aimed_at) = Types\\arena_to_ref_lmx\\structure(arena)
                                field_base := (cast: (@KernelLmx) aimed_at)
                    if: callee = 0 && field_base != 0 && counted_call = 0
                        field_name :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                        field_cells :@@ (cast: (@@) field_base\\storage)
                        field_at :size_t 0U
                        place :@@ 0
                        while: field_at < length(field_base) && place = 0
                            if: Names\\arena_slot\\lookup(arena field_cells + field_at) = field_name && Printer\\arena_place\\field(arena field_cells + field_at) = Printer\\field\\record
                                place := field_cells + field_at
                            field_at := field_at + 1U
                        field_signature :@KernelLmx 0
                        if: place != 0
                            field_signature := Interpreter\\state_type_to_ref_lmx_record\\signature(state Records\\value\\type_of((cast: (@byte) place@)))
                        if: place != 0 && (field_signature != 0 || Records\\value\\type_of((cast: (@byte) place@)) = Types\\arena_to_ref_lmx\\pointer(arena))
                            address :@byte (cast: (@byte) ((cast: (@@) place@))[0])
                            declared :@KernelLmx NativeRows\\arena_address_to_ref_lmx\\declared(arena place@)
                            if: address = 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "a call through a field that holds no method")
                            if: Arena\\arena_address\\held_value(arena address) != 0
                                if: Records\\value\\type_of(address) = Types\\arena_to_ref_lmx\\structure(arena)
                                    callee := (cast: (@KernelLmx) address)
                            else:
                                if: declared != 0 && Interpreter\\arena_method_to_ref\\fielded(arena declared) = (cast: (@) address)
                                    callee := declared
                                else:
                                    callee := NativeRows\\arena_address_to_ref_lmx\\coded(arena (cast: (@) address))
                                    if: callee = 0
                                        return: Interpreter\\state_rule_to_int\\refuse(state "a call through a field of machine code that is no method of this program is not interpreted yet")
                            if: callee != 0 && callee\\parent != 0
                                field_labels :@KernelLmx 0
                                if: declared != 0
                                    field_labels := declared\\parent
                                # `f :@S`: the labels are the signature's
                                if: field_signature != 0
                                    field_labels := field_signature
                                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state callee actuals field_labels)
''')])
edit('interpreter.lm2',[('''                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state type value)
                    if: lost = -1LL
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of a method that has no machine code here cannot go where its TYPE is lost")
''','''                    address :uintptr_t (cast: (uintptr_t) value\\magnitude)
                    # a field declared with the address of a method takes another one: its machine code, or its node where the program has none, which a call through the field asks for
                    if: address != 0U && NativeRows\\arena_address_to_ref_lmx\\declared(arena (cast: (@) record)) != 0
                        given_method :@byte (cast: (@byte) address)
                        if: Arena\\arena_address\\held_value(arena given_method) != 0 && Records\\value\\type_of(given_method) = Types\\arena_to_ref_lmx\\structure(arena)
                            its_code :@ Interpreter\\arena_method_to_ref\\fielded(arena (cast: (@KernelLmx) given_method))
                            if: its_code != 0
                                address := (cast: (uintptr_t) its_code)
                            Memory\\destination_source_count\\copy(record, (cast: (@byte) @address), sizeof(@))
                            return: Interpreter\\flows\\next
                    lost :longlong Interpreter\\state_type_value_to_longlong\\bare(state type value)
                    if: lost = -1LL
                        return: Interpreter\\state_rule_to_int\\refuse(state "the address of a method that has no machine code here cannot go where its TYPE is lost")
''')])
# STEP 4: THE FIELD OF THE STRUCTURE THAT A POINTER POINTS AT, `p\f(args)`: the name and the signature are those of the Model, the place is that of the target
edit('walk.lm2',[('''                if: field != Printer\\field\\frame || out\\container = 0
                    return: Walk\\state_form_to_int\\note(state "path_other" "This kind of path step is not written yet.")
''','''                if: field = Printer\\field\\frame && out\\container = 0 && chosen = 0 && state\\flat != 0 && state\\pathtype != 0
                    pointed :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state state\\pathtype 0)
                    if: pointed != 0 && Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state pointed name @field_cell) != 0
                        field_model := pointed
                        out\\container := pointed
                if: field != Printer\\field\\frame || out\\container = 0
                    return: Walk\\state_form_to_int\\note(state "path_other" "This kind of path step is not written yet.")
''')])
# STEP 6: THE TEXT: a field that holds the machine address of a method is printed by the path of the method, as it was written
edit('writer.lm2',[('''                root :@KernelLmx (state\\forms + 0U)\\node
                if: Arena\\arena_address\\held_value(arena target) = 0
                    return: 2
''','''                root :@KernelLmx (state\\forms + 0U)\\node
                # the machine address of a method in a field declared with one: the text names the method (kernel/native_rows.lm2)
                if: Arena\\arena_address\\held_value(arena target) = 0 && target != 0 && mention = 0
                    if: slot != 0 && NativeRows\\arena_address_to_ref_lmx\\declared(arena slot@) != 0
                        coded_method :@KernelLmx NativeRows\\arena_address_to_ref_lmx\\coded(arena (cast: (@) target))
                        if: coded_method != 0
                            target := (cast: (@) coded_method)
                if: Arena\\arena_address\\held_value(arena target) = 0
                    return: 2
''')])
# a body of stores or of calls of C alone, with no `return:`, is a method as well («A callable is an ordinary Structure selected for execution»)
edit('builder.lm2',[('''            # 1 where a cell of level is a method: a Structure under a name (no statement block, no sign) that has a `return:` of its own
            holds_method:
''','''            # 1 where a cell of level is a store `x := v` or a call of C
            acts:
                acting :@@ (cast: (@@) level\\storage)
                on :size_t 0U
                while: on < length(level)
                    if: Printer\\arena_place\\field(arena acting + on) = Printer\\field\\frame
                        verb :@KernelLmx Names\\arena_slot\\lookup(arena acting + on)
                        if: verb != 0 && (Printer\\arena_name_word\\equals(arena verb ":=") != 0 || CDoor\\arena_name_to_int\\door(arena verb) != 0)
                            return: 1
                    on := on + 1U
                return: 0
            # 1 where a cell of level is a method: a Structure under a name (no statement block, no sign) that has a `return:` of its own
            holds_method:
''')])
# STEP 7: A FIELD OF A NAMED SIGNATURE, `f :@S @(Other\go)`
edit('builder.lm2',[('''            # as only, at level and then at every level above it
            upward:
''','''            # the group with a `return:` that name stands for as an alias at level or above it, `S :: @Shape`, `S :: @(Calls\\body)` (the group of that method): the
            # nearest `::` of the name decides; 0 where there is none, or its right side is none of these
            signed:
                here :@KernelLmx level
                while: here != 0
                    lines :@@ (cast: (@@) here\\storage)
                    line :size_t 0U
                    while: line < length(here)
                        if: Printer\\arena_place\\field(arena lines + line) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena lines + line) "::") != 0
                            pair :@KernelLmx (cast: (@KernelLmx) (lines + line)@)
                            sides :@@ (cast: (@@) pair\\storage)
                            if: length(pair) = 2U && Printer\\arena_place\\field(arena sides) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena sides) = name
                                if: Records\\value\\type_of((cast: (@byte) sides[1])) != Types\\arena_to_ref_lmx\\structure(arena)
                                    return: 0
                                right :@KernelLmx (cast: (@KernelLmx) sides[1])
                                # a signature written where its alias stands has no name of its own, and the text of the program could not spell the TYPE of the record: the field stays as written
                                if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena sides + 1U) "@") = 0
                                    return: 0
                                if: length(right) != 1U
                                    return: 0
                                first :@@ (cast: (@@) right\\storage)
                                count :size_t 1U
                                if: Printer\\arena_place\\field(arena first) = Printer\\field\\frame
                                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena first) "\\\\") = 0
                                        return: 0
                                    path :@KernelLmx (cast: (@KernelLmx) first@)
                                    first := (cast: (@@) path\\storage)
                                    count := length(path)
                                told_met :int 0
                                met :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena here line 0 1 Names\\arena_slot\\lookup(arena first) @told_met)
                                if: told_met != 1
                                    return: 0
                                step :size_t 1U
                                while: met != 0 && step < count
                                    met := Builder\\arena_level_name_to_ref_lmx\\only(arena met Names\\arena_slot\\lookup(arena first + step))
                                    step := step + 1U
                                if: met != 0 && answers(arena met 0) = 0 && met\\parent != 0
                                    met := met\\parent
                                return: met
                        line := line + 1U
                    here := here\\parent
                return: 0
            # level where it has a cell `return:`, as the walk asks it (Walk state_group_to_int declares_result); 0 where it has none
            answers:
                parts :@@ (cast: (@@) level\\storage)
                part :size_t 0U
                while: part < length(level)
                    if: Printer\\arena_place\\field(arena parts + part) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena parts + part) "return") != 0
                        return: level
                    part := part + 1U
                return: 0
            # as only, at level and then at every level above it
            upward:
''')])
edit('walk.lm2',[('''                if: outcome = 0 && (LowerOut\\text_lmx_to_int\\add(text name) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0)
                    outcome := 2
                at :size_t 0U
''','''                # the actuals alone, for the helper of a field (call_text); an actual of its own writes its name
                alone :int state\\through_text
                state\\through_text := 0
                if: outcome = 0 && ((alone = 0 && LowerOut\\text_lmx_to_int\\add(text name) != 0) || LowerOut\\text_char_to_int\\put(text '(') != 0)
                    outcome := 2
                at :size_t 0U
''')])
edit('walk.lm2',[('''                place_type :@KernelLmx state\\graph_type
                place_text :@LowerText state\\graph_text
''','''                # the place of a signature holds an address: no word of C names its TYPE, which the variable that takes it has
                place_type :@KernelLmx Walk\\state_shape_to_ref_lmx\\placed(state state\\graph_type)
                place_text :@LowerText state\\graph_text
'''),
('''        state_holder_name_cell_to_ref_lmx:
''','''        state_shape_to_ref_lmx:
            state :@WalkState
            type :@KernelLmx
            return: @KernelLmx
            # the TYPE that the place of a graph is read and stored by: a bare pointer for a pointer to a signature, any other TYPE as it is
            placed:
                arena :@KernelArena state\\arena
                if: type = 0 || Walk\\arena_type_to_int\\pointer(arena type) = 0
                    return: type
                target :@KernelLmx Walk\\arena_type_to_ref_lmx\\target(arena type)
                if: target = 0 || target\\storage = 0 || Walk\\arena_type_to_int\\pointer(arena target) != 0
                    return: type
                fields :@KernelTypeFields (cast: (@KernelTypeFields) target\\storage)
                if: fields\\family != Types\\arena_to_ref_lmx\\structure(arena) || fields\\target = 0
                    return: type
                shape :@KernelLmx (cast: (@KernelLmx) (fields\\target)@)
                if: shape = 0 || Walk\\state_group_to_int\\declares_result(state shape) = 0
                    return: type
                return: Types\\arena_to_ref_lmx\\pointer(arena)
        ---
        state_holder_name_cell_to_ref_lmx:
''')])
edit('native_rows.lm2',[('''        address_to_int:
            address :@
            return: int
            # A CALL THROUGH A FIELD''','''        address_to_ref:
            address :@
            return: @
            # the address that a field of a signature holds, read into a place that compiled code calls: 0, or code; a method without machine code stops the program by words here
            sent:
                if: address != 0
                    NativeRows\\address_to_int\\standing(address)
                return: address
        ---
        address_to_int:
            address :@
            return: int
            # A CALL THROUGH A FIELD''')])
# the method written in a field is translated, though no code names it: the field holds its machine code
edit('unit.lm2',[('''                # the methods of the work list, and once they are written the entries of the methods whose address is taken where their group has hidden formals, one group each; an entry rea''','''                # the methods written in the fields of the program, `f :@ @(Other\\go)`: no code need name them, and the field takes their machine code
                aimed_link :@@ (cast: (@@) state\\arena\\aimed_methods)
                program_top :@KernelLmx state\\code_root
                while: program_top != 0 && program_top\\parent != 0
                    program_top := program_top\\parent
                while: state\\protos = 0 && aimed_link != 0
                    aimed_record :@@ (cast: (@@) aimed_link[0])
                    aimed_one :@KernelLmx (cast: (@KernelLmx) aimed_record[0])
                    aimed_top :@KernelLmx aimed_one
                    while: aimed_top != 0 && aimed_top\\parent != 0
                        aimed_top := aimed_top\\parent
                    if: aimed_top != 0 && aimed_top = program_top
                        kept_aimed :@KernelLmx state\\callee
                        state\\callee := aimed_one
                        if: Walk\\state_to_int\\reached(state) != 0 || Walk\\state_entry_to_int\\address(state aimed_one) != 0
                            return: 1
                        state\\callee := kept_aimed
                    aimed_link := (cast: (@@) aimed_link[1])
                # the methods of the work list, and once they are written the entries of the methods whose address is taken where their group has hidden formals, one group each; an entry rea''')])
edit('walk.lm2',[('''                        state\\graph_type := graph_cell\\type
                        return: Walk\\state_owner_leaf_text_to_int\\graph_place(state graph_cell\\path_owner graph_cell\\path_cell text)
                    element_value := state\\byvalue
''','''                        state\\graph_type := graph_cell\\type
                        # an address of a signature is read to be called: what is no code stops here (kernel/native_rows.lm2 sent)
                        if: slot != state\\left_slot && Walk\\state_shape_to_ref_lmx\\placed(state graph_cell\\type) != graph_cell\\type
                            read_owner :@KernelLmx graph_cell\\path_owner
                            read_cell :@@ graph_cell\\path_cell
                            kept_sender :@KernelLmx state\\callee
                            state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "NativeRows" "address_to_ref" "sent")
                            if: state\\callee = 0 || Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                                return: 2
                            state\\callee := kept_sender
                            sent_place :int Walk\\state_owner_leaf_text_to_int\\graph_place(state read_owner read_cell text)
                            if: sent_place != 0
                                return: sent_place
                            if: LowerOut\\text_char_to_int\\put(text ')') != 0
                                return: 2
                            return: 0
                        return: Walk\\state_owner_leaf_text_to_int\\graph_place(state graph_cell\\path_owner graph_cell\\path_cell text)
                    element_value := state\\byvalue
''')])
edit('walk.lm2',[('''                    head :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    if: head != 0
                        return: head
                    LowerOut\\text_word_to_int\\add(text " := ")
''','''                    kept_left :@@ state\\left_slot
                    state\\left_slot := inner
                    head :int Walk\\state_slot_indent_text_to_int\\expression(state inner indent text)
                    state\\left_slot := kept_left
                    if: head != 0
                        return: head
                    LowerOut\\text_word_to_int\\add(text " := ")
''')])
edit('walk.lm2',[('''                number :size_t Records\\arena_list_slot_to_size_t\\index(arena model met\\cell)
                field_type :@KernelLmx met\\type
''','''                number :size_t Records\\arena_list_slot_to_size_t\\index(arena model met\\cell)
                field_type :@KernelLmx Walk\\state_shape_to_ref_lmx\\placed(state met\\type)
'''),
('''                        if: pointed_model != 0
                            return: Walk\\state_slot_owner_text_to_int\\pointed_field(state slot pointed_model text)
''','''                        if: pointed_model != 0
                            return: Walk\\state_slot_owner_text_to_int\\pointed_value(state slot pointed_model text)
'''),
('''            # `p\\n` for a pointer p of requirement `@Model` (owner is Model): the record of the field at the Model's index in the target, read as its TYPE; the same text is read, stored into and
''','''            # the same read as a value: the address of a signature is asked for before compiled code may call it (kernel/native_rows.lm2 sent)
            pointed_value:
                arena :@KernelArena state\\arena
                steps :@KernelLmx (cast: (@KernelLmx) slot@)
                state\\wanted := Names\\arena_slot\\lookup(arena (cast: (@@) steps\\storage) + 1U)
                state\\found := 0
                seen :c.NameHit sys.c\\zero(c.NameHit)
                seen\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state owner (cast: (size_t) -1) @seen)
                if: slot = state\\left_slot || seen\\hits != 1 || Walk\\state_shape_to_ref_lmx\\placed(state seen\\type) = seen\\type
                    return: pointed_field()
                kept :@KernelLmx state\\callee
                state\\callee := Walk\\state_text_text_text_to_ref_lmx\\library(state "NativeRows" "address_to_ref" "sent")
                if: state\\callee = 0 || Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := kept
                read :int pointed_field()
                if: read != 0
                    return: read
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                return: 0
            # `p\\n` for a pointer p of requirement `@Model` (owner is Model): the record of the field at the Model's index in the target, read as its TYPE; the same text is read, stored into and
''')])
edit('interpreter.lm2',[('''                        if: Arena\\arena_address\\held_value(arena aimed_method) = 0
                            return: NativeRows\\state_group_address_holder_to_int\\signed(state labels aimed_method actuals)
''','''                        if: Arena\\arena_address\\held_value(arena aimed_method) = 0
                            # the machine code of a method of this program, as a field gives it: the method is called as any other
                            its_method :@KernelLmx NativeRows\\arena_address_to_ref_lmx\\coded(arena (cast: (@) aimed_method))
                            if: its_method != 0
                                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state its_method actuals labels)
                            return: NativeRows\\state_group_address_holder_to_int\\signed(state labels aimed_method actuals)
''')])
# a field of a method in a `const` or `immutable` owner is fixed by the program: its value is written as the name of the function, as it was while the field stayed a declaration
edit('walk.lm2',[('''                constant_name :@KernelLmx 0
                constant_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena place @constant_name)
''','''                fixed_method :@KernelLmx 0
                if: Printer\\arena_place\\field(arena place) = Printer\\field\\record
                    fixed_method := NativeRows\\arena_address_to_ref_lmx\\declared(arena place@)
                if: fixed_method != 0
                    kept_fixed :@KernelLmx state\\callee
                    state\\callee := fixed_method
                    if: LowerOut\\text_word_to_int\\add(text "(@") != 0 || Walk\\state_text_to_int\\method_address(state text) != 0 || LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    state\\callee := kept_fixed
                    return: 1
                constant_name :@KernelLmx 0
                constant_head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena place @constant_name)
''')])
# the translator writes calls into the two groups that ask an address: they stand in its one list (kernel 220)
edit('walk.lm2',[('''                if: at = 9U
                    return: "Thread\\\\raised_to_int"
                return: 0
''','''                if: at = 9U
                    return: "Thread\\\\raised_to_int"
                # an address that a field holds is asked for before it is called (kernel/native_rows.lm2)
                if: at = 10U
                    return: "NativeRows\\\\address_to_int"
                if: at = 11U
                    return: "NativeRows\\\\address_to_ref"
                return: 0
''')])
