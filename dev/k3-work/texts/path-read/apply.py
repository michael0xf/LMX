# apply.py KERNELFOLDER: a path from the name of a Structure, `S\x`, `S\T\y`, `@(S\T)`, is read, stored and addressed in place (over ../field-read). Exact text, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# Each step was a call that asked for the owner, the length, the TYPE of the cell and its bytes (../field-read). A place that a call leaves out, or that the graph skips, keeps the call
edit('walk.lm2',[(r"""        state_owner_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            text :@LowerText
            return: int
            # the NODE of a Structure of the source in the graph of the program (not its record's value): the nested reads from the graph of the Thread down to it, `read(read(graph(current()), k0), k1)`, the node being
            # in owner. 0 written; the note of the refusal otherwise; 2 where memory is short
            graph_node:
                arena :@KernelArena state\arena
                node :@KernelLmx owner
                if: node = 0
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                # THE PLACE IS READ FROM THE PROGRAM'S GRAPH, whatever Thread is current: «Граф — опубликованное состояние программы. Запись в него видна всем следующим чтениям … Незаполненный вход вызова читает своё место графа» (the author, 20 December, LMX_blog/2026-12-20-graph-is-built-before-native-code.md:36). `current()` is the Thread that runs; the graph it holds as the program's is the one the place stands in
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                depth :size_t 0U
                climb :@KernelLmx node
                while: climb != 0 && climb\parent != 0
                    depth := depth + 1U
                    climb := climb\parent
                if: depth = 0U
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                from :size_t 0U
                base_text :@LowerText LowerOut\to_ref_text\new()
                if: base_text = 0 || Walk\state_owner_text_size_to_int\based(state node base_text @from) != 0
                    return: 2
                level :size_t from
                while: level < depth
                    state\callee := read_call
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    level := level + 1U
                # the pointer to the graph is the local lm0_graph of the method (the unit gives it as a hidden formal where it is needed; R0 declares it)
                if: LowerOut\text_bytes_count_to_int\add(text base_text\bytes base_text\used) != 0 || (from < depth && LowerOut\text_word_to_int\add(text ", ") != 0)
                    return: 2
                LowerOut\text_to_int\release(base_text)
                state\callee := 0
                step :size_t from
                while: step < depth
                    up :size_t depth - 1U - step
                    child :@KernelLmx node
                    climbed :size_t 0U
                    while: climbed < up
                        child := child\parent
                        climbed := climbed + 1U
                    number :size_t Walk\state_step_to_size_t\written(state child\parent Records\arena_list_child_to_size_t\position(arena child\parent child))
                    if: LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                        return: 2
                    # the place may be missing from the graph: the read says so loudly, with the method and the input it was made for (state bind_callee and want_name)
                    if: Walk\state_text_to_int\graph_names(state text) != 0
                        return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    if: step + 1U < depth
                        if: LowerOut\text_word_to_int\add(text ", ") != 0
                            return: 2
                    step := step + 1U
                noted :int Walk\state_reading_to_int\note(state)
                if: noted != 0
                    return: 2
                return: 0
""",r"""        # THE STEPS OF A PATH, IN PLACE: the storage of the Structure at the number of the field, once for each step from the base down. The numbers are facts of the translation: nothing is asked at run but whether
        # the base is null (Records owner_to_ref_lmx present)
        state_size_text_to_int_steps:
            state :@WalkState
            steps :size_t
            text :@LowerText
            return: int
            # what stands before the base of a path of `steps` steps. 0, the note, or 2 where memory is short
            before_base:
                present_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_to_ref_lmx")
                if: LowerOut\text_word_to_int\add(text "((cast: (@@) ") != 0
                    return: 2
                left :size_t steps
                while: left > 1U
                    if: LowerOut\text_word_to_int\add(text "(cast: (@KernelLmx) ((cast: (@@) ") != 0
                        return: 2
                    left := left - 1U
                # the source of an older kernel has no such method: the null base is the machine's signal there
                if: present_call = 0
                    return: (cast: (int) (LowerOut\text_char_to_int\put(text '(') != 0)) * 2
                state\callee := present_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                return: 0
            # one step more, `steps` the number of the field: the slot that holds the address of its value
            after_number:
                if: LowerOut\text_word_to_int\add(text "\\storage))[") != 0 || LowerOut\text_number_to_int\write(text steps) != 0 || LowerOut\text_word_to_int\add(text "U]") != 0
                    return: 2
                return: 0
        ---
        state_owner_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            text :@LowerText
            return: int
            # the NODE of a Structure of the source in the graph of the program (not its record's value): the nested reads from the graph of the Thread down to it, `read(read(graph(current()), k0), k1)`, the node being
            # in owner. 0 written; the note of the refusal otherwise; 2 where memory is short
            graph_node:
                arena :@KernelArena state\arena
                node :@KernelLmx owner
                if: node = 0
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                # THE PLACE IS READ FROM THE PROGRAM'S GRAPH, whatever Thread is current: «Граф — опубликованное состояние программы. Запись в него видна всем следующим чтениям … Незаполненный вход вызова читает своё место графа» (the author, 20 December, LMX_blog/2026-12-20-graph-is-built-before-native-code.md:36). `current()` is the Thread that runs; the graph it holds as the program's is the one the place stands in
                depth :size_t 0U
                climb :@KernelLmx node
                while: climb != 0 && climb\parent != 0
                    depth := depth + 1U
                    climb := climb\parent
                if: depth = 0U
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                from :size_t 0U
                base_text :@LowerText LowerOut\to_ref_text\new()
                if: base_text = 0 || Walk\state_owner_text_size_to_int\based(state node base_text @from) != 0
                    return: 2
                in_place :int 0
                if: from < depth
                    in_place := 1
                if: in_place != 0
                    steps_opened :int Walk\state_size_text_to_int_steps\before_base(state depth - from text)
                    if: steps_opened != 0
                        return: steps_opened
                # the pointer to the graph is the local lm0_graph of the method (the unit gives it as a hidden formal where it is needed; R0 declares it)
                if: LowerOut\text_bytes_count_to_int\add(text base_text\bytes base_text\used) != 0 || (in_place != 0 && LowerOut\text_char_to_int\put(text ')') != 0)
                    return: 2
                LowerOut\text_to_int\release(base_text)
                state\callee := 0
                step :size_t from
                while: step < depth
                    up :size_t depth - 1U - step
                    child :@KernelLmx node
                    climbed :size_t 0U
                    while: climbed < up
                        child := child\parent
                        climbed := climbed + 1U
                    number :size_t Walk\state_step_to_size_t\written(state child\parent Records\arena_list_child_to_size_t\position(arena child\parent child))
                    if: Walk\state_size_text_to_int_steps\after_number(state number text) != 0 || (step + 1U < depth && LowerOut\text_char_to_int\put(text ')') != 0)
                        return: 2
                    step := step + 1U
                noted :int Walk\state_reading_to_int\note(state)
                if: noted != 0
                    return: 2
                return: 0
"""),
(r"""        state_owner_leaf_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            leaf :@@
            text :@LowerText
            return: int
            # a path to a place of a group that no constant stands for, read, stored or taken by its address: the place of the PROGRAM GRAPH, which the program holds as the root of its Thread's graph and one load
            # of `storage[k]` for each step of the path, k the number of the field in the Structure that holds it, known when the unit is translated (PROGRAM-GRAPH-20261220, section 2; «An explicit graph
            # read or write in the program becomes the corresponding memory operation», semantics): the record of the place is `((cast: (@T) <the slot>))@`, where T is the TYPE of the place; the read, the store
            # and the address are that one text (a store is `place@ := v`, the address `@(place)`). The root is the graph of the Thread (`Thread\item_to_ref_lmx\graph`), the Thread being `Thread\ref_lmx\current()` until the hidden parameter replaces it.
            # 0 written; the note of the refusal otherwise; 2 where memory is short
            graph_place:
                arena :@KernelArena state\arena
                # the place of a signature holds an address: no word of C names its TYPE, which the variable that takes it has
                place_type :@KernelLmx Walk\state_shape_to_ref_lmx\placed(state state\graph_type)
                place_text :@LowerText state\graph_text
                state\graph_text := 0
                if: owner = 0
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                if: leaf = 0
                    return: Walk\state_form_to_int\note(state "graph_place_cell" "A cell of the graph at this place is not written yet.")
                # a name of a declaring block of the owner stands deeper: the Frame that holds the cell is the step before it
                owner := Walk\state_holding_to_ref_lmx\of(state owner leaf)
                # the name of a block with its initializer is `a := v`: the place is the value it was given
                if: Printer\arena_place\field(arena leaf) = Printer\field\frame && Names\arena_slot\lookup(arena leaf) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena leaf) ":=") != 0 && length((cast: (@KernelLmx) leaf@)) = 2U
                    owner := (cast: (@KernelLmx) leaf@)
                    leaf := (cast: (@@) owner\storage) + 1U
                    if: leaf@ != 0 && Records\value\type_of((cast: (@byte) leaf@)) = Types\arena_to_ref_lmx\structure(arena)
                        return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                # a field that the graph holds as its declaration (`j :int f()`, and every pointer to a Structure of the source, `link :@Model 0`, whose TYPE the graph's builder does not know) has no value of its
                # own: «An explicit path reads the selected field, including the record of a computed declaration, without executing it» (LMX_semantics :928); its read, store and address as a value are not written
                if: Printer\arena_place\field(arena leaf) = Printer\field\declaration
                    aimed_at :@KernelLmx Walk\state_declared_to_ref_lmx\aimed(state owner leaf)
                    if: aimed_at != 0
                        return: Walk\state_owner_text_to_int\graph_node(state aimed_at text)
                    return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                if: place_type = 0 && place_text = 0
                    return: Walk\state_form_to_int\note(state "graph_place_none" "A place of the graph with no value and no TYPE is not written yet.")
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                # the path as the numbers of the fields from the leaf up to the root (the place in its group, the group in its owner, ... the module in the root), of any depth: they are counted first, then written
                # from the root down as nested reads, read(read(read(graph, k0), k1), k2), the last read being the address of the record of the place
                depth :size_t 1U
                climb :@KernelLmx owner
                while: climb != 0 && climb\parent != 0
                    depth := depth + 1U
                    climb := climb\parent
                element_text :@LowerText LowerOut\to_ref_text\new()
                if: element_text = 0
                    return: 2
                written_type :int 0
                if: place_text != 0
                    if: LowerOut\text_bytes_count_to_int\add(element_text place_text\bytes place_text\used) != 0
                        written_type := 1
                else:
                    written_type := Walk\state_model_text_to_int\spelled(state place_type element_text)
                if: written_type != 0
                    LowerOut\text_to_int\release(element_text)
                    if: written_type = 1
                        return: 2
                    return: Walk\state_form_to_int\note(state "graph_place_type" "The TYPE of this place of the graph is not written yet.")
                # the read of an input that a call leaves out stands against a local that holds the declared value, made at the head of the method (the Thread may have no program graph)
                soft :int state\graph_soft
                state\graph_soft := 0
                addressing :int state\address_wanted
                state\address_wanted := 0
                opening :@char "((cast: (@"
                closing :@char "))@"
                if: addressing != 0
                    opening := "(cast: (@"
                    closing := ")"
                declared_serial :size_t 0U
                if: soft != 0
                    if: state\heads = 0
                        state\heads := LowerOut\to_ref_text\new()
                    if: state\heads = 0
                        return: 2
                    state\heads_serial := state\heads_serial + 1U
                    declared_serial := state\heads_serial
                    if: LowerOut\text_word_to_int\add(state\heads "    lm_d") != 0 || LowerOut\text_number_to_int\write(state\heads declared_serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_bytes_count_to_int\add(state\heads element_text\bytes element_text\used) != 0 || LowerOut\text_char_to_int\put(state\heads ' ') != 0
                        return: 2
                    declared_value :int Walk\state_slot_text_to_int\initial(state := state, slot := 0, text := state\heads)
                    if: declared_value != 0
                        return: declared_value
                    if: LowerOut\text_char_to_int\put(state\heads '\n') != 0
                        return: 2
                    read_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_input_to_ref")
                choose_call :@KernelLmx 0
                if: soft != 0
                    choose_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "place_declared_to_ref")
                    if: read_call = 0 || choose_call = 0
                        return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                # the record of the place, read as its TYPE
                if: LowerOut\text_word_to_int\add(text opening) != 0 || LowerOut\text_bytes_count_to_int\add(text element_text\bytes element_text\used) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    LowerOut\text_to_int\release(element_text)
                    return: 2
                LowerOut\text_to_int\release(element_text)
                if: soft != 0
                    state\callee := choose_call
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                from :size_t 0U
                base_text :@LowerText LowerOut\to_ref_text\new()
                if: base_text = 0 || Walk\state_owner_text_size_to_int\based(state owner base_text @from) != 0
                    return: 2
                level :size_t from
                while: level < depth
                    state\callee := read_call
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    level := level + 1U
                # the pointer to the graph is the local lm0_graph of the method (the unit gives it as a hidden formal where it is needed; R0 declares it)
                if: LowerOut\text_bytes_count_to_int\add(text base_text\bytes base_text\used) != 0 || LowerOut\text_word_to_int\add(text ", ") != 0
                    return: 2
                LowerOut\text_to_int\release(base_text)
                state\callee := 0
                # each step: the number of the field in the Structure the reads have reached; the first is the one next to the root. The owner and its parents are climbed once for each step
                step :size_t from
                while: step < depth
                    # the step-th field from the root is the one that stands (depth - 1 - step) levels above the leaf
                    up :size_t depth - 1U - step
                    number :size_t 0U
                    step_holder :@KernelLmx owner
                    if: up = 0U
                        number := Records\arena_list_slot_to_size_t\index(arena owner leaf)
                    else:
                        child :@KernelLmx owner
                        climbed :size_t 1U
                        while: climbed < up
                            child := child\parent
                            climbed := climbed + 1U
                        number := Records\arena_list_child_to_size_t\position(arena child\parent child)
                        step_holder := child\parent
                    number := Walk\state_step_to_size_t\written(state step_holder number)
                    if: LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                        return: 2
                    # the place may be missing from the graph: the read says so loudly, with the method and the input it was made for
                    if: Walk\state_text_to_int\graph_names(state text) != 0
                        return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    if: step + 1U < depth
                        if: LowerOut\text_word_to_int\add(text ", ") != 0
                            return: 2
                    step := step + 1U
                if: soft != 0 && (LowerOut\text_word_to_int\add(text ", (cast: (@) @lm_d") != 0 || LowerOut\text_number_to_int\write(text declared_serial) != 0 || LowerOut\text_word_to_int\add(text "))") != 0)
                    return: 2
                if: LowerOut\text_word_to_int\add(text closing) != 0
                    return: 2
                state\address_given := addressing
                noted :int Walk\state_reading_to_int\note(state)
                if: noted != 0
                    return: 2
                return: 0
""",r"""        state_owner_leaf_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            leaf :@@
            text :@LowerText
            return: int
            # a path to a place of a group that no constant stands for, read, stored or taken by its address: the place of the PROGRAM GRAPH, which the program holds as the root of its Thread's graph and one load
            # of `storage[k]` for each step of the path, k the number of the field in the Structure that holds it, known when the unit is translated (PROGRAM-GRAPH-20261220, section 2; «An explicit graph
            # read or write in the program becomes the corresponding memory operation», semantics): the record of the place is `((cast: (@T) <the slot>))@`, where T is the TYPE of the place; the read, the store
            # and the address are that one text (a store is `place@ := v`, the address `@(place)`). The root is the graph of the Thread (`Thread\item_to_ref_lmx\graph`), the Thread being `Thread\ref_lmx\current()` until the hidden parameter replaces it.
            # 0 written; the note of the refusal otherwise; 2 where memory is short
            graph_place:
                arena :@KernelArena state\arena
                # the place of a signature holds an address: no word of C names its TYPE, which the variable that takes it has
                place_type :@KernelLmx Walk\state_shape_to_ref_lmx\placed(state state\graph_type)
                place_text :@LowerText state\graph_text
                state\graph_text := 0
                if: owner = 0
                    return: Walk\state_form_to_int\note(state "graph_place_owner" "The owner of this place of the graph is not found in the graph yet.")
                if: leaf = 0
                    return: Walk\state_form_to_int\note(state "graph_place_cell" "A cell of the graph at this place is not written yet.")
                # a name of a declaring block of the owner stands deeper: the Frame that holds the cell is the step before it
                owner := Walk\state_holding_to_ref_lmx\of(state owner leaf)
                # the name of a block with its initializer is `a := v`: the place is the value it was given
                if: Printer\arena_place\field(arena leaf) = Printer\field\frame && Names\arena_slot\lookup(arena leaf) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena leaf) ":=") != 0 && length((cast: (@KernelLmx) leaf@)) = 2U
                    owner := (cast: (@KernelLmx) leaf@)
                    leaf := (cast: (@@) owner\storage) + 1U
                    if: leaf@ != 0 && Records\value\type_of((cast: (@byte) leaf@)) = Types\arena_to_ref_lmx\structure(arena)
                        return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                # a field that the graph holds as its declaration (`j :int f()`, and every pointer to a Structure of the source, `link :@Model 0`, whose TYPE the graph's builder does not know) has no value of its
                # own: «An explicit path reads the selected field, including the record of a computed declaration, without executing it» (LMX_semantics :928); its read, store and address as a value are not written
                if: Printer\arena_place\field(arena leaf) = Printer\field\declaration
                    aimed_at :@KernelLmx Walk\state_declared_to_ref_lmx\aimed(state owner leaf)
                    if: aimed_at != 0
                        return: Walk\state_owner_text_to_int\graph_node(state aimed_at text)
                    return: Walk\state_form_to_int\note(state "the field is a declaration that is not one record" 0)
                if: place_type = 0 && place_text = 0
                    return: Walk\state_form_to_int\note(state "graph_place_none" "A place of the graph with no value and no TYPE is not written yet.")
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                # the path as the numbers of the fields from the leaf up to the root (the place in its group, the group in its owner, ... the module in the root), of any depth: they are counted first, then written
                # from the root down as nested reads, read(read(read(graph, k0), k1), k2), the last read being the address of the record of the place
                depth :size_t 1U
                climb :@KernelLmx owner
                while: climb != 0 && climb\parent != 0
                    depth := depth + 1U
                    climb := climb\parent
                element_text :@LowerText LowerOut\to_ref_text\new()
                if: element_text = 0
                    return: 2
                written_type :int 0
                if: place_text != 0
                    if: LowerOut\text_bytes_count_to_int\add(element_text place_text\bytes place_text\used) != 0
                        written_type := 1
                else:
                    written_type := Walk\state_model_text_to_int\spelled(state place_type element_text)
                if: written_type != 0
                    LowerOut\text_to_int\release(element_text)
                    if: written_type = 1
                        return: 2
                    return: Walk\state_form_to_int\note(state "graph_place_type" "The TYPE of this place of the graph is not written yet.")
                # the read of an input that a call leaves out stands against a local that holds the declared value, made at the head of the method (the Thread may have no program graph)
                soft :int state\graph_soft
                state\graph_soft := 0
                addressing :int state\address_wanted
                state\address_wanted := 0
                opening :@char "((cast: (@"
                closing :@char "))@"
                if: addressing != 0
                    opening := "(cast: (@"
                    closing := ")"
                declared_serial :size_t 0U
                if: soft != 0
                    if: state\heads = 0
                        state\heads := LowerOut\to_ref_text\new()
                    if: state\heads = 0
                        return: 2
                    state\heads_serial := state\heads_serial + 1U
                    declared_serial := state\heads_serial
                    if: LowerOut\text_word_to_int\add(state\heads "    lm_d") != 0 || LowerOut\text_number_to_int\write(state\heads declared_serial) != 0 || LowerOut\text_word_to_int\add(state\heads " :") != 0 || LowerOut\text_bytes_count_to_int\add(state\heads element_text\bytes element_text\used) != 0 || LowerOut\text_char_to_int\put(state\heads ' ') != 0
                        return: 2
                    declared_value :int Walk\state_slot_text_to_int\initial(state := state, slot := 0, text := state\heads)
                    if: declared_value != 0
                        return: declared_value
                    if: LowerOut\text_char_to_int\put(state\heads '\n') != 0
                        return: 2
                    read_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_input_to_ref")
                choose_call :@KernelLmx 0
                if: soft != 0
                    choose_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "place_declared_to_ref")
                    if: read_call = 0 || choose_call = 0
                        return: Walk\state_form_to_int\note(state "graph_place_read" "Reading this place of the graph through a path is not written yet.")
                # the record of the place, read as its TYPE
                if: LowerOut\text_word_to_int\add(text opening) != 0 || LowerOut\text_bytes_count_to_int\add(text element_text\bytes element_text\used) != 0 || LowerOut\text_word_to_int\add(text ") ") != 0
                    LowerOut\text_to_int\release(element_text)
                    return: 2
                LowerOut\text_to_int\release(element_text)
                if: soft != 0
                    state\callee := choose_call
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                from :size_t 0U
                base_text :@LowerText LowerOut\to_ref_text\new()
                if: base_text = 0 || Walk\state_owner_text_size_to_int\based(state owner base_text @from) != 0
                    return: 2
                level :size_t from
                # a place that the graph of the translation holds with a value is read in place; one left out by a call, or skipped in the graph, is asked at run
                in_place :int 0
                if: soft = 0 && leaf@ != 0 && Types\item\bytes(Records\value\type_of((cast: (@byte) leaf@))) != 0U
                    in_place := 1
                if: in_place != 0
                    steps_opened :int Walk\state_size_text_to_int_steps\before_base(state depth - from text)
                    if: steps_opened != 0
                        return: steps_opened
                while: in_place = 0 && level < depth
                    state\callee := read_call
                    if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    level := level + 1U
                # the pointer to the graph is the local lm0_graph of the method (the unit gives it as a hidden formal where it is needed; R0 declares it)
                if: LowerOut\text_bytes_count_to_int\add(text base_text\bytes base_text\used) != 0 || (in_place = 0 && LowerOut\text_word_to_int\add(text ", ") != 0) || (in_place != 0 && LowerOut\text_char_to_int\put(text ')') != 0)
                    return: 2
                LowerOut\text_to_int\release(base_text)
                state\callee := 0
                # each step: the number of the field in the Structure the reads have reached; the first is the one next to the root. The owner and its parents are climbed once for each step
                step :size_t from
                while: step < depth
                    # the step-th field from the root is the one that stands (depth - 1 - step) levels above the leaf
                    up :size_t depth - 1U - step
                    number :size_t 0U
                    step_holder :@KernelLmx owner
                    if: up = 0U
                        number := Records\arena_list_slot_to_size_t\index(arena owner leaf)
                    else:
                        child :@KernelLmx owner
                        climbed :size_t 1U
                        while: climbed < up
                            child := child\parent
                            climbed := climbed + 1U
                        number := Records\arena_list_child_to_size_t\position(arena child\parent child)
                        step_holder := child\parent
                    number := Walk\state_step_to_size_t\written(state step_holder number)
                    if: in_place != 0
                        if: Walk\state_size_text_to_int_steps\after_number(state number text) != 0 || (step + 1U < depth && LowerOut\text_char_to_int\put(text ')') != 0)
                            return: 2
                        step := step + 1U
                        continue
                    if: LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                        return: 2
                    # the place may be missing from the graph: the read says so loudly, with the method and the input it was made for
                    if: Walk\state_text_to_int\graph_names(state text) != 0
                        return: 2
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    if: step + 1U < depth
                        if: LowerOut\text_word_to_int\add(text ", ") != 0
                            return: 2
                    step := step + 1U
                if: soft != 0 && (LowerOut\text_word_to_int\add(text ", (cast: (@) @lm_d") != 0 || LowerOut\text_number_to_int\write(text declared_serial) != 0 || LowerOut\text_word_to_int\add(text "))") != 0)
                    return: 2
                if: LowerOut\text_word_to_int\add(text closing) != 0
                    return: 2
                state\address_given := addressing
                noted :int Walk\state_reading_to_int\note(state)
                if: noted != 0
                    return: 2
                return: 0
""")])
