# apply.py KERNELFOLDER: a method called through a field that holds its address (over 7c4fa9e4ae, kernel 219). Exact lines; each edit must be found the said number of times.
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
''')])
edit('arena.lm2',[('                arena\\natives_sealed := 0\n','                arena\\natives_sealed := 0\n                arena\\aimed_methods := 0\n')])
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
''','''                if: bare != 0
                    if: reached = 0
                        return: 0
                    reached_at :@ (cast: (@) reached)
                    if: UnitDeclarations\\arena_slot_to_int\\is_method(arena @reached_at) = 0 || Builder\\arena_level_to_int\\holds_method(arena reached) != 0
                        return: 0
                    method_at :@KernelLmx reached
                    method_record :@byte Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\pointer(arena) (cast: (@) @method_at))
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
edit('native_rows.lm2',[('''                        if: failed = 0 && met = 1U
                            failed := NativeRows\\arena_method_number\\kept(arena method at)
''','''                        # a group inside a group is one word in the path of its row, `Box_go` (the C name is made so): asked only for a row that no plain path has reached
                        if: failed = 0 && met = 0U && cut < count
                            each := first_module
                            while: failed = 0 && each < past_module
                                if: names[each] = first
                                    failed := NativeRows\\arena_base_bytes_count_from_to_found_met\\joined(arena modules[each] path + cut + 1U count - cut - 1U 0U length(modules[each]) @method @met)
                                each := each + 1U
                        if: failed = 0 && met = 1U
                            failed := NativeRows\\arena_method_number\\kept(arena method at)
'''),
('''        ---
        arena_base_from_to_word_names_modules_count_to_int:
''','''            # the same where the first word of bytes is the names of nested groups joined by `_`: a Structure whose name begins the word, `_` behind it, and the rest from there,
            # plain or joined again. A name that has a `_` of its own can be cut in two ways: both are counted, and a path met twice is bound to nothing
            joined:
                cut :size_t 0U
                while: cut < count && bytes[cut] != '\\\\'
                    cut := cut + 1U
                cells :@@ (cast: (@@) base\\storage)
                each :size_t from
                while: each < to && each < length(base)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + each)
                    if: name != 0 && length(name) != 0U && length(name) + 1U < cut && bytes[length(name)] = '_' && Records\\value\\type_of((cast: (@byte) cells[each])) = Types\\arena_to_ref_lmx\\structure(arena) && Memory\\left_right_count\\compare((cast: (@char) name\\storage) bytes length(name)) = 0
                        under :@KernelLmx (cast: (@KernelLmx) cells[each])
                        past :size_t length(name) + 1U
                        if: NativeRows\\arena_base_bytes_count_from_to_found_met\\reached(arena under bytes + past count - past 0U length(under) found met) != 0
                            return: 1
                        if: NativeRows\\arena_base_bytes_count_from_to_found_met\\joined(arena under bytes + past count - past 0U length(under) found met) != 0
                            return: 1
                    each := each + 1U
                return: 0
        ---
        arena_base_from_to_word_names_modules_count_to_int:
'''),
('''        source_destination_from_to_to_int:
''','''        arena:
            arena :@KernelArena
            return: int
            # THE FIELDS THAT HOLD THE ADDRESS OF A METHOD: each record that the Builder listed takes the method's machine address where the program has its machine code, so that
            # `@(Other\\go)` is one value wherever it is written; a method without machine code keeps its node, which only the interpreter calls. Asked once, after the rows are bound
            completed:
                link :@@ (cast: (@@) arena\\aimed_methods)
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
            field_methods :@@
            field_count :size_t, field_room :size_t
            field_shapes :@LowerText
''')])
edit('unit.lm2',[('                state\\piece_calls := 0\n','''                state\\piece_calls := 0
                state\\called_field := 0
                state\\called_owner := 0
                state\\field_methods := 0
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
                asked :c.CellAsked sys.c\\zero(c.CellAsked)
'''),
('''                through :int 0
                if: state\\named != 1
''','''                through :int 0
                # A FIELD THAT HOLDS THE ADDRESS OF A METHOD, `Model\\f(args)`: the inputs, the labels, the result and the failures are those of the method written in its declaration; what is called is what
                # the field holds when the call is reached (CALL-THROUGH-A-FIELD-20261225.md). A place of the method's own group is an input and stays one
                if: state\\named != 1 && state\\flat != 0 && group != state\\group
                    aimed :@KernelLmx Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state group name @field_cell)
                    if: aimed != 0
                        field_owner := group
                        callee := aimed
                        chosen := aimed
                        group := Walk\\method_group_to_ref_lmx\\of(state aimed)
                        state\\named := 1
                if: state\\named != 1
'''),
('''                state\\callee := callee
                state\\call_bound := bound
                if: through != 0
''','''                state\\callee := callee
                state\\called_field := field_cell
                state\\called_owner := field_owner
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
                if: Records\\value\\type_of(value) != Types\\arena_to_ref_lmx\\pointer(arena)
                    return: 0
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
                    state\\field_methods := (cast: (@@) wide)
                    state\\field_room := room
                number@ := state\\field_count
                state\\field_methods[state\\field_count] := (cast: (@) method)
                state\\field_count := state\\field_count + 1U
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
                if: outcome != 0 || state\\callee = 0
                    return: Walk\\state_form_to_int\\note(state "call_target" "A call whose target is not set here is not written yet.")
                if: state\\called_field != 0
                    field_cell :@@ state\\called_field
                    field_owner :@KernelLmx state\\called_owner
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
                    actuals :int Walk\\state_slot_text_to_int\\emit(state frame given)
                    if: actuals != 0
                        return: actuals
                    module :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state written)
                    while: module != 0 && module\\parent != 0 && Walk\\arena_rooted_to_int\\module_level(arena module) = 0
                        module := module\\parent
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
                    placed :int Walk\\state_owner_leaf_text_to_int\\graph_place(state field_owner field_cell text)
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
# a nearer METHOD of the name shadows the place of an owner above as a nearer place does
edit('walk.lm2',[('''                    if: met\\hits != 0
                        state\\wanted := saved
                        return: 1
                    holder := holder\\parent
                state\\wanted := saved
                return: 0
''','''                    if: met\\hits != 0
                        state\\wanted := saved
                        return: 1
                    # a method of the name in a nearer group is what the name means there: `sqrtContext\\sqrt` beside a field `sqrt` of the owner
                    kept_named :int state\\named
                    state\\named := 0
                    nearer :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state holder name)
                    is_method :int (cast: (int) (state\\named = 1 && nearer != 0 && Walk\\state_slot_to_int\\callable(state (cast: (@@) @nearer)) != 0))
                    state\\named := kept_named
                    if: is_method != 0
                        state\\wanted := saved
                        return: 1
                    holder := holder\\parent
                state\\wanted := saved
                return: 0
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
