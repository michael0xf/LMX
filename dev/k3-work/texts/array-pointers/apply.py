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
# A FIELD THAT HOLDS A POINTER TO AN ARRAY, `units :@[]int`
# its value is a pointer: `u :@[]int b\units`, `u := b\units`
edit('walk.lm2',[(r"""                if: outcome != 0 || shown\type = 0 || Walk\arena_type_to_int\pointer(arena shown\type) = 0
                    return: 0
                pointee :@KernelLmx""",r"""                # a path to a field that holds one: the walk reads the VALUE of such a field as the Array's, so the field itself is asked
                if: outcome = 0 && field = Printer\field\frame && shown\path_cell != 0 && Printer\arena_name_word\equals(arena word "\\") != 0 && Walk\state_array_cell_to_int\kind(state shown\path_cell) = 2
                    return: 1
                if: field = Printer\field\frame && Printer\arena_name_word\equals(arena word "\\") != 0
                    by_steps :@KernelLmx (cast: (@KernelLmx) cell@)
                    if: length(by_steps) > 1U && Walk\state_slot_to_int\lexical(state cell) = 0
                        last_of :@@ (cast: (@@) by_steps\storage) + length(by_steps) - 1U
                        if: Printer\arena_place\field(arena last_of) = Printer\field\atom
                            field_owner :@KernelLmx 0
                            field_pointer :@KernelLmx 0
                            field_held :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state cell length(by_steps) - 1U Names\arena_slot\lookup(arena last_of) @field_owner @field_pointer)
                            state\callee := kept_callee
                            state\wanted := kept_wanted
                            if: field_held != 0 && Walk\state_array_cell_to_int\kind(state field_held) = 2
                                return: 1
                if: outcome != 0 || shown\type = 0 || Walk\arena_type_to_int\pointer(arena shown\type) = 0
                    return: 0
                pointee :@KernelLmx"""),
# `length(p@)` of a pointer to an Array is the length of that Array: the pointer itself is the address of the header
(r"""                    if: Walk\lmx_text_to_int\among(name "length") != 0
                        length_kept :@KernelLmx state\wanted
""",r"""                    if: Walk\lmx_text_to_int\among(name "length") != 0 && Printer\arena_place\field(arena operands) = Printer\field\frame
                        after_it :@KernelLmx (cast: (@KernelLmx) operands@)
                        after_sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops Names\arena_slot\lookup(arena operands))
                        if: length(after_it) = 1U && after_sign != 0 && Operations\list_node_to_int\usage(state\ops after_it) = 3 && Walk\lmx_text_to_int\among(after_sign "@") != 0
                            pointed_by :@@ Walk\state_grouped_to_ref_ref\left(state (cast: (@@) after_it\storage))
                            if: Walk\state_pointer_value_to_int\written(state pointed_by) != 0
                                operands := pointed_by
                    if: Walk\lmx_text_to_int\among(name "length") != 0
                        length_kept :@KernelLmx state\wanted
"""),
# `length(S\units@)`: the dereference stands with the last step
(r"""                last :@@ (cast: (@@) whole\storage) + length(whole) - 1U
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: -1
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                if: length(whole) = 1U
""",r"""                last :@@ (cast: (@@) whole\storage) + length(whole) - 1U
                pointed_to :int 0
                if: Printer\arena_place\field(arena last) = Printer\field\frame && length(whole) > 1U
                    after_last :@KernelLmx (cast: (@KernelLmx) last@)
                    last_sign :@KernelLmx Operations\list_name_to_ref_lmx\sign(state\ops Names\arena_slot\lookup(arena last))
                    if: length(after_last) = 1U && last_sign != 0 && Operations\list_node_to_int\usage(state\ops after_last) = 3 && Walk\lmx_text_to_int\among(last_sign "@") != 0
                        pointed_to := 1
                        last := (cast: (@@) after_last\storage)
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: -1
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                if: pointed_to != 0
                    if: Walk\state_slot_to_int\lexical(state path) != 0
                        return: -1
                    at_owner :@KernelLmx 0
                    at_pointer :@KernelLmx 0
                    at_field :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state path length(whole) - 1U name @at_owner @at_pointer)
                    if: at_field = 0
                        return: -1
                    if: Walk\state_array_cell_to_int\kind(state at_field) != 2
                        state\wanted := name
                        return: Walk\state_form_to_int\note(state "a dereference of a field that is no pointer to an Array, in length" 0)
                if: length(whole) = 1U
"""),
# an element through such a field of a Structure of the graph, `Box\units[2]`: one dereference more before the header
(r"""(Walk\state_slot_to_int_array\finished(state found) = 0 && Walk\state_slot_to_int_array\numbers(state found) = 0)""",r"""(Walk\state_slot_to_int_array\finished(state found) = 0 && Walk\state_slot_to_int_array\numbers(state found) = 0 && Walk\state_array_cell_to_int\kind(state found) != 2)"""),
(r"""                        if: met\hits = 1 && met\cell != 0 && (to_numbers != 0 || Walk\state_slot_to_int_array\held(state met\cell) != 0)
""",r"""                        if: met\hits = 1 && met\cell != 0 && (to_numbers != 0 || Walk\state_slot_to_int_array\held(state met\cell) != 0 || Walk\state_array_cell_to_int\kind(state met\cell) = 2)
"""),
(r"""                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                # a pointer to numbers""",r"""                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                through :int (cast: (int) (Walk\state_array_cell_to_int\kind(state slot) = 2))
                if: through != 0 && Walk\state_array_pointer_to_int\is(state type) != 0
                    type := Walk\arena_type_to_ref_lmx\target(arena type)
                fields :@KernelTypeFields (cast: (@KernelTypeFields) type\storage)
                # a pointer to numbers"""),
(r"""                if: LowerOut\text_word_to_int\add(text opening) != 0
                    return: 2
                kept_callee""",r"""                if: through != 0
                    opening := ") ((cast: (@KernelLmx) ((cast: (@@) "
                    closing := ")))[0]))\\storage))["
                    if: index = 0
                        opening := "((cast: (@KernelLmx) ((cast: (@@) "
                        closing := ")))[0]))"
                if: LowerOut\text_word_to_int\add(text opening) != 0
                    return: 2
                kept_callee"""),
# the finding of the field, apart from its writing
(r'''                operands :@@ (cast: (@@) (cast: (@KernelLmx) path@)\storage)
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
''',r'''                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                slot :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state path steps name @owner @pointer)
                if: owner = 0
                    return: -1
                if: slot = 0 && index = 0
'''),
(r'''        state_path_steps_index_name_text_to_int:
            state :@WalkState
            path :@@
''',r'''        state_path_steps_name_to_ref_ref_array:
            state :@WalkState
            path :@@
            steps :size_t
            name :@KernelLmx
            owner_into :@@KernelLmx
            pointer_into :@@KernelLmx
            return: @@
            # the field that a path of names, or one pointer to a Structure, reaches: its cell, or 0; the Structure into owner_into (0 where the steps lead to none) and the name of the
            # pointer that holds it into pointer_into
            placed:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) (cast: (@KernelLmx) path@)\storage)
                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                owner_into@ := 0
                if: steps = 1U
                    pointer := Walk\state_path_to_ref_lmx\pointer_word(state operands)
                    state\wanted := pointer
                    state\found := 0
                    # a Structure that a C layout declares is read by the members of its struct, not through the graph
                    if: pointer != 0 && Walk\state_to_int\find(state) = 1 && (Walk\state_to_int\system_method(state) = 0 || Walk\state_type_to_int\bare(state state\found) != 0)
                        owner := Walk\state_model_to_ref_lmx\of_type(state state\found 0)
                if: owner = 0
                    pointer := 0
                    at :size_t 0U
                    while: at < steps
                        if: Printer\arena_place\field(arena operands + at) != Printer\field\atom
                            return: 0
                        step_name :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                        state\named := 0
                        if: at = 0U
                            owner := Walk\state_name_to_ref_lmx\structure(state step_name)
                        else:
                            owner := Walk\state_holder_name_to_ref_lmx\level(state owner step_name)
                        if: owner = 0 || state\named != 1
                            return: 0
                        at := at + 1U
                owner_into@ := owner
                pointer_into@ := pointer
                return: Walk\state_owner_name_to_ref_ref_array\field(state owner name)
        ---
        state_path_steps_index_name_text_to_int:
            state :@WalkState
            path :@@
''')])

# THE HEADER OF SUCH A FIELD IS WRITTEN BY ITSELF: `length` adds its step, an assignment hands it to the library
edit('walk.lm2',[(r"""                    closing := ")))\\length"
""",r"""                    closing := ")))"
"""),
(r"""                        if: measured_field != -1
                            return: measured_field
""",r"""                        if: measured_field = 0 && LowerOut\text_word_to_int\add(text "\\length") != 0
                            return: 2
                        if: measured_field != -1
                            return: measured_field
"""),
# AN ASSIGNMENT TO A FIELD THAT IS AN ARRAY OR A POINTER TO ONE, `S\xs := x`, `p\xs := x`, `p\units := @a`. In 221 and 222 the first wrote NOTHING, the second copied the bytes of the source
# whatever the length of the place, and the third copied them over the pointer
(r"""                    field_copy :int Walk\state_held_field_copy_to_int\assigned(state inner indent text)
""",r"""                    field_array :int Walk\state_field_array_to_int\assigned(state inner indent text)
                    if: field_array != -1
                        return: field_array
                    field_copy :int Walk\state_held_field_copy_to_int\assigned(state inner indent text)
"""),
# a pointer to an Array takes a pointer to one with the same elements
(r"""            routed_into:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 1
""",r"""            routed_into:
                arena :@KernelArena state\arena
                if: into = 0
                    return: 1
                if: Walk\state_array_pointer_to_int\is(state into) != 0 && Walk\state_pointer_value_to_int\written(state value) != 0
                    return: (cast: (int) (Walk\state_type_value_to_int_elements\unequal(state into value) = 0))
"""),
(r"""                if: of_place = 2 && given != 0
                    LowerOut\text_count_to_int\spaces(text indent)
""",r"""                if: of_place = 2 && given != 0 && Walk\state_type_value_to_int_elements\unequal(state Walk\state_slot_to_ref_lmx_array\typed(state cell) right) != 0
                    return: Walk\state_type_value_name_to_int_elements\refused(state Walk\state_slot_to_ref_lmx_array\typed(state cell) right Walk\state_place_name_to_ref_lmx\of(state cell))
                if: of_place = 2 && given != 0
                    LowerOut\text_count_to_int\spaces(text indent)
"""),
(r"""                # a pointer place to an Array given by a value that is no `@name` (a call that answers `@[]T`, another pointer): no view is taken, the pointer is stored
""",r"""                if: body_cells = 3U && Walk\state_pointer_place_head_to_ref_lmx\written(state head) != 0 && Walk\state_type_value_to_int_elements\unequal(state Walk\state_pointer_place_head_to_ref_lmx\written(state head) inner + 2U) != 0
                    return: Walk\state_type_value_name_to_int_elements\refused(state Walk\state_pointer_place_head_to_ref_lmx\written(state head) inner + 2U declared_name)
                # a pointer place to an Array given by a value that is no `@name` (a call that answers `@[]T`, another pointer): no view is taken, the pointer is stored
"""),
# an actual
(r"""                            if: Walk\state_array_name_to_int\addressed(state given_value) != 0 || Walk\state_array_name_to_int\declared(state given_value) = 2
                                pointer_given := 1
""",r"""                            if: Walk\state_pointer_value_to_int\written(state given_value) != 0
                                if: Walk\state_type_value_to_int_elements\unequal(state formal_into given_value) != 0
                                    return: Walk\state_type_value_name_to_int_elements\refused(state formal_into given_value formal_name)
                                pointer_given := 1
"""),
(r"""        state_path_steps_index_name_text_to_int:
            state :@WalkState
            path :@@
""",r"""        state_slot_to_ref_lmx_array:
            state :@WalkState
            slot :@@
            return: @KernelLmx
            # the TYPE of the Array that the expression at slot is or points to; 0 where it is neither
            typed:
                arena :@KernelArena state\arena
                shown :@WalkType Walk\state_to_ref_type\cell(state)
                if: shown = 0
                    return: 0
                kept_callee :@KernelLmx state\callee
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                outcome :int Walk\state_slot_out_to_int\type(state slot shown)
                state\top := state\top - 1U
                state\callee := kept_callee
                state\wanted := kept_wanted
                state\found := kept_found
                found_type :@KernelLmx shown\type
                if: outcome != 0 || found_type = 0
                    return: 0
                if: Walk\arena_type_to_int\pointer(arena found_type) != 0
                    found_type := Walk\arena_type_to_ref_lmx\target(arena found_type)
                if: found_type = 0 || Walk\arena_type_to_int\array(arena found_type) = 0
                    return: 0
                return: found_type
        ---
        state_type_value_to_int_elements:
            state :@WalkState
            # the TYPE of an Array or of a pointer to one
            type :@KernelLmx
            value :@@
            return: int
            # 1 where the value is certainly an Array, or a pointer to one, whose elements are of another TYPE
            unequal:
                arena :@KernelArena state\arena
                into :@KernelLmx type
                if: into != 0 && Walk\arena_type_to_int\pointer(arena into) != 0
                    into := Walk\arena_type_to_ref_lmx\target(arena into)
                if: into = 0 || Walk\arena_type_to_int\array(arena into) = 0
                    return: 0
                from :@KernelLmx Walk\state_slot_to_ref_lmx_array\typed(state value)
                if: from = 0
                    return: 0
                return: (cast: (int) (Walk\state_array_lengths_to_int\admits(state into from) = 3))
        ---
        state_owner_slot_pointer_name_text_to_int:
            state :@WalkState
            owner :@KernelLmx
            slot :@@
            # the name of the pointer that holds the Structure; 0 where owner itself is meant
            pointer :@KernelLmx
            name :@KernelLmx
            text :@LowerText
            return: int
            # the address of the record of the field, as the graph is read: no cast and no dereference
            read:
                arena :@KernelArena state\arena
                read_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Records" "owner_index_method_input_to_ref")
                if: read_call = 0
                    return: 1
                kept_callee :@KernelLmx state\callee
                kept_bound :@KernelLmx state\bind_callee
                kept_name :@KernelLmx state\want_name
                state\callee := read_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                state\bind_callee := state\method
                state\want_name := name
                number :size_t Records\arena_list_slot_to_size_t\index(arena owner slot)
                if: pointer != 0
                    if: LowerOut\text_name_to_int\add(text pointer) != 0
                        return: 2
                else:
                    if: Walk\state_owner_text_to_int\graph_node(state owner text) != 0
                        return: 2
                    number := Walk\state_step_to_size_t\written(state owner number)
                if: LowerOut\text_word_to_int\add(text ", ") != 0 || LowerOut\text_number_to_int\write(text number) != 0 || LowerOut\text_word_to_int\add(text "U, ") != 0
                    return: 2
                state\want_name := name
                named :int Walk\state_text_to_int\graph_names(state text)
                state\callee := kept_callee
                state\bind_callee := kept_bound
                state\want_name := kept_name
                if: named != 0 || LowerOut\text_char_to_int\put(text ')') != 0
                    return: 2
                return: 0
        ---
        state_type_value_name_to_int_elements:
            state :@WalkState
            type :@KernelLmx
            value :@@
            name :@KernelLmx
            return: int
            # the refusal, said by the name of the place and the TYPEs of the elements on both sides
            refused:
                arena :@KernelArena state\arena
                into :@KernelLmx type
                if: into != 0 && Walk\arena_type_to_int\pointer(arena into) != 0
                    into := Walk\arena_type_to_ref_lmx\target(arena into)
                from :@KernelLmx Walk\state_slot_to_ref_lmx_array\typed(state value)
                state\wanted := name
                said :@LowerText LowerOut\to_ref_text\new()
                if: said != 0 && into != 0 && from != 0
                    to_fields :@KernelTypeFields (cast: (@KernelTypeFields) into\storage)
                    from_fields :@KernelTypeFields (cast: (@KernelTypeFields) from\storage)
                    if: (name = 0 || LowerOut\text_lmx_to_int\add(said name) = 0) && LowerOut\text_word_to_int\add(said ": elements ") = 0 && WalkText\arena_type_text_to_int\spelled(arena (cast: (@KernelLmx) (to_fields\target)@) said) = 0 && LowerOut\text_word_to_int\add(said ", given ") = 0 && WalkText\arena_type_text_to_int\spelled(arena (cast: (@KernelLmx) (from_fields\target)@) said) = 0
                        state\wanted := Names\arena_bytes_count\intern(arena said\bytes said\used)
                if: said != 0
                    LowerOut\text_to_int\release(said)
                return: Walk\state_rule_to_int\refuse(state "a pointer to an Array takes the address of an Array with elements of its own TYPE")
        ---
        state_field_array_to_int:
            state :@WalkState
            cell :@@
            indent :size_t
            text :@LowerText
            return: int
            # -1 where the place at cell is no such field; else 0 written, the note of the refusal, or 2
            assigned:
                arena :@KernelArena state\arena
                if: state\flat = 0 || Printer\arena_place\field(arena cell) != Printer\field\frame || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cell) "\\") = 0
                    return: -1
                left :@KernelLmx (cast: (@KernelLmx) cell@)
                if: length(left) < 2U || Walk\state_slot_to_int\lexical(state cell) != 0
                    return: -1
                steps :size_t length(left) - 1U
                last :@@ (cast: (@@) left\storage) + steps
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: -1
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                slot :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state cell steps name @owner @pointer)
                state\callee := 0
                if: slot = 0
                    return: -1
                kind :int Walk\state_array_cell_to_int\kind(state slot)
                right :@@ cell + 1U
                if: kind = 0 || Printer\arena_place\field(arena right) = Printer\field\square
                    return: -1
                type :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
                if: kind = 2 && Walk\state_array_pointer_to_int\is(state type) != 0
                    type := Walk\arena_type_to_ref_lmx\target(arena type)
                pointed :int Walk\state_pointer_value_to_int\written(state right)
                if: kind = 1 && pointed != 0
                    if: Printer\arena_place\field(arena right) = Printer\field\literal || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena right) "0") != 0
                        return: -1
                    state\wanted := name
                    return: Walk\state_rule_to_int\refuse(state "an Array place takes an Array value, not a pointer to one")
                if: Walk\state_type_value_to_int_elements\unequal(state type right) != 0
                    state\wanted := name
                    if: pointed != 0
                        return: Walk\state_type_value_name_to_int_elements\refused(state type right name)
                    return: Walk\state_form_to_int\note(state "an Array field takes an Array of its own TYPE only" 0)
                if: kind = 2 && pointed != 0
                    if: pointer = 0
                        return: -1
                    given :@@ right
                    if: Walk\state_array_name_to_int\addressed(state right) != 0
                        given := (cast: (@@) ((cast: (@KernelLmx) right@)\storage))
                    LowerOut\text_count_to_int\spaces(text indent)
                    if: LowerOut\text_word_to_int\add(text "((cast: (@@) ") != 0 || Walk\state_owner_slot_pointer_name_text_to_int\read(state owner slot pointer name text) != 0 || LowerOut\text_word_to_int\add(text "))[0] := ") != 0
                        return: 2
                    given_part :int Walk\state_slot_indent_text_to_int\expression(state given indent text)
                    if: given_part != 0
                        return: given_part
                    if: LowerOut\text_char_to_int\put(text '\n') != 0
                        return: 2
                    return: 0
                from :@KernelLmx Walk\state_slot_to_ref_lmx_array\typed(state right)
                if: from = 0
                    return: -1
                admitted :int Walk\state_array_lengths_to_int\admits(state type from)
                if: admitted = 1
                    state\wanted := name
                    return: Walk\state_rule_to_int\refuse(state "the Array does not take that shape: its written extents and the source's differ")
                if: admitted = 2 && Walk\state_covering_to_ref_lmx\taker(state) != 0
                    state\wanted := name
                    return: Walk\state_form_to_int\note(state "an Array field assigned under a guard of the same method" 0)
                copy_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "elements_destination_source_to_int")
                if: copy_call = 0
                    return: Walk\state_form_to_int\note(state "array_library_array" "Copying or building this Array needs an Array routine that the translator does not yet write for this shape.")
                # a null pointer has no target to copy into: the implicit failure, as for a local place
                if: kind = 2
                    LowerOut\text_count_to_int\spaces(text indent)
                    if: LowerOut\text_word_to_int\add(text "if: ((cast: (@@) ") != 0 || Walk\state_owner_slot_pointer_name_text_to_int\read(state owner slot pointer name text) != 0 || LowerOut\text_word_to_int\add(text "))[0] = 0\n") != 0
                        return: 2
                    said_null :int Walk\state_failing_text_to_int\opened(state indent + 4U text)
                    if: said_null = 0 && LowerOut\text_word_to_int\add(text "\"interpreter: an Array copied through a null pointer\\n\"") != 0
                        said_null := 2
                    if: said_null = 0
                        said_null := Walk\state_failing_text_to_int\closed(state indent + 4U text)
                    if: said_null != 0
                        return: said_null
                LowerOut\text_count_to_int\spaces(text indent)
                state\callee := copy_call
                if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
                    return: 2
                state\callee := 0
                into_part :int Walk\state_owner_slot_pointer_index_name_text_to_int\written(state owner slot pointer 0 name text)
                if: into_part != 0
                    return: into_part
                if: LowerOut\text_word_to_int\add(text ", ") != 0
                    return: 2
                from_part :int Walk\state_slot_text_to_int_array\measured(state right text)
                if: from_part = -1
                    from_part := Walk\state_slot_indent_text_to_int\expression(state right indent text)
                if: from_part != 0
                    return: from_part
                if: Walk\state_raising_to_int\argument(state text) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                return: 0
        ---
        state_path_steps_index_name_text_to_int:
            state :@WalkState
            path :@@
""")])
# THE VALUE OF A FIELD THAT IS AN ARRAY is its header, `x := S\xs`: it was the first word of the header, read as an address (221 and 222, in silence)
edit('walk.lm2',[(r"""                array_field :int Walk\state_slot_text_to_int_array\element(state slot text)
                if: array_field != -1
                    return: array_field
""",r"""                array_field :int Walk\state_slot_text_to_int_array\element(state slot text)
                if: array_field != -1
                    return: array_field
                array_field := Walk\state_slot_text_to_int_array\whole(state slot text)
                if: array_field != -1
                    return: array_field
"""),
(r"""            # `length` of the path at slot, `S\xs`,""",r"""            # the header of the Array that a path of names, or one pointer to a Structure, reaches, `S\xs`, `p\xs`; -1 where it reaches none
            whole:
                arena :@KernelArena state\arena
                if: state\flat = 0 || Printer\arena_place\field(arena slot) != Printer\field\frame || Names\arena_slot\lookup(arena slot) = 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "\\") = 0
                    return: -1
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(body) < 2U || Walk\state_slot_to_int\lexical(state slot) != 0
                    return: -1
                last :@@ (cast: (@@) body\storage) + length(body) - 1U
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: -1
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                kept_callee :@KernelLmx state\callee
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                held_at :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state slot length(body) - 1U name @owner @pointer)
                state\callee := kept_callee
                state\wanted := kept_wanted
                state\found := kept_found
                if: held_at = 0 || Walk\state_array_cell_to_int\kind(state held_at) != 1
                    return: -1
                return: Walk\state_owner_slot_pointer_index_name_text_to_int\written(state owner held_at pointer 0 name text)
            # `length` of the path at slot, `S\xs`,""")])

# THE INTERPRETER: a field that is an Array, or points to one, as the source of an assignment; the length of what such a field points to, `length(S\units@)`
edit('interpreter.lm2',[(r"""            arrayed:
                arena :@KernelArena state\arena
                named :@KernelLmx""",r"""            # the Array that a path of names reaches, or that the pointer there holds; 0 where the path is another one or reaches no Array
            array_reached:
                arena :@KernelArena state\arena
                if: Printer\arena_place\field(arena slot) != Printer\field\frame || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "\\") = 0
                    return: 0
                whole :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(whole) < 2U
                    return: 0
                steps :@@ (cast: (@@) whole\storage)
                at :size_t 0U
                while: at + 1U < length(whole)
                    if: Printer\arena_place\field(arena steps + at) != Printer\field\atom
                        return: 0
                    at := at + 1U
                last :@@ steps + at
                through :int 0
                if: Printer\arena_place\field(arena last) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena last) "var@") != 0 && length((cast: (@KernelLmx) last@)) = 1U
                    through := 1
                    last := (cast: (@@) (cast: (@KernelLmx) last@)\storage)
                if: Printer\arena_place\field(arena last) != Printer\field\atom || Interpreter\state_holder_to_int\based(state whole) != Interpreter\flows\next
                    return: 0
                base :@KernelLmx (cast: (@KernelLmx) state\target)
                name :@KernelLmx Names\arena_slot\lookup(arena last)
                cells :@@ (cast: (@@) base\storage)
                found :@@ 0
                at := 0U
                while: at < length(base)
                    if: Names\arena_slot\lookup(arena cells + at) = name && Printer\arena_place\field(arena cells + at) = Printer\field\record
                        if: found != 0
                            return: 0
                        found := cells + at
                    at := at + 1U
                if: found = 0
                    return: 0
                if: Interpreter\state_type_to_ref_lmx\behind(state Records\value\type_of((cast: (@byte) found@))) != 0
                    return: (cast: (@byte) ((cast: (@@) found@))[0])
                if: through != 0 || Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) found@))) = 0
                    return: 0
                return: (cast: (@byte) found@)
            arrayed:
                arena :@KernelArena state\arena
                named :@KernelLmx"""),
(r"""                    if: Interpreter\state_type_to_ref_lmx\behind(state came_now\type) = 0
                        copied_from :@byte Interpreter\state_slot_to_ref_byte\arrayed(state cells + 1U)
""",r"""                    if: Interpreter\state_type_to_ref_lmx\behind(state came_now\type) = 0
                        copied_from :@byte Interpreter\state_slot_to_ref_byte\arrayed(state cells + 1U)
                        if: copied_from = 0
                            copied_from := Interpreter\state_slot_to_ref_byte\array_reached(state cells + 1U)
"""),
(r"""                    source :@byte Interpreter\state_slot_to_ref_byte\arrayed(state cells + 1U)
                    if: source != 0
                        return: Interpreter\state_destination_source_to_int\assigned(state record source)
                    # the Array a call answers
""",r"""                    source :@byte Interpreter\state_slot_to_ref_byte\arrayed(state cells + 1U)
                    if: source = 0
                        source := Interpreter\state_slot_to_ref_byte\array_reached(state cells + 1U)
                    if: source != 0
                        return: Interpreter\state_destination_source_to_int\assigned(state record source)
                    # the Array a call answers
"""),
(r"""                # `length(p)` of a pointer to a Structure that the arena holds: how many children it has
""",r"""                # `length(p@)` of a pointer to an Array, and of a field that is one or points to one
                if: Printer\arena_name_word\equals(arena word "length") != 0 && length(holder) = 1U
                    measured_at :@@ (cast: (@@) holder\storage)
                    if: Printer\arena_place\field(arena measured_at) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena measured_at) "var@") != 0 && length((cast: (@KernelLmx) measured_at@)) = 1U
                        measured_at := (cast: (@@) (cast: (@KernelLmx) measured_at@)\storage)
                    measured_one :@byte Interpreter\state_slot_to_ref_byte\array_reached(state measured_at)
                    if: measured_one = 0 && measured_at != (cast: (@@) holder\storage)
                        measured_one := Interpreter\state_slot_to_ref_byte\arrayed(state measured_at)
                    if: measured_one != 0
                        its_length :@StaticValue state\answer
                        its_length\state := Static\states\known
                        its_length\negative := 0
                        its_length\floating := 0
                        its_length\exponent := 0
                        its_length\type := Interpreter\state_word_to_ref_lmx\typed(state Names\arena_bytes_count\intern(arena "size_t" 6U))
                        its_length\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) measured_one)))
                        return: Interpreter\flows\next
                # `length(p)` of a pointer to a Structure that the arena holds: how many children it has
""")])
# an actual for an Array input
edit('interpreter.lm2',[(r"""                                passed := Interpreter\state_slot_to_ref_byte\arrayed(state valued)
""",r"""                                passed := Interpreter\state_slot_to_ref_byte\arrayed(state valued)
                                if: passed = 0 && Interpreter\state_group_position_to_ref_lmx\input_array(state callee\parent target) != 0
                                    passed := Interpreter\state_slot_to_ref_byte\array_reached(state valued)
""")])
