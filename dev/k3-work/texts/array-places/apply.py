# apply.py KERNELFOLDER: an Array that is a field of a Structure, used by a method (over kernel 221, 18faae8e54, after ../view-methods/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# AN ARRAY OF AN OWNER ABOVE. At run an Array is its header: the hidden formal is `lm_xs :@KernelLmx`, and the method names it `xs` from its head on, as it does an Array input of its own
edit('walk.lm2',[(r'''                        # the TYPE's name is looked up from the place that declares the input (an alias of a signature is the typedef of its module)
                        state\origin := up
                        typed_answer :int Walk\state_text_to_int\wanted_type(state text)
                        state\origin := 0
''',r'''                        # the TYPE's name is looked up from the place that declares the input (an alias of a signature is the typedef of its module)
                        state\origin := up
                        typed_answer :int 0
                        if: Walk\state_slot_to_int_array\held(state state\want_cell) != 0
                            typed_answer := LowerOut\text_word_to_int\add(text "KernelLmx")
                        else:
                            typed_answer := Walk\state_text_to_int\wanted_type(state text)
                        state\origin := 0
'''),
(r'''        state_holder_up_text_to_int:
''',r'''        state_slot_to_int_array:
            state :@WalkState
            slot :@@
            return: int
            # 1 where the field at slot is an Array held by value: a finished Array of the graph, or a declaration with the TYPE of one
            held:
                arena :@KernelArena state\arena
                if: slot = 0 || slot@ = 0
                    return: 0
                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                if: type = Types\arena_to_ref_lmx\structure(arena)
                    type := Walk\state_formal_to_ref_lmx\declared(state slot)
                return: (cast: (int) (type != 0 && Walk\arena_type_to_int\array(arena type) != 0 && Walk\arena_type_to_int\pointer(arena type) = 0))
            # 1 where it is a record of a pointer to a number or a character, `line :@char 0`, under any number of `@`
            numbers:
                arena :@KernelArena state\arena
                if: slot = 0 || slot@ = 0 || Printer\arena_place\field(arena slot) != Printer\field\record
                    return: 0
                under :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                if: under = 0 || Walk\arena_type_to_int\pointer(arena under) = 0
                    return: 0
                while: under != 0 && Walk\arena_type_to_int\pointer(arena under) != 0
                    under := Walk\arena_type_to_ref_lmx\target(arena under)
                return: (cast: (int) (under != 0 && Walk\arena_type_to_int\number(arena under) != 0))
            # 1 where it is a finished Array of the graph
            finished:
                return: (cast: (int) (held() != 0 && Records\value\type_of((cast: (@byte) slot@)) != Types\arena_to_ref_lmx\structure(state\arena)))
        ---
        # the Arrays of the owners above that the group takes, by their names, at the head of a method of it: `xs :@KernelLmx lm_xs`. A method that declares a local of the name does not get it
        state_group_text_to_int_arrays:
            state :@WalkState
            group :@KernelLmx
            text :@LowerText
            return: int
            named:
                up :@KernelLmx group\parent
                while: up != 0 && up\parent != 0
                    index :size_t 0U
                    while: index < (cast: (size_t) -1)
                        state\want_name := 0
                        state\want_on := 1
                        state\want_at := index
                        total :size_t 0U
                        Walk\state_container_cell_size_to_int\before(state up 0 @total)
                        state\want_on := 0
                        if: state\want_name = 0
                            break
                        index := index + 1U
                        name :@KernelLmx state\want_name
                        cell :@@ state\want_cell
                        if: Walk\state_slot_to_int_array\held(state cell) = 0 || Walk\state_shadow_to_int\between(state group up name) != 0 || Walk\state_owner_to_int\needed(state up group name) = 0
                            continue
                        if: Walk\state_node_name_to_int_local\declares(state state\method name) != 0
                            continue
                        if: LowerOut\text_word_to_int\add(text "    ") != 0 || LowerOut\text_name_to_int\add(text name) != 0 || LowerOut\text_word_to_int\add(text " :@KernelLmx lm_") != 0 || LowerOut\text_lmx_to_int\add(text name) != 0 || LowerOut\text_char_to_int\put(text '\n') != 0
                            return: 2
                    up := up\parent
                return: 0
        ---
        state_node_name_to_int_local:
            state :@WalkState
            node :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where a statement of node itself, not of a block in it, declares name
            declares:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    field :int Printer\arena_place\field(arena cells + at)
                    if: (field = Printer\field\declaration || field = Printer\field\record) && Names\arena_slot\lookup(arena cells + at) = name
                        return: 1
                    if: field = Printer\field\declaration && length((cast: (@KernelLmx) (cells + at)@)) != 0U && Names\arena_slot\lookup(arena (cast: (@@) ((cast: (@KernelLmx) (cells + at)@))\storage)) = name
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_holder_up_text_to_int:
'''),
# the call: an active owner hands its own Array; a caller outside gets a copy of the graph's, made at the call (LMX_semantics 17.2)
(r'''                        # A PLACE DECLARED WITH `context:` above the callee is taken from the caller first''',r'''                        if: Walk\state_slot_to_int_array\held(state state\want_cell) != 0
                            its_name :@KernelLmx state\want_name
                            its_cell :@@ state\want_cell
                            if: declared_context != 0
                                state\wanted := its_name
                                return: Walk\state_form_to_int\note(state "an Array declared with context: that a method of a group below takes" 0)
                            if: foreign = 0 && (hops = 0U || Walk\state_shadow_to_int\between(state caller caller\parent its_name) = 0)
                                if: hops != 0U && LowerOut\text_word_to_int\add(text "lm_") != 0
                                    return: 2
                                if: hops != 0U && LowerOut\text_lmx_to_int\add(text its_name) != 0
                                    return: 2
                                if: hops = 0U && LowerOut\text_name_to_int\add(text its_name) != 0
                                    return: 2
                            else:
                                copied :int Walk\state_owner_slot_name_text_to_int\copied(state above its_cell its_name text)
                                if: copied != 0
                                    return: copied
                            passed := passed + 1U
                            index := index + 1U
                            continue
                        # A PLACE DECLARED WITH `context:` above the callee is taken from the caller first'''),
(r'''        state_above_context_text_to_int:
''',r'''        state_owner_slot_name_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            slot :@@
            name :@KernelLmx
            text :@LowerText
            return: int
            # a copy, for the call, of the Array that the field at slot of owner holds in the graph now
            copied:
                arena :@KernelArena state\arena
                if: Walk\state_slot_to_int_array\finished(state slot) = 0
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "an Array of the graph whose elements are not computed there" 0)
                kept_callee :@KernelLmx state\callee
                kept_bound :@KernelLmx state\bind_callee
                kept_method :@KernelLmx state\method
                if: state\method = 0
                    state\method := owner
                copy_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "duplicate_source_to_ref_lmx")
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                state\method := kept_method
                if: copy_call = 0 || read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                state\bind_callee := kept_callee
                state\want_name := name
                state\callee := copy_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
                state\callee := read_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                noded :int Walk\state_owner_text_to_int\graph_node(state owner text)
                if: noded != 0
                    return: noded
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text Walk\state_step_to_size_t\written(state owner Records\arena_list_slot_to_size_t\index(arena owner slot))) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                state\want_name := name
                if: Walk\state_text_to_int\graph_names(state text) != 0 || LowerOut\text_word_to_int\add(text ")))") != 0
                    return: 2
                state\callee := kept_callee
                state\bind_callee := kept_bound
                return: 0
        ---
        state_above_context_text_to_int:
''')])
edit('unit.lm2',[(r'''                    arrayed := Walk\state_array_inputs_text_to_int\copies(state state\group body_text 4U)
''',r'''                    arrayed := Walk\state_array_inputs_text_to_int\copies(state state\group body_text 4U)
                    if: arrayed = 0
                        arrayed := Walk\state_group_text_to_int_arrays\named(state state\group body_text)
''')])
# the same behind a pointer: the Array of the Structure that the pointer holds, copied for the call (../view-methods occurrence_place)
edit('walk.lm2',[(r'''                state\origin := above
                type_answer :int Walk\state_text_to_int\wanted_type(state typed)
                state\origin := 0
''',r'''                state\origin := above
                arrayed :int Walk\state_slot_to_int_array\held(state place_cell)
                type_answer :int 0
                if: arrayed != 0
                    type_answer := LowerOut\text_word_to_int\add(typed "KernelLmx")
                else:
                    type_answer := Walk\state_text_to_int\wanted_type(state typed)
                state\origin := 0
'''),
(r'''                if: owned != 0
                    if: state\heads = 0
''',r'''                if: owned != 0 && arrayed != 0
                    duplicate :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "duplicate_source_to_ref_lmx")
                    if: duplicate = 0
                        return: 2
                    state\callee := duplicate
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                if: owned != 0 && arrayed = 0
                    if: state\heads = 0
'''),
(r'''                if: owned != 0
                    if: LowerOut\text_word_to_int\add(text ", sizeof(")''',r'''                if: owned != 0 && arrayed != 0 && LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                if: owned != 0 && arrayed = 0
                    if: LowerOut\text_word_to_int\add(text ", sizeof(")''')])
# THE INTERPRETER: an Array of an owner that no active frame holds takes its working place at the entry of the call, as a number does, so a store is seen in the call and the graph stays (LMX_semantics 17.2)
edit('interpreter.lm2',[(r'''                        shared :int 0
                        if: Interpreter\state_type_to_ref_lmx\element(state of) = 0
                            shared := Interpreter\state_slot_label_to_int\shared(state slot label)
''',r'''                        shared :int Interpreter\state_slot_label_to_int\shared(state slot label)
'''),
(r'''                        if: shared = 0 && Interpreter\state_type_to_ref_lmx\element(state of) = 0
                            own :@byte Records\arena_description_source\write(arena of (cast: (@) held))
''',r'''                        if: shared = 0
                            own :@byte 0
                            if: Interpreter\state_type_to_ref_lmx\element(state of) = 0
                                own := Records\arena_description_source\write(arena of (cast: (@) held))
                            else:
                                its_array :@KernelLmx (cast: (@KernelLmx) held)
                                own := (cast: (@byte) Arrays\arena_description_parent_count_source\create(arena of 0 length(its_array) its_array\storage))
''')])
# an Array is named in the text as `xs[`, the head of its element: the list of the names that a method takes from above has it too, and so have the methods called below
edit('interpreter.lm2',[(r'''                        if: label != 0 && Printer\arena_place\field(arena cells + at) = Printer\field\record && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) cells[at]))) = 0
''',r'''                        if: label != 0 && Printer\arena_place\field(arena cells + at) = Printer\field\record
'''),
(r'''                while: at < length(code)
                    label :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: label != 0
                        listed :int 0
''',r'''                while: at < length(code)
                    label :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: label != 0 && Printer\arena_place\field(arena cells + at) = Printer\field\square && Printer\arena_name\composite(arena label) = 0 && length(label) > 1U && ((cast: (@char) label\storage))[length(label) - 1U] = '['
                        label := Names\arena_bytes_count\intern(arena (cast: (@char) label\storage) length(label) - 1U)
                    if: label != 0
                        listed :int 0
''')])
# AN ELEMENT OF AN ARRAY THAT IS A FIELD, compiled: `S\xs[i]`, `(S\xs)[i]`, `p\xs[i]`, `(p\xs)[i]`, `(\xs)[i]`: the header stands in the field's slot, the element is counted in its storage. One axis; the
# same text is read, stored into and addressed
edit('walk.lm2',[(r'''                        if: met\hits = 1 && met\unknown = 0 && met\type != 0 && Walk\arena_type_to_int\number(arena met\type) != 0
                            return: Walk\state_rule_to_int\refuse(state "the item indexed is a scalar")
''',r'''                        if: met\hits = 1 && met\unknown = 0 && met\type != 0 && Walk\arena_type_to_int\number(arena met\type) != 0
                            return: Walk\state_rule_to_int\refuse(state "the item indexed is a scalar")
                        to_numbers :int 0
                        if: met\hits = 1 && met\cell != 0
                            to_numbers := Walk\state_slot_to_int_array\numbers(state met\cell)
                        if: met\hits = 1 && met\cell != 0 && (to_numbers != 0 || Walk\state_slot_to_int_array\held(state met\cell) != 0)
                            of_array :@KernelLmx met\type
                            array_cell :@@ met\cell
                            array_owner :@KernelLmx met\owner
                            index_body :@KernelLmx (cast: (@KernelLmx) step@)
                            if: length(index_body) != 1U || Walk\state_size_to_int\grown(state 1U) != 0
                                return: Walk\state_form_to_int\note(state "square" "A square suffix `[..]` on a path step, with this number of steps, is not written yet.")
                            index_type :@WalkType Walk\state_to_ref_type\cell(state)
                            kept_index_callee :@KernelLmx state\callee
                            index_outcome :int Walk\state_slot_out_to_int\type(state (cast: (@@) index_body\storage) index_type)
                            state\top := state\top - 1U
                            state\callee := kept_index_callee
                            if: index_outcome != 0
                                return: index_outcome
                            of_fields :@KernelTypeFields (cast: (@KernelTypeFields) of_array\storage)
                            of_shape :@KernelLmx 0
                            if: to_numbers = 0
                                of_shape := (cast: (@KernelLmx) (of_fields\axes)@)
                            if: to_numbers = 0 && (of_shape = 0 || length(of_shape) != 1U)
                                state\wanted := base
                                return: Walk\state_form_to_int\note(state "an element of an Array of several axes that is a field" 0)
                            state\pathtype := (cast: (@KernelLmx) (of_fields\target)@)
                            state\steptype := state\pathtype
                            out\path_cell := array_cell
                            out\path_owner := array_owner
                            out\container := 0
                            return: 0
'''),
(r'''        state_owner_slot_name_text_to_int:
''',r'''        state_slot_text_to_int_array:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # `length` of the path at slot, `S\xs`, `(S\xs)`, `p\xs`, `\xs`, where its last step is such a field: its header's length. 0, -1, the note or 2, as element
            measured:
                arena :@KernelArena state\arena
                path :@@ slot
                if: state\flat = 0
                    return: -1
                while: Printer\arena_place\field(arena path) = Printer\field\group && length((cast: (@KernelLmx) path@)) = 1U
                    path := (cast: (@@) (cast: (@KernelLmx) path@)\storage)
                if: Printer\arena_place\field(arena path) != Printer\field\frame || Names\arena_slot\lookup(arena path) = 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena path) "\\") = 0
                    return: -1
                whole :@KernelLmx (cast: (@KernelLmx) path@)
                if: length(whole) = 0U
                    return: -1
                last :@@ (cast: (@@) whole\storage) + length(whole) - 1U
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: -1
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                if: length(whole) = 1U
                    return: Walk\state_path_index_name_text_to_int\lexical(state path 0 name text)
                if: Walk\state_slot_to_int\lexical(state path) != 0
                    return: -1
                return: Walk\state_path_steps_index_name_text_to_int\stepped(state path length(whole) - 1U 0 name text)
            # the element of an Array field at slot, in any of its writings: 0 written; -1 where slot is none; else the note of the refusal, or 2
            element:
                arena :@KernelArena state\arena
                if: state\flat = 0 || (Printer\arena_place\field(arena slot) != Printer\field\frame && Printer\arena_place\field(arena slot) != Printer\field\square)
                    return: -1
                word :@KernelLmx Names\arena_slot\lookup(arena slot)
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) body\storage)
                path :@@ 0
                index :@@ 0
                name :@KernelLmx 0
                steps :size_t 0U
                if: word = 0
                    return: -1
                if: Printer\arena_name_word\equals(arena word "var[]") != 0
                    # `(S\xs)[i]`: the path is whole
                    if: length(body) != 2U
                        return: -1
                    path := cells
                    index := cells + 1U
                    if: Printer\arena_place\field(arena path) = Printer\field\group && length((cast: (@KernelLmx) path@)) = 1U
                        path := (cast: (@@) (cast: (@KernelLmx) path@)\storage)
                    if: Printer\arena_place\field(arena path) != Printer\field\frame || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena path) "\\") = 0
                        return: -1
                    # a path of one step, `\xs`, holds the Frame of the scope sign
                    whole :@KernelLmx (cast: (@KernelLmx) path@)
                    if: length(whole) = 1U
                        inner :@@ (cast: (@@) whole\storage)
                        name := Names\arena_slot\lookup(arena inner)
                        if: Printer\arena_place\field(arena inner) != Printer\field\atom
                            return: -1
                        return: Walk\state_path_index_name_text_to_int\lexical(state path index name text)
                    steps := length(whole) - 1U
                    last :@@ (cast: (@@) whole\storage) + steps
                    if: Printer\arena_place\field(arena last) != Printer\field\atom
                        return: -1
                    name := Names\arena_slot\lookup(arena last)
                else:
                    if: Printer\arena_name_word\equals(arena word "\\") = 0 || length(body) < 2U
                        return: -1
                    steps := length(body) - 1U
                    last_step :@@ cells + steps
                    bracket :@KernelLmx Names\arena_slot\lookup(arena last_step)
                    if: Printer\arena_place\field(arena last_step) != Printer\field\square || bracket = 0 || Printer\arena_name\composite(arena bracket) != 0 || length(bracket) < 2U || ((cast: (@char) bracket\storage))[length(bracket) - 1U] != '['
                        return: -1
                    if: length((cast: (@KernelLmx) last_step@)) != 1U
                        return: -1
                    path := slot
                    index := (cast: (@@) (cast: (@KernelLmx) last_step@)\storage)
                    name := Names\arena_bytes_count\intern(arena (cast: (@char) bracket\storage) length(bracket) - 1U)
                if: name = 0 || Walk\state_slot_to_int\lexical(state path) != 0
                    return: -1
                return: Walk\state_path_steps_index_name_text_to_int\stepped(state path steps index name text)
        ---
        state_path_index_name_text_to_int:
            state :@WalkState
            path :@@
            index :@@
            name :@KernelLmx
            text :@LowerText
            return: int
            # `(\xs)[i]`: the field of the nearest level above the running method that holds the name
            lexical:
                owner :@KernelLmx 0
                if: state\method != 0
                    owner := Walk\method_group_to_ref_lmx\of(state state\method)
                slot :@@ 0
                while: owner != 0 && slot = 0
                    slot := Walk\state_owner_name_to_ref_ref_array\field(state owner name)
                    if: slot = 0
                        owner := owner\parent
                if: slot = 0
                    return: -1
                return: Walk\state_owner_slot_pointer_index_name_text_to_int\written(state owner slot 0 index name text)
        ---
        state_path_steps_index_name_text_to_int:
            state :@WalkState
            path :@@
            steps :size_t
            index :@@
            name :@KernelLmx
            text :@LowerText
            return: int
            # the steps before the Array's name lead to a Structure by their names, or are one pointer to one
            stepped:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) (cast: (@KernelLmx) path@)\storage)
                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                if: steps = 1U
                    pointer := Walk\state_path_to_ref_lmx\pointer_word(state operands)
                    state\wanted := pointer
                    state\found := 0
                    if: pointer != 0 && Walk\state_to_int\find(state) = 1
                        owner := Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                if: owner = 0
                    pointer := 0
                    at :size_t 0U
                    while: at < steps
                        if: Printer\arena_place\field(arena operands + at) != Printer\field\atom
                            return: -1
                        step_name :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                        state\named := 0
                        if: at = 0U
                            owner := Walk\state_name_to_ref_lmx\structure(state step_name)
                        else:
                            owner := Walk\state_holder_name_to_ref_lmx\level(state owner step_name)
                        if: owner = 0 || state\named != 1
                            return: -1
                        at := at + 1U
                slot :@@ Walk\state_owner_name_to_ref_ref_array\field(state owner name)
                if: slot = 0 && index = 0
                    state\wanted := name
                    state\found := 0
                    measured_field :c.NameHit sys.c\zero(c.NameHit)
                    measured_field\level := 2
                    Walk\state_container_limit_into_to_int\scan(state owner (cast: (size_t) -1) @measured_field)
                    if: measured_field\hits = 1 && measured_field\type != 0 && Walk\arena_type_to_int\number(arena measured_field\type) != 0
                        state\wanted := name
                        return: Walk\state_form_to_int\note(state "a length of what is no Array and no pointer to a Structure" 0)
                if: slot = 0
                    return: -1
                return: Walk\state_owner_slot_pointer_index_name_text_to_int\written(state owner slot pointer index name text)
        ---
        state_owner_name_to_ref_ref_array:
            state :@WalkState
            owner :@KernelLmx
            name :@KernelLmx
            return: @@
            # the one field of owner that bears name, where it is a finished Array of the graph; 0 else
            field:
                arena :@KernelArena state\arena
                cells :@@ (cast: (@@) owner\storage)
                at :size_t 0U
                found :@@ 0
                while: at < length(owner)
                    if: Names\arena_slot\lookup(arena cells + at) = name && Printer\arena_place\field(arena cells + at) = Printer\field\record
                        if: found != 0
                            return: 0
                        found := cells + at
                    at := at + 1U
                if: found = 0 || (Walk\state_slot_to_int_array\finished(state found) = 0 && Walk\state_slot_to_int_array\numbers(state found) = 0)
                    return: 0
                return: found
        ---
        state_owner_slot_pointer_index_name_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            slot :@@
            # the name of the pointer that holds the Structure; 0 where owner itself is meant
            pointer :@KernelLmx
            index :@@
            name :@KernelLmx
            text :@LowerText
            return: int
            written:
                arena :@KernelArena state\arena
                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                # a pointer to numbers, `line :@char`: the element is counted from the address the field holds now
                pointed :int Walk\state_slot_to_int_array\numbers(state slot)
                shape :@KernelLmx 0
                if: pointed = 0
                    shape := (cast: (@KernelLmx) (fields\axes)@)
                if: index = 0 && pointed != 0
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "a length of what is no Array and no pointer to a Structure" 0)
                if: index != 0 && pointed = 0 && (shape = 0 || length(shape) != 1U)
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "an element of an Array of several axes that is a field" 0)
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                read_as :@KernelLmx type
                if: pointed = 0
                    read_as := (cast: (@KernelLmx) (fields\target)@)
                if: index != 0 && ((pointed != 0 && LowerOut\text_char_to_int\put(text '(') != 0) || LowerOut\text_word_to_int\add(text "((cast: (@") != 0)
                    return: 2
                spelled :int 0
                if: index != 0
                    spelled := Walk\state_model_text_to_int\spelled(state read_as text)
                if: spelled = 1
                    return: 2
                if: spelled != 0
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "graph_place_type" "The TYPE of this place of the graph is not written yet.")
                opening :@char ") ((cast: (@KernelLmx) "
                closing :@char ")))\\storage))["
                if: pointed != 0
                    opening := ") "
                    closing := ")))[0])["
                # `length(S\xs)`: the header alone
                if: index = 0
                    opening := "((cast: (@KernelLmx) "
                    closing := ")))\\length"
                if: LowerOut\text_word_to_int\add(text opening) != 0
                    return: 2
                kept_callee :@KernelLmx state\callee
                kept_bound :@KernelLmx state\bind_callee
                kept_name :@KernelLmx state\want_name
                state\callee := read_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                state\bind_callee := state\method
                state\want_name := name
                if: pointer != 0
                    if: LowerOut\text_name_to_int\add(text pointer) != 0
                        return: 2
                else:
                    noded :int Walk\state_owner_text_to_int\graph_node(state owner text)
                    if: noded != 0
                        return: noded
                number :size_t Records\arena_list_slot_to_size_t\index(arena owner slot)
                if: pointer = 0
                    number := Walk\state_step_to_size_t\written(state owner number)
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                state\want_name := name
                if: Walk\state_text_to_int\graph_names(state text) != 0 || LowerOut\text_word_to_int\add(text closing) != 0
                    return: 2
                state\callee := kept_callee
                state\bind_callee := kept_bound
                state\want_name := kept_name
                if: index = 0
                    return: 0
                counted :int Walk\state_slot_text_to_int\node(state index text)
                if: counted != 0
                    return: counted
                if: LowerOut\text_char_to_int\put(text ']') != 0
                    return: 2
                return: 0
        ---
        state_owner_slot_name_text_to_int:
'''),
(r'''                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                if: state\quoted != 0 && state\quoted = slot
''',r'''                arena :@KernelArena state\arena
                field :int Printer\arena_place\field(arena slot)
                array_field :int Walk\state_slot_text_to_int_array\element(state slot text)
                if: array_field != -1
                    return: array_field
                if: state\quoted != 0 && state\quoted = slot
''')])
# NO COPY WHERE NOTHING WRITES. A call from outside the owner gets a copy of the owner's Array only where the program could change it while the call runs: where no text of the program stores into an element of
# an Array of that name, takes its address or names it whole (but for `length(xs)`), the header of the graph itself is handed. Numbers only; asked once for a name in a walk of the unit
edit('layout.lm2',[(r'''            # the words that were looked for in the whole graph''',r'''            # the names of Arrays asked whether the program only reads their elements, and the answers (kernel/walk.lm2 state_name_to_int_array)
            read_names :@@, read_answers :@char, read_count :size_t, read_room :size_t
            # the words that were looked for in the whole graph''')])
edit('walk.lm2',[(r'''                Memory\address\free(state\sought_words)
''',r'''                Memory\address\free(state\read_names)
                Memory\address\free(state\read_answers)
                Memory\address\free(state\sought_words)
'''),
(r'''        state_slot_to_int_array:
''',r'''        state_slot_name_to_int_array:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            return: int
            # 1 where the finished Array of numbers at slot, a field that bears name, is only read by the program, element by element
            read_only:
                arena :@KernelArena state\arena
                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                target :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) type\storage)\target)@)
                if: name = 0 || target = 0 || Walk\arena_type_to_int\number(arena target) = 0 || state\method = 0
                    return: 0
                at :size_t 0U
                while: at < state\read_count
                    if: (cast: (@byte) state\read_names[at]) = (cast: (@byte) name)
                        return: (cast: (int) state\read_answers[at])
                    at := at + 1U
                root :@KernelLmx state\method
                while: root\parent != 0
                    root := root\parent
                bracket :@KernelLmx Walk\state_name_to_ref_lmx_array\bracketed(state name)
                if: bracket = 0
                    return: 0
                answer :int 1
                cells :@@ (cast: (@@) root\storage)
                at := 0U
                # the kernel's own texts name no field of the program
                if: Walk\state_node_root_to_int\kernel_cell(state state\method) = 0
                    at := arena\kernel_end
                while: at < length(root) && answer != 0
                    if: Records\value\type_of((cast: (@byte) cells[at])) = Types\arena_to_ref_lmx\structure(arena) && Walk\arena_node_name_bracket_aimed_to_int\touched(arena (cast: (@KernelLmx) cells[at]) name bracket 0) != 0
                        answer := 0
                    at := at + 1U
                if: state\read_count >= state\read_room
                    room :size_t state\read_room * 2U + 16U
                    names_made :@ Walk\address_size_to_ref\wider((cast: (@) state\read_names) state\read_count * sizeof(@) room * sizeof(@))
                    if: names_made = 0
                        return: 0
                    state\read_names := (cast: (@@) names_made)
                    answers_made :@ Walk\address_size_to_ref\wider((cast: (@) state\read_answers) state\read_count room)
                    if: answers_made = 0
                        return: 0
                    state\read_answers := (cast: (@char) answers_made)
                    state\read_room := room
                state\read_names[state\read_count] := (cast: (@) name)
                state\read_answers[state\read_count] := (cast: (char) answer)
                state\read_count := state\read_count + 1U
                return: answer
        ---
        state_name_to_ref_lmx_array:
            state :@WalkState
            name :@KernelLmx
            return: @KernelLmx
            # `xs[`, the head of an element of xs
            bracketed:
                text :@LowerText LowerOut\to_ref_text\new()
                if: text = 0
                    return: 0
                made :@KernelLmx 0
                if: LowerOut\text_bytes_count_to_int\add(text (cast: (@char) name\storage) length(name)) = 0 && LowerOut\text_char_to_int\put(text '[') = 0
                    made := Names\arena_bytes_count\intern(state\arena text\bytes text\used)
                LowerOut\text_to_int\release(text)
                return: made
        ---
        arena_node_name_bracket_aimed_to_int:
            arena :@KernelArena
            node :@KernelLmx
            name :@KernelLmx
            bracket :@KernelLmx
            # 1 where node stands where a place is written or its address is taken
            aimed :int
            return: int
            # 1 where the text at node may write the Array or hand it on: an element of it as such a place, or its name alone anywhere but under `length`
            touched:
                cells :@@ (cast: (@@) node\storage)
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\arena_place\field(arena cells + at)
                    label :@KernelLmx Names\arena_slot\lookup(arena cells + at)
                    if: label != 0 && Printer\arena_name\composite(arena label) != 0
                        # an occurrence, `(1)xs`: any mention counts
                        if: Walk\arena_node_name_bracket_aimed_to_int\touched(arena label name bracket 1) != 0
                            return: 1
                    if: label = name && kind = Printer\field\atom
                        return: 1
                    if: label = bracket && aimed != 0
                        return: 1
                    child :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: child = 0 || kind = Printer\field\atom || Records\value\type_of((cast: (@byte) child)) != Types\arena_to_ref_lmx\structure(arena)
                        at := at + 1U
                        continue
                    below :int 0
                    if: kind = Printer\field\group || (label != 0 && Printer\arena_name\composite(arena label) = 0 && Printer\arena_name_word\equals(arena label "\\") != 0)
                        below := aimed
                    if: label != 0 && Printer\arena_name\composite(arena label) = 0 && kind = Printer\field\frame && length(child) != 0U
                        if: Printer\arena_name_word\equals(arena label "length") != 0 && length(child) = 1U && Printer\arena_place\field(arena (cast: (@@) child\storage)) = Printer\field\atom
                            at := at + 1U
                            continue
                        if: Walk\lmx_text_to_int\among(label "@ var@ ++ --") != 0
                            below := 1
                        if: Walk\lmx_text_to_int\among(label ":= += -= *= /= %= &= |= ^= <<= >>= **=") != 0
                            first :@@ (cast: (@@) child\storage)
                            first_label :@KernelLmx Names\arena_slot\lookup(arena first)
                            if: first_label = bracket || first_label = name
                                return: 1
                            if: Printer\arena_place\field(arena first) != Printer\field\atom && first@ != 0 && Records\value\type_of((cast: (@byte) first@)) = Types\arena_to_ref_lmx\structure(arena)
                                if: Walk\arena_node_name_bracket_aimed_to_int\touched(arena (cast: (@KernelLmx) first@) name bracket 1) != 0
                                    return: 1
                    if: Walk\arena_node_name_bracket_aimed_to_int\touched(arena child name bracket below) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_slot_to_int_array:
'''),
(r'''                state\want_name := name
                state\callee := copy_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
''',r'''                state\want_name := name
                state\callee := copy_call
                its_own :int Walk\state_slot_name_to_int_array\read_only(state slot name)
                if: its_own = 0 && Walk\state_slot_text_to_int\named_path(state 0 text) != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(text "((cast: (@KernelLmx) ") != 0
                    return: 2
'''),
(r'''                    duplicate :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "duplicate_source_to_ref_lmx")
                    if: duplicate = 0
                        return: 2
                    state\callee := duplicate
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
''',r'''                    duplicate :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "duplicate_source_to_ref_lmx")
                    if: duplicate = 0
                        return: 2
                    state\callee := duplicate
                    if: Walk\state_slot_name_to_int_array\read_only(state place_cell place_name) = 0 && Walk\state_slot_text_to_int\named_path(state 0 text) != 0
                        return: 2
                    if: LowerOut\text_char_to_int\put(text '(') != 0
''')])
# the bare name of such an Array where its header is meant, `length(xs)`: the name the method has for it, no dereference of a place
edit('walk.lm2',[(r'''                    if: steps != 0U && LowerOut\text_word_to_int\add(text "lm_") != 0
                        return: 2
                    # a formal of the method written by its declared name''',r'''                    if: steps != 0U && state\found != 0 && Walk\arena_type_to_int\array(arena state\found) != 0 && Walk\arena_type_to_int\pointer(arena state\found) = 0
                        if: LowerOut\text_name_to_int\add(text state\wanted) != 0
                            return: 2
                        return: 0
                    if: steps != 0U && LowerOut\text_word_to_int\add(text "lm_") != 0
                        return: 2
                    # a formal of the method written by its declared name''')])
# the interpreter: the address of an element that a path reaches, `@(State\nums[2])`, `@(Box\xs[1])`
edit('interpreter.lm2',[(r'''                last_step :@@ (cast: (@@) path\storage) + length(path) - 1U
                last :@KernelLmx Names\arena_slot\lookup(arena last_step)
''',r'''                last_step :@@ (cast: (@@) path\storage) + length(path) - 1U
                if: Interpreter\state_slot_to_int\subscript(state last_step) != 0 && Interpreter\state_slot_to_int\behind_group(state last_step) = 0
                    state\path_base := base
                    element_met :int Interpreter\state_slot_to_int\element(state last_step)
                    if: element_met != Interpreter\flows\next
                        return: element_met
                    element_kind :@KernelLmx state\aimed_type
                    if: element_kind = 0
                        element_kind := Records\value\type_of(state\target)
                    to_element :@KernelLmx Builder\arena_type_count\pointers(arena element_kind 1U 0)
                    if: to_element = 0
                        return: Interpreter\flows\memory
                    of_element :@StaticValue state\answer
                    of_element\state := Static\states\known
                    of_element\negative := 0
                    of_element\floating := 0
                    of_element\exponent := 0
                    of_element\type := to_element
                    of_element\magnitude := (cast: (ulonglong) (cast: (uintptr_t) state\target))
                    return: Interpreter\flows\next
                last :@KernelLmx Names\arena_slot\lookup(arena last_step)
''')])
# THE LENGTH OF AN ARRAY THAT A PATH REACHES, `length(S\xs)`: it was the length of S, a wrong number in silence (221 too)
edit('walk.lm2',[(r'''                    # `length(H\int)`: the block of a TYPE has no value of its own yet; C would take the Structure for it
''',r'''                    if: Walk\lmx_text_to_int\among(name "length") != 0
                        length_kept :@KernelLmx state\wanted
                        length_met :@KernelLmx state\found
                        measured_field :int Walk\state_slot_text_to_int_array\measured(state operands text)
                        if: measured_field != -1
                            return: measured_field
                        state\wanted := length_kept
                        state\found := length_met
                    # `length(H\int)`: the block of a TYPE has no value of its own yet; C would take the Structure for it
''')])
# the interpreter measures an Array that a path of names reaches
edit('interpreter.lm2',[(r'''                    if: Interpreter\state_type_to_int\header(state counted\type) = 0 && Interpreter\state_type_to_ref_lmx_record\described(state counted\type) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a length of what is no Array and no pointer to a Structure is not interpreted yet")
''',r'''                    if: Interpreter\state_type_to_int\header(state counted\type) = 0 && Interpreter\state_type_to_ref_lmx_record\described(state counted\type) = 0
                        by_path :@@ (cast: (@@) holder\storage)
                        while: Printer\arena_place\field(arena by_path) = Printer\field\group && length((cast: (@KernelLmx) by_path@)) = 1U
                            by_path := (cast: (@@) (cast: (@KernelLmx) by_path@)\storage)
                        plain_path :int (cast: (int) (Printer\arena_place\field(arena by_path) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena by_path) "\\") != 0))
                        path_step :size_t 0U
                        while: plain_path != 0 && path_step < length((cast: (@KernelLmx) by_path@))
                            if: Printer\arena_place\field(arena (cast: (@@) (cast: (@KernelLmx) by_path@)\storage) + path_step) != Printer\field\atom
                                plain_path := 0
                            path_step := path_step + 1U
                        if: plain_path != 0 && Interpreter\state_holder_to_int\reached(state (cast: (@KernelLmx) by_path@)) = Interpreter\flows\next
                            if: state\target != 0 && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of(state\target)) != 0
                                counted := state\answer
                                counted\state := Static\states\known
                                counted\negative := 0
                                counted\floating := 0
                                counted\exponent := 0
                                counted\type := Interpreter\state_word_to_ref_lmx\typed(state Names\arena_bytes_count\intern(arena "size_t" 6U))
                                counted\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) state\target)))
                                return: Interpreter\flows\next
                        return: Interpreter\state_rule_to_int\refuse(state "a length of what is no Array and no pointer to a Structure is not interpreted yet")
''')])
