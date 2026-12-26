# apply.py KERNELFOLDER, over 222's base (700447ced0 + opus/join221/kernel.patch + ../const-body, ../books-throws, ../books-walk). NOT PROVEN yet.
# `type(x)` of a local pointer whose declared TYPE is constant (`q :@int`, `p :@[]int`, `pp :@@[3]int`) is the shared description of that TYPE,
# as LMX_semantics 12.1.6 says: made or found in the process table by one method beside the pieces of a local Array (arrays.lm2), no value read.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('arrays.lm2', '''        rank_to_ref_lmx:
            rank :size_t
''', '''        # `type(x)` of a local pointer: the shared description of its declared TYPE, no value made. The element TYPE by its offset among the system TYPEs
        # and its levels of pointers, over it the Array's row where rank is not 0 (extents as given, (size_t) -1 an open one), over that `pointers`
        # pointers. All interned, so equal TYPEs have one address
        constant_type_to_ref_lmx:
            size_t: offset levels pointers rank first second
            return: @KernelLmx
            described:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: arena = 0 || canonical = 0 || rank > 2U
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)
                element :@KernelLmx roots\\pointer
                if: offset != length(roots\\types)
                    element := Types\\system_types_offset\\description(roots\\types offset)
                depth :size_t 0U
                while: element != 0 && depth < levels
                    element := Types\\arena_item\\pointer(arena element)
                    depth += 1U
                if: element != 0 && rank != 0U
                    axes :@KernelLmx Graph\\arena_parent_count\\create(arena 0 rank)
                    if: axes = 0
                        return: 0
                    cells :@@ (cast: (@@) axes\\storage)
                    at :size_t 0U
                    while: at < rank
                        extent :size_t first
                        if: at != 0U
                            extent := second
                        if: extent = (cast: (size_t) -1)
                            cells[at] := (cast: (@) Records\\arena_description\\fresh(arena Types\\arena_to_ref_lmx\\absent_size(arena)))
                        else:
                            cells[at] := (cast: (@) Records\\arena_description_source\\write(arena Types\\arena_to_ref_lmx\\size(arena) @extent))
                        if: cells[at] = 0
                            return: 0
                        at := at + 1U
                    element := Types\\arena_element_axes\\intern(arena element axes)
                if: element != 0 && pointers != 0U
                    element := Builder\\arena_type_count\\pointers(arena element pointers 0)
                return: element
        ---
        rank_to_ref_lmx:
            rank :size_t
''')
lay('walk.lm2', '''        state_name_cell_to_ref_lmx:
''', '''        state_slot_text_to_int_type:
            state :@WalkState
            slot :@@
            text :@LowerText
            return: int
            # `type(x)` of a local pointer of a constant declared TYPE: the call that gives the shared description (arrays.lm2 constant_type_to_ref_lmx).
            # -1 where the name at slot is no such local, 0 written, the note of a refusal, 2 where memory is short
            local_pointer:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\atom
                    return: -1
                holder :@KernelLmx state\\origin
                if: holder = 0
                    holder := state\\method
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                cell :@@ 0
                kept_sought :@KernelLmx state\\wanted
                kept_seen :@KernelLmx state\\found
                while: holder != 0 && named != 0
                    state\\wanted := named
                    state\\found := 0
                    met :c.NameHit sys.c\\zero(c.NameHit)
                    met\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state holder (cast: (size_t) -1) @met)
                    if: met\\hits != 0
                        if: met\\hits = 1
                            cell := met\\cell
                        break
                    holder := holder\\parent
                state\\wanted := kept_sought
                state\\found := kept_seen
                if: cell = 0
                    return: -1
                told :@KernelLmx 0
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    told := WalkText\\arena_slot_to_lmx\\recorded(arena cell)
                else:
                    declared_name :@KernelLmx 0
                    head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cell @declared_name)
                    if: head = 0
                        return: -1
                    reading :int 0
                    told := Builder\\arena_head_status_to_ref_lmx\\classify(arena head @reading 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                    if: reading != 0 || told = 0
                        told := Walk\\state_head_to_ref_lmx\\pointed(state head)
                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: told = 0 || canonical = 0 || Walk\\arena_type_to_int\\pointer(arena told) = 0
                    return: -1
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)
                size_t: pointers := 0U, rank := 0U, first := 0U, second := 0U, levels := 0U, offset := 0U
                while: told != 0 && told != roots\\pointer && Walk\\arena_type_to_int\\pointer(arena told) != 0
                    fields_of :@KernelTypeFields (cast: (@KernelTypeFields) told\\storage)
                    told := (cast: (@KernelLmx) (fields_of\\target)@)
                    pointers += 1U
                if: told != 0 && Walk\\arena_type_to_int\\array(arena told) != 0
                    array_fields :@KernelTypeFields (cast: (@KernelTypeFields) told\\storage)
                    shape :@KernelLmx (cast: (@KernelLmx) (array_fields\\axes)@)
                    if: shape = 0 || length(shape) = 0U || length(shape) > 2U
                        return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array of this shape, as a value, is not written yet.")
                    rank := length(shape)
                    at :size_t 0U
                    while: at < rank
                        sized :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(shape at))
                        extent :size_t (cast: (size_t) -1)
                        if: sized != 0 && Records\\value\\type_of(sized) = Types\\arena_to_ref_lmx\\size(arena)
                            extent := ((cast: (@size_t) sized))@
                        else:
                            if: sized != 0 && Records\\value\\type_of(sized) != Types\\arena_to_ref_lmx\\absent_size(arena)
                                return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array of a computed extent, as a value, is not written yet.")
                        if: at = 0U
                            first := extent
                        else:
                            second := extent
                        at := at + 1U
                    told := (cast: (@KernelLmx) (array_fields\\target)@)
                    while: told != 0 && told != roots\\pointer && Walk\\arena_type_to_int\\pointer(arena told) != 0
                        inner_fields :@KernelTypeFields (cast: (@KernelTypeFields) told\\storage)
                        told := (cast: (@KernelLmx) (inner_fields\\target)@)
                        levels += 1U
                while: offset < length(roots\\types) && Types\\system_types_offset\\description(roots\\types offset) != told
                    offset += 1U
                if: told = 0 || (offset = length(roots\\types) && told != roots\\pointer)
                    return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to this, as a value, is not written yet.")
                # asked for the TYPE of the expression alone: nothing is written
                if: text = 0
                    return: 0
                made :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "constant_type_to_ref_lmx")
                if: made = 0
                    return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of this call's result is not written yet in this position.")
                kept_to :@KernelLmx state\\callee
                state\\callee := made
                if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 2
                state\\callee := kept_to
                if: LowerOut\\text_number_to_int\\write(text offset) != 0 || LowerOut\\text_word_to_int\\add(text "U ") != 0 || LowerOut\\text_number_to_int\\write(text levels) != 0 || LowerOut\\text_word_to_int\\add(text "U ") != 0 || LowerOut\\text_number_to_int\\write(text pointers) != 0 || LowerOut\\text_word_to_int\\add(text "U ") != 0 || LowerOut\\text_number_to_int\\write(text rank) != 0 || LowerOut\\text_word_to_int\\add(text "U ") != 0
                    return: 2
                each :size_t 0U
                while: each < 2U
                    extent_of :size_t first
                    if: each != 0U
                        extent_of := second
                    if: extent_of = (cast: (size_t) -1)
                        if: LowerOut\\text_word_to_int\\add(text "(cast: (size_t) -1)") != 0
                            return: 2
                    else:
                        if: LowerOut\\text_number_to_int\\write(text extent_of) != 0 || LowerOut\\text_char_to_int\\put(text 'U') != 0
                            return: 2
                    if: each = 0U && LowerOut\\text_char_to_int\\put(text ' ') != 0
                        return: 2
                    each := each + 1U
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                return: 0
        ---
        state_name_cell_to_ref_lmx:
''')
# the two writers of `type(x)`: the books-walk refusals become this rule
lay('walk.lm2', '''                    if: Printer\\arena_place\\field(arena operands) = Printer\\field\\atom && Walk\\state_array_name_to_int\\declared(state operands) = 2
                        return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array, as a value, is not written yet.")
''', '''                    of_local :int Walk\\state_slot_text_to_int_type\\local_pointer(state operands text)
                    if: of_local != -1
                        return: of_local
''')
lay('walk.lm2', '''                if: Printer\\arena_place\\field(arena asked_slot) = Printer\\field\\atom && Walk\\state_array_name_to_int\\declared(state asked_slot) = 2
                    return: Walk\\state_form_to_int\\note(state "call_type" "The TYPE of a pointer to an Array, as a value, is not written yet.")
''', '''                if: Printer\\arena_place\\field(arena asked_slot) = Printer\\field\\atom
                    local_written :int Walk\\state_slot_text_to_int_type\\local_pointer(state asked_slot 0)
                    if: local_written != -1
                        if: local_written = 0
                            typed_local :@KernelLmx Walk\\state_head_to_ref_lmx\\pointed(state Names\\arena_bytes_count\\intern(arena "@KernelLmx" 10U))
                            if: typed_local = 0
                                typed_local := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                            out\\sort := Operations\\sorts\\value
                            out\\type := typed_local
                            state\\rule := "type(x) is of the TYPE of the header of a description (layout.lm2: @KernelLmx)"
                        return: local_written
''')
print('type-pointer laid')
