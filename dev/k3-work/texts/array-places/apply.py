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
                            typed_answer := LowerOut\text_word_to_int\add(text "@KernelLmx")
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
