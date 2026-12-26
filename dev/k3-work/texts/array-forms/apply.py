# apply.py KERNELFOLDER: the forms of an Array field that ../array-pointers refused by words: a written list, the address of the field, a comparison of a pointer field (over 222 with the five parts before it). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
# `S\xs := [7 8 9]`, `p\xs := [..]`, `S\xs := []`: the list goes to the one writer of lists, the place is the header of the field
edit('walk.lm2',[(r"""                right :@@ cell + 1U
                if: kind = 0 || Printer\arena_place\field(arena right) = Printer\field\square
                    return: -1
""",r"""                right :@@ cell + 1U
                listed :int 0
                if: Printer\arena_place\field(arena right) = Printer\field\square
                    list_word :@KernelLmx Names\arena_slot\lookup(arena right)
                    if: list_word != 0 && length(list_word) != 1U
                        return: -1
                    listed := 1
                if: kind = 0
                    return: -1
"""),
(r"""                pointed :int Walk\state_pointer_value_to_int\written(state right)
                if: kind = 1 && pointed != 0
""",r"""                pointed :int 0
                if: listed = 0
                    pointed := Walk\state_pointer_value_to_int\written(state right)
                if: kind = 1 && pointed != 0
"""),
(r"""                if: Walk\state_type_value_to_int_elements\unequal(state type right) != 0
                    state\wanted := name
                    if: pointed != 0
""",r"""                if: listed = 0 && Walk\state_type_value_to_int_elements\unequal(state type right) != 0
                    state\wanted := name
                    if: pointed != 0
"""),
(r"""                from :@KernelLmx Walk\state_slot_to_ref_lmx_array\typed(state right)
                if: from = 0
                    return: -1
                admitted :int Walk\state_array_lengths_to_int\admits(state type from)
""",r"""                from :@KernelLmx 0
                admitted :int 0
                if: listed = 0
                    from := Walk\state_slot_to_ref_lmx_array\typed(state right)
                    if: from = 0
                        return: -1
                    admitted := Walk\state_array_lengths_to_int\admits(state type from)
"""),
(r"""                    if: said_null != 0
                        return: said_null
                LowerOut\text_count_to_int\spaces(text indent)
                state\callee := copy_call
""",r"""                    if: said_null != 0
                        return: said_null
                if: listed != 0
                    return: Walk\state_array_list_to_int\assigned(state type cell right indent text)
                LowerOut\text_count_to_int\spaces(text indent)
                state\callee := copy_call
"""),
# `@(S\xs)`: the address of the Array of a field is its header, as that of a local Array is
(r"""                under :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(under) != 1U || Walk\state_array_name_to_int\declared(state (cast: (@@) under\storage)) != 1
                    return: 0
                return: 1
""",r"""                under :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(under) != 1U
                    return: 0
                if: Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state (cast: (@@) under\storage))) = 1
                    return: 1
                if: Walk\state_array_name_to_int\declared(state (cast: (@@) under\storage)) != 1
                    return: 0
                return: 1
"""),
(r"""                    if: kind = Operations\kinds\address && Walk\state_array_name_to_int\declared(state (cast: (@@) holder\storage)) = 1
""",r"""                    if: kind = Operations\kinds\address && (Walk\state_array_name_to_int\declared(state (cast: (@@) holder\storage)) = 1 || Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state (cast: (@@) holder\storage))) = 1)
"""),
(r"""                if: length(holder) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "@") != 0 && Walk\state_array_name_to_int\declared(state (cast: (@@) holder\storage)) = 1
""",r"""                if: length(holder) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "@") != 0 && (Walk\state_array_name_to_int\declared(state (cast: (@@) holder\storage)) = 1 || Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state (cast: (@@) holder\storage))) = 1)
"""),
# `u :@[]int @(S\xs)`: a pointer place that begins with it
(r"""                under :@KernelLmx (cast: (@KernelLmx) taken@)
                if: length(under) != 1U || Printer\arena_place\field(arena (cast: (@@) under\storage)) != Printer\field\atom
                    return: Walk\state_form_to_int\note(state "a view is taken of a Structure or an Array" 0)
""",r"""                under :@KernelLmx (cast: (@KernelLmx) taken@)
                if: length(under) = 1U && Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state (cast: (@@) under\storage))) = 1
                    LowerOut\text_count_to_int\spaces(text indent)
                    LowerOut\text_name_to_int\add(text declared)
                    if: LowerOut\text_word_to_int\add(text " :@KernelLmx ") != 0
                        return: 2
                    of_field :int Walk\state_slot_indent_text_to_int\expression(state taken indent text)
                    if: of_field != 0
                        return: of_field
                    return: (cast: (int) (LowerOut\text_char_to_int\put(text '\n') != 0)) * 2
                if: length(under) != 1U || Printer\arena_place\field(arena (cast: (@@) under\storage)) != Printer\field\atom
                    return: Walk\state_form_to_int\note(state "a view is taken of a Structure or an Array" 0)
"""),
# a comparison: such a place is a pointer there, though its VALUE is read as the Array's
(r"""                if: outcome = 0 && (Walk\arena_type_to_int\array(arena left\type) != 0 || Walk\arena_type_to_int\array(arena right\type) != 0)
                    outcome := Walk\state_form_to_int\note(state "array" "An operator applied to a whole Array is not written yet.")
                if: outcome = 0 && (Walk\arena_type_to_int\link(arena left\type) != 0""",r"""                if: outcome = 0 && kind = Operations\kinds\comparison && Walk\lmx_text_to_int\among(name "= !=") != 0
                    if: Walk\arena_type_to_int\array(arena left\type) != 0 && Walk\arena_type_to_int\pointer(arena left\type) = 0 && (Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state operands)) = 2 || Walk\state_array_name_to_int\declared(state Walk\state_grouped_to_ref_ref\left(state operands)) = 2)
                        left\type := Types\arena_item\pointer(arena left\type)
                    if: Walk\arena_type_to_int\array(arena right\type) != 0 && Walk\arena_type_to_int\pointer(arena right\type) = 0 && (Walk\state_field_kind_to_int\of(state Walk\state_grouped_to_ref_ref\left(state operands + 1U)) = 2 || Walk\state_array_name_to_int\declared(state Walk\state_grouped_to_ref_ref\left(state operands + 1U)) = 2)
                        right\type := Types\arena_item\pointer(arena right\type)
                if: outcome = 0 && (Walk\arena_type_to_int\array(arena left\type) != 0 || Walk\arena_type_to_int\array(arena right\type) != 0)
                    outcome := Walk\state_form_to_int\note(state "array" "An operator applied to a whole Array is not written yet.")
                if: outcome = 0 && (Walk\arena_type_to_int\link(arena left\type) != 0"""),
(r"""        state_field_array_to_int:
            state :@WalkState
""",r"""        state_field_kind_to_int:
            state :@WalkState
            slot :@@
            return: int
            # what the path at slot reaches, `S\xs`, `p\xs`: 1 a field that is an Array, 2 one that points to an Array, 0 neither or no such path
            of:
                arena :@KernelArena state\arena
                if: state\flat = 0 || slot = 0 || Printer\arena_place\field(arena slot) != Printer\field\frame || Names\arena_slot\lookup(arena slot) = 0 || Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena slot) "\\") = 0
                    return: 0
                body :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(body) < 2U || Walk\state_slot_to_int\lexical(state slot) != 0
                    return: 0
                last :@@ (cast: (@@) body\storage) + length(body) - 1U
                if: Printer\arena_place\field(arena last) != Printer\field\atom
                    return: 0
                kept_callee :@KernelLmx state\callee
                kept_wanted :@KernelLmx state\wanted
                kept_found :@KernelLmx state\found
                owner :@KernelLmx 0
                pointer :@KernelLmx 0
                held_at :@@ Walk\state_path_steps_name_to_ref_ref_array\placed(state slot length(body) - 1U Names\arena_slot\lookup(arena last) @owner @pointer)
                state\callee := kept_callee
                state\wanted := kept_wanted
                state\found := kept_found
                if: held_at = 0
                    return: 0
                return: Walk\state_array_cell_to_int\kind(state held_at)
        ---
        state_field_array_to_int:
            state :@WalkState
""")])
