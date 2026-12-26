# apply.py KERNELFOLDER: a pointer to a Structure that holds methods (over 700447ced0, after ../nested-rows/apply.py and ../field-call/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[
('''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    return: 0
                return: owner
''','''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                # a Structure that holds groups of methods beside its data is a Model as one of data alone (STRUCTURE-AND-MODEL-20261225.md, the ruling of 26 December); a method, a group
                # with inputs and a `return:` of its own, and a signature are none
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    if: owner = 0 || Walk\\state_group_to_int\\declares_result(state owner) != 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @owner)) = 0
                        return: 0
                return: owner
'''),
('''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''','''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    # a cell that is a method or holds methods is equal to itself only: another body is another function, and compiled code would call the Model's
                    if: (ours + at)@ != (theirs + at)@ && (UnitDeclarations\\arena_slot_to_int\\is_method(arena ours + at) != 0 || UnitDeclarations\\arena_slot_to_int\\is_method(arena theirs + at) != 0)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''')])
# STEP 3, its exact part: `p\group\go(args)`, a method that takes nothing of the Structure it stands in: the Model's function is the function of every Structure that the place may hold
# (tiers 0 and 1). A method that needs a place of its Structure must take the OCCURRENCE's, read through p: not written yet, by words, never the Model's own place
edit('layout.lm2',[('''            path_cell :@@, path_owner :@KernelLmx
            method_ref :@KernelLmx
''','''            path_cell :@@, path_owner :@KernelLmx
            # the Model of the pointer whose target the path goes into, while container is a group of methods inside it; 0 where the path names the Structure itself
            view :@KernelLmx
            method_ref :@KernelLmx
'''),
('''            called_field :@@
''','''            called_field :@@
            # the Model of the pointer behind which the called method stands (`p\\\\group\\\\go(args)`); 0 where the path names its Structure
            called_view :@KernelLmx
            # the call behind a pointer that is being written: its Frame, the Model, the path it stands in, and how many places of the occurrence it has handed (Walk hidden)
            view_frame :@@, view_model :@KernelLmx, view_path :@@, view_passed :size_t
            # 1 while the name of the method called behind a pointer is written: the group handed to it is that of the occurrence
            view_group :int
            viewed :@KernelLmx
''')])
edit('unit.lm2',[('''                state\\called_field := 0
''','''                state\\called_field := 0
                state\\called_view := 0
                state\\view_frame := 0
                state\\view_model := 0
                state\\view_path := 0
                state\\view_passed := 0U
                state\\view_group := 0
                state\\viewed := 0
''')])
edit('walk.lm2',[
('''                made\\path_owner := 0
                made\\method_ref := 0
''','''                made\\path_owner := 0
                made\\view := 0
                made\\method_ref := 0
'''),
('''                state\\callee := 0
                state\\called_field := 0
                field_cell :@@ 0
''','''                state\\callee := 0
                state\\called_field := 0
                state\\called_view := 0
                field_cell :@@ 0
'''),
('''                    state\\pathtype := Walk\\state_type_slot_to_ref_lmx\\step(state state\\pathtype step)
                    state\\steptype := state\\pathtype
                    Walk\\state_name_place_to_int\\row(state name 5)
''','''                    # a group of methods inside the Structure that a pointer points at
                    if: out\\container = 0 && state\\pathtype != 0 && state\\flat != 0
                        behind :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state state\\pathtype 0)
                        if: behind != 0
                            kept_behind :int state\\named
                            state\\named := 0
                            inside :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state behind name)
                            is_group :int (cast: (int) (state\\named = 1 && inside != 0 && Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inside)) != 0))
                            state\\named := kept_behind
                            if: is_group != 0
                                out\\container := inside
                                out\\view := behind
                                state\\pathtype := 0
                                return: 0
                    state\\pathtype := Walk\\state_type_slot_to_ref_lmx\\step(state state\\pathtype step)
                    state\\steptype := state\\pathtype
                    Walk\\state_name_place_to_int\\row(state name 5)
'''),
('''                if: field = Printer\\field\\atom
                    if: out\\container != 0
                        inner :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state out\\container name)
                        level_named :int state\\named
''','''                if: field = Printer\\field\\atom
                    if: out\\container != 0
                        inner :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state out\\container name)
                        level_named :int state\\named
                        # behind a pointer only the way to a method is written: a place there is the target's, not the Model's
                        if: out\\view != 0 && (level_named != 1 || inner = 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inner)) = 0)
                            state\\wanted := name
                            return: Walk\\state_form_to_int\\note(state "a place of a group of methods behind a pointer to its Structure" 0)
'''),
('''                if: state\\named != 1 && state\\flat != 0 && group != state\\group
''','''                if: state\\named != 1 && state\\flat != 0 && group != state\\group && out\\view = 0
'''),
('''                state\\called_shape := field_shape
                state\\called_method := field_method
''','''                state\\called_shape := field_shape
                state\\called_method := field_method
                state\\called_view := out\\view
                out\\view := 0
'''),
('''                current :@KernelLmx state\\pathtype
                if: outcome = 0 && out\\container != 0
''','''                if: outcome = 0 && out\\view != 0
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer to its Structure that is named and not called" 0)
                current :@KernelLmx state\\pathtype
                if: outcome = 0 && out\\container != 0
'''),
('''                pathed :int named_path()
                state\\guard_callee := 0
                if: pathed != 0
                    return: pathed
                if: after = 0U
                    plain_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                    if: plain_text != 0
                        return: plain_text
''','''                view :@KernelLmx state\\called_view
                state\\called_view := 0
                viewed_method :@KernelLmx state\\callee
                # a view call among the actuals writes these too: they are given back after it
                outer_frame :@@ state\\view_frame
                outer_model :@KernelLmx state\\view_model
                outer_path :@@ state\\view_path
                outer_passed :size_t state\\view_passed
                outer_viewed :@KernelLmx state\\viewed
                if: view != 0
                    state\\viewed := viewed_method
                    # the steps before the groups are the pointer: one step is written here
                    view_steps :size_t 1U
                    view_climb :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state viewed_method)
                    while: view_climb != 0 && view_climb != view
                        view_steps := view_steps + 1U
                        view_climb := view_climb\\parent
                    if: view_climb != view || view_steps + 1U != length(holder)
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) viewed_method))
                        return: Walk\\state_form_to_int\\note(state "a method behind a pointer that is no single name" 0)
                    state\\view_path := (cast: (@@) holder\\storage)
                    state\\view_frame := frame
                    state\\view_model := view
                    state\\view_passed := 0U
                    state\\view_group := 1
                pathed :int named_path()
                state\\guard_callee := 0
                state\\view_group := 0
                if: pathed != 0
                    return: pathed
                actuals_from :size_t text\\used
                if: after = 0U
                    plain_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                    view_handed :size_t state\\view_passed
                    state\\view_frame := outer_frame
                    state\\view_model := outer_model
                    state\\view_path := outer_path
                    state\\view_passed := outer_passed
                    state\\viewed := outer_viewed
                    if: plain_text != 0
                        return: plain_text
                    if: view != 0 && Walk\\text_size_to_size_t\\actuals(text actuals_from) != Walk\\state_method_view_to_size_t\\taken(state viewed_method view) + view_handed
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) viewed_method))
                        return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses its own Structure: the places of the Structure the pointer holds are not handed to it" 0)
'''),
('''                called_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                if: called_text != 0
                    return: called_text
''','''                if: view != 0
                    return: Walk\\state_form_to_int\\note(state "a step after a call of a method behind a pointer" 0)
                called_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                if: called_text != 0
                    return: called_text
'''),
('''        state_shape_to_ref_lmx:
''','''        state_text_to_int_occurrence:
            state :@WalkState
            text :@LowerText
            return: int
            # the group of the called method in the Structure that the pointer holds: down from the pointer by the Model's indices, `((cast: (@KernelLmx) read(p, k, ..)))`. The method's own group is what
            # its function takes as the graph, and its parents are the owners of its names. state view_path and view_model say the pointer and the Model. 0, or 2 where memory is short
            group:
                arena :@KernelArena state\\arena
                callee :@KernelLmx state\\callee
                kept_bound :@KernelLmx state\\bind_callee
                kept_name :@KernelLmx state\\want_name
                method :@KernelLmx state\\viewed
                view :@KernelLmx state\\view_model
                own_group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state method)
                read_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Records" "owner_index_method_input_to_ref")
                names :@LowerText LowerOut\\to_ref_text\\new()
                if: read_call = 0 || names = 0
                    return: 2
                state\\bind_callee := state\\method
                state\\want_name := Names\\arena_address\\lookup(arena (cast: (@) own_group))
                if: Walk\\state_text_to_int\\graph_names(state names) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
                down :size_t 0U
                walker :@KernelLmx own_group
                while: walker != view
                    down := down + 1U
                    walker := walker\\parent
                step :size_t 0U
                while: step < down
                    state\\callee := read_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "(") != 0
                        return: 2
                    if: step + 1U < down && LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) ") != 0
                        return: 2
                    step := step + 1U
                state\\callee := 0
                base_word :@KernelLmx Walk\\state_path_to_ref_lmx\\pointer_word(state state\\view_path)
                if: base_word != 0 && LowerOut\\text_name_to_int\\add(text base_word) != 0
                    return: 2
                if: base_word = 0 && Walk\\state_slot_text_to_int\\node(state state\\view_path text) != 0
                    return: 2
                step := 0U
                while: step < down
                    child :@KernelLmx own_group
                    climbed :size_t 0U
                    while: climbed + step + 1U < down
                        child := child\\parent
                        climbed := climbed + 1U
                    if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text Records\\arena_list_child_to_size_t\\position(arena child\\parent child)) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0
                        return: 2
                    if: LowerOut\\text_bytes_count_to_int\\add(text names\\bytes names\\used) != 0 || LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    if: step + 1U < down && LowerOut\\text_char_to_int\\put(text ')') != 0
                        return: 2
                    step := step + 1U
                if: LowerOut\\text_word_to_int\\add(text "))") != 0
                    return: 2
                LowerOut\\text_to_int\\release(names)
                state\\callee := callee
                state\\bind_callee := kept_bound
                state\\want_name := kept_name
                return: 0
        ---
        state_above_context_text_to_int:
            state :@WalkState
            above :@KernelLmx
            declared_context :int
            # 1 where the call gets a place of its own, filled from the occurrence at the call; 0 for the address of the place itself
            owned :int
            text :@LowerText
            return: int
            # one hidden actual of a call behind a pointer: the address of the place state want_name of the owner above, in the occurrence that the pointer holds
            occurrence_place:
                arena :@KernelArena state\\arena
                place_name :@KernelLmx state\\want_name
                place_cell :@@ state\\want_cell
                place_holder :@KernelLmx state\\want_holder
                view :@KernelLmx state\\view_model
                callee :@KernelLmx state\\callee
                group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state callee)
                inside :@KernelLmx above
                while: inside != 0 && inside != view
                    inside := inside\\parent
                state\\wanted := place_name
                if: inside = 0
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses a place above the Structure the pointer holds" 0)
                if: declared_context != 0
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses a place declared with context:" 0)
                if: place_holder != above || place_cell = 0 || Printer\\arena_place\\field(arena place_cell) = Printer\\field\\declaration
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses a place which is not one record of its Structure" 0)
                number :size_t Records\\arena_list_slot_to_size_t\\index(arena above place_cell)
                read_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Records" "owner_index_method_input_to_ref")
                typed :@LowerText LowerOut\\to_ref_text\\new()
                names :@LowerText LowerOut\\to_ref_text\\new()
                if: read_call = 0 || typed = 0 || names = 0
                    return: 2
                state\\origin := above
                type_answer :int Walk\\state_text_to_int\\wanted_type(state typed)
                state\\origin := 0
                if: type_answer != 0
                    state\\wanted := place_name
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses a place whose TYPE is not written here" 0)
                # the name said aloud where the place is missing
                kept_bound :@KernelLmx state\\bind_callee
                state\\bind_callee := state\\method
                state\\want_name := place_name
                if: Walk\\state_text_to_int\\graph_names(state names) != 0
                    return: 2
                state\\bind_callee := kept_bound
                # A NAME OF THE OWNER THAT NO ACTIVE FRAME HOLDS is filled from the graph into a place of the call: a write is seen in the call, and the graph stays as it was (LMX_semantics 17.2). So the
                # record of the occurrence is copied into a local of this call, at the call, as for a direct call from outside the owner (hidden)
                if: owned != 0
                    if: state\\heads = 0
                        state\\heads := LowerOut\\to_ref_text\\new()
                    copy_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Records" "place_source_bytes_to_ref")
                    if: state\\heads = 0 || copy_call = 0
                        return: 2
                    state\\heads_serial := state\\heads_serial + 1U
                    serial :size_t state\\heads_serial
                    if: LowerOut\\text_word_to_int\\add(state\\heads "    lm_h") != 0 || LowerOut\\text_number_to_int\\write(state\\heads serial) != 0 || LowerOut\\text_word_to_int\\add(state\\heads " :") != 0
                        return: 2
                    if: LowerOut\\text_bytes_count_to_int\\add(state\\heads typed\\bytes typed\\used) != 0 || LowerOut\\text_char_to_int\\put(state\\heads '\\n') != 0
                        return: 2
                    if: LowerOut\\text_word_to_int\\add(text "((cast: (@") != 0 || LowerOut\\text_bytes_count_to_int\\add(text typed\\bytes typed\\used) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0
                        return: 2
                    state\\callee := copy_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "(@lm_h") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0
                        return: 2
                if: LowerOut\\text_word_to_int\\add(text "((cast: (@") != 0 || LowerOut\\text_bytes_count_to_int\\add(text typed\\bytes typed\\used) != 0 || LowerOut\\text_word_to_int\\add(text ") ") != 0
                    return: 2
                state\\callee := read_call
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                if: Walk\\state_text_to_int_occurrence\\group(state text) != 0
                    return: 2
                # and up to the owner of the place, by the parents of the occurrence
                walker :@KernelLmx group
                while: walker != above
                    if: LowerOut\\text_word_to_int\\add(text "\\\\parent") != 0
                        return: 2
                    walker := walker\\parent
                if: LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text number) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0
                    return: 2
                if: LowerOut\\text_bytes_count_to_int\\add(text names\\bytes names\\used) != 0 || LowerOut\\text_word_to_int\\add(text ")))") != 0
                    return: 2
                if: owned != 0
                    if: LowerOut\\text_word_to_int\\add(text ", sizeof(") != 0 || LowerOut\\text_bytes_count_to_int\\add(text typed\\bytes typed\\used) != 0 || LowerOut\\text_word_to_int\\add(text "))))") != 0
                        return: 2
                LowerOut\\text_to_int\\release(typed)
                LowerOut\\text_to_int\\release(names)
                state\\callee := callee
                state\\want_name := place_name
                state\\want_cell := place_cell
                state\\want_holder := place_holder
                return: 0
        ---
        state_method_view_to_size_t:
            state :@WalkState
            method :@KernelLmx
            view :@KernelLmx
            return: size_t
            # how many actuals the function of method takes when it takes nothing of view: its inputs, and the places of its failures
            taken:
                group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state method)
                count :size_t 0U
                state\\want_on := 0
                Walk\\state_container_cell_size_to_int\\before(state group 0 @count)
                if: Walk\\state_default_to_int\\any(state group) != 0
                    count := count + 1U
                if: Walk\\state_holder_to_int_faults\\any(state group) != 0
                    count := count + 1U
                    values :@LowerText LowerOut\\to_ref_text\\new()
                    if: values != 0
                        Walk\\state_group_text_to_int_values\\formals(state group values)
                        at :size_t 0U
                        while: at < values\\used
                            if: values\\bytes[at] = '\\n'
                                count := count + 1U
                            at := at + 1U
                        LowerOut\\text_to_int\\release(values)
                return: count
        ---
        text_size_to_size_t:
            text :@LowerText
            from :size_t
            return: size_t
            # how many actuals stand in the brackets that open at from
            actuals:
                size_t: at := from + 1U, count := 0U, open := 0U
                quote :char 0
                while: at < text\\used
                    one :char text\\bytes[at]
                    if: quote != 0
                        if: one = 92
                            at := at + 1U
                        if: one = quote
                            quote := 0
                    else:
                        if: one = 34 || one = 39
                            quote := one
                        if: one = '(' || one = '['
                            open := open + 1U
                        if: one = ')' || one = ']'
                            if: open = 0U
                                return: count
                            open := open - 1U
                        if: count = 0U && one != ' '
                            count := 1U
                        if: one = ',' && open = 0U
                            count := count + 1U
                    at := at + 1U
                return: count
        ---
        state_shape_to_ref_lmx:
''')])
# the places of the OCCURRENCE: the group is read through the pointer by the Model's indices, and its lexical owner is its parent (fable_pc, 26 December: after merge the copy's data, after `copy` the
# slot holds the original with its original parent)
edit('walk.lm2',[('''                        if: passed != 0U && LowerOut\\text_word_to_int\\add(text ", ") != 0
                            return: 2
                        # A PLACE DECLARED WITH `context:` above the callee''','''                        if: passed != 0U && LowerOut\\text_word_to_int\\add(text ", ") != 0
                            return: 2
                        if: slot != 0 && slot = state\\view_frame
                            sent_place :int Walk\\state_above_context_text_to_int\\occurrence_place(state above declared_context 1 text)
                            if: sent_place != 0
                                return: sent_place
                            state\\view_passed := state\\view_passed + 1U
                            passed := passed + 1U
                            index := index + 1U
                            continue
                        # A PLACE DECLARED WITH `context:` above the callee''')])
# an input that a call behind a pointer leaves out reads its place in the OCCURRENCE, as the other places of the method do, never the Model's
edit('walk.lm2',[('''                            if: formal_array = 0
                                graph_part := Walk\\state_slot_text_to_int\\graph_input(state slot text)
''','''                            behind_pointer :int (cast: (int) (slot != 0 && slot = state\\view_frame))
                            if: behind_pointer != 0 && formal_array != 0
                                state\\wanted := formal_name
                                return: Walk\\state_form_to_int\\note(state "a call behind a pointer that leaves out an Array" 0)
                            if: formal_array = 0
                                if: behind_pointer = 0
                                    graph_part := Walk\\state_slot_text_to_int\\graph_input(state slot text)
                                if: behind_pointer != 0
                                    # whether the input is a place of the graph is asked as for any call; the text is the occurrence's own
                                    asked_text :@LowerText LowerOut\\to_ref_text\\new()
                                    if: asked_text = 0
                                        return: 2
                                    graph_part := Walk\\state_slot_text_to_int\\graph_input(state slot asked_text)
                                    LowerOut\\text_to_int\\release(asked_text)
                                    if: graph_part = 0
                                        state\\callee := saved
                                        state\\want_name := formal_name
                                        state\\want_cell := formal_cell
                                        state\\want_holder := group
                                        graph_part := Walk\\state_above_context_text_to_int\\occurrence_place(state group 0 0 text)
                                        if: graph_part = 0 && LowerOut\\text_char_to_int\\put(text '@') != 0
                                            return: 2
''')])
# THE INTERPRETER, by name: the first step of a called path may be a pointer to a Structure of the source. The path then goes on in the Structure that the place holds, so its own method is found, and that
# method's owners are its own (html LMX_semantics :919): a copy answers with its data. A Structure that has no such method is refused by words, as any call of what is not one method
edit('interpreter.lm2',[('''                if: walking\\named != 1
                    return: 0
                return: found
        ---
        state_cell_to_int_const:
''','''                if: walking\\named != 1
                    return: 0
                return: found
            # where a path that is called starts: the Structure that a place in sight points at, else the Structure of that name
            begun:
                placed :@@ Interpreter\\state_name_to_ref_ref\\visible(state name)
                if: placed = 0 || placed@ = 0
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
                kind :@KernelLmx Records\\value\\type_of((cast: (@byte) placed@))
                if: Interpreter\\state_type_to_int\\pointered(state kind) = 0 || Interpreter\\state_type_to_ref_lmx_record\\registered(state kind) != 0 || Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    return: Interpreter\\state_name_to_ref_lmx\\modeled(state name)
                return: (cast: (@KernelLmx) ((cast: (@@) placed@))@)
        ---
        state_cell_to_int_const:
'''),
('''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i < last
''','''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\begun(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i < last
'''),
('''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i + 1U < length(over)
''','''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\begun(state Names\\arena_slot\\lookup(arena steps))
                    i :size_t 1U
                    while: base != 0 && i + 1U < length(over)
'''),
('''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state start)
                    i :size_t 1U
                    while: base != 0 && i + 1U < length(holder)
''','''                    base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\begun(state start)
                    i :size_t 1U
                    while: base != 0 && i + 1U < length(holder)
''')])
# the group that the called function takes as the graph: that of the occurrence, so what the method reads by a leading backslash, what it leaves out of a call inside and what it stores there are the occurrence's
edit('walk.lm2',[('''                if: state\\starting != 0 && state\\own_start != 0 && Walk\\state_node_root_to_int\\kernel_cell(state callee) != 0
                    outcome := (cast: (int) (LowerOut\\text_char_to_int\\put(text '0') != 0)) * 2
                else:
                    outcome := Walk\\state_owner_text_text_to_int\\graph_owner(state callee\\parent text)
''','''                in_view :int (cast: (int) (state\\view_group != 0 && callee = state\\viewed))
                if: in_view != 0
                    state\\view_group := 0
                    outcome := Walk\\state_text_to_int_occurrence\\group(state text)
                if: in_view = 0 && state\\starting != 0 && state\\own_start != 0 && Walk\\state_node_root_to_int\\kernel_cell(state callee) != 0
                    outcome := (cast: (int) (LowerOut\\text_char_to_int\\put(text '0') != 0)) * 2
                    in_view := 1
                if: in_view = 0
                    outcome := Walk\\state_owner_text_text_to_int\\graph_owner(state callee\\parent text)
''')])
