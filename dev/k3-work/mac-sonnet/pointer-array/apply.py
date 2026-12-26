# apply.py KERNELFOLDER (26 December 2026, mac-sonnet; over 222 and the shares of texts front-observer, signature-call, array-places, array-pointers, and after ../empty-value/apply.py, which reads the head):
# AN ELEMENT THAT IS A POINTER TO AN ARRAY (`[]@[]char`, `[2]@[3]int`; LMX_grammar :913, books s2113/01a) in a local declaration. The inner Array is of
# one axis, open or of a written size, of a system TYPE or a pointer; anything else is refused by words as before. arrays.lm2, walk.lm2, interpreter.lm2.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('arrays.lm2', '''        offset_levels_axes_count_to_ref_lmx:
            size_t: offset levels
''', '''        # as offset_levels_axes_count_to_ref_lmx, for an element that points to an Array of one axis: the inner element is the system TYPE at `offset`
        # (the plain pointer where `offset` is past the last) with `inner` pointers, its axis of `extent` elements, or open where `extent` is (size_t) -1
        nested_levels_axes_count_to_ref_lmx:
            size_t: offset inner extent levels
            axes :@KernelLmx
            count :size_t
            return: @KernelLmx
            array:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                canonical :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: arena = 0 || canonical = 0 || axes = 0
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) canonical\\root\\storage)
                element :@KernelLmx roots\\pointer
                if: offset != length(roots\\types)
                    element := Types\\system_types_offset\\description(roots\\types offset)
                    if: element = 0
                        return: 0
                depth :size_t 0U
                while: depth < inner
                    element := Types\\arena_item\\pointer(arena element)
                    if: element = 0
                        return: 0
                    depth += 1U
                narrow :@KernelLmx Arrays\\rank_to_ref_lmx\\axes(1U)
                if: narrow = 0
                    return: 0
                slots :@@ (cast: (@@) narrow\\storage)
                if: extent = (cast: (size_t) -1)
                    slots[0] := Arrays\\to_ref_byte\\open()
                else:
                    slots[0] := Arrays\\extent_to_ref_byte\\known(extent)
                if: slots[0] = 0
                    return: 0
                element := Types\\arena_element_axes\\intern(arena element narrow)
                depth := 0U
                while: element != 0 && depth < levels
                    element := Types\\arena_item\\pointer(arena element)
                    depth += 1U
                if: element = 0
                    return: 0
                description :@KernelLmx Types\\arena_element_axes\\intern(arena element axes)
                if: description = 0
                    return: 0
                return: Arrays\\arena_description_parent_count_source\\create(arena description 0 count 0)
        ---
        offset_levels_axes_count_to_ref_lmx:
            size_t: offset levels
''')

lay('walk.lm2', '''                structure_base :@KernelLmx 0
                if: offset = length(roots\\types) && base != roots\\pointer && base != roots\\bigint_type
                    base_fields :@KernelTypeFields (cast: (@KernelTypeFields) base\\storage)
                    if: base_fields\\family != Types\\arena_to_ref_lmx\\structure(arena)
''', '''                structure_base :@KernelLmx 0
                # an element that points to an Array of one axis
                nested :int 0
                size_t: inner_offset := 0U, inner_levels := 0U, inner_extent := (cast: (size_t) -1)
                if: offset = length(roots\\types) && base != roots\\pointer && base != roots\\bigint_type && levels != 0U
                    array_fields :@KernelTypeFields (cast: (@KernelTypeFields) base\\storage)
                    if: array_fields\\family = Types\\arena_to_ref_lmx\\characters(arena) && array_fields\\axes != 0
                        inner_shape :@KernelLmx (cast: (@KernelLmx) (array_fields\\axes)@)
                        inner_base :@KernelLmx (cast: (@KernelLmx) (array_fields\\target)@)
                        while: inner_base != 0 && inner_base != roots\\pointer && inner_base != roots\\bigint_type
                            inner_info :@KernelTypeFields (cast: (@KernelTypeFields) inner_base\\storage)
                            if: inner_info\\family != roots\\pointer
                                break
                            inner_base := (cast: (@KernelLmx) (inner_info\\target)@)
                            inner_levels += 1U
                        while: inner_offset < length(roots\\types) && Types\\system_types_offset\\description(roots\\types inner_offset) != inner_base
                            inner_offset += 1U
                        if: inner_shape != 0 && length(inner_shape) = 1U && (inner_offset < length(roots\\types) || inner_base = roots\\pointer)
                            inner_value :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(inner_shape 0U))
                            if: Records\\value\\type_of(inner_value) = Types\\arena_to_ref_lmx\\size(arena)
                                inner_extent := (cast: (@size_t) inner_value)@
                                nested := 1
                            else: if: Records\\value\\type_of(inner_value) = Types\\arena_to_ref_lmx\\absent_size(arena)
                                nested := 1
                if: nested = 0 && offset = length(roots\\types) && base != roots\\pointer && base != roots\\bigint_type
                    base_fields :@KernelTypeFields (cast: (@KernelTypeFields) base\\storage)
                    if: base_fields\\family != Types\\arena_to_ref_lmx\\structure(arena)
''')
lay('walk.lm2', '''                spelled_element :int Walk\\state_model_text_to_int\\spelled(state element element_text)
''', '''                spelled_element :int 0
                if: nested != 0
                    # in C a pointer to an Array is the address of its header
                    spelled_element := LowerOut\\text_word_to_int\\add(element_text "@KernelLmx")
                else:
                    spelled_element := Walk\\state_model_text_to_int\\spelled(state element element_text)
''')
lay('walk.lm2', '                    if: LowerOut\\text_word_to_int\\add(text " :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0 || LowerOut\\text_number_to_int\\write(text offset) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text levels) != 0 || LowerOut\\text_word_to_int\\add(text "U, lm_a") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0\n                      LowerOut\\text_to_int\\release(element_text)\n                      return: 2\n', '                    written_line :int 0\n                    if: nested != 0\n                        nested_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Arrays" "nested_levels_axes_count_to_ref_lmx")\n                        if: nested_call = 0 || elements != 0U || (source_cell != 0 && count = 0U && unknown != 0U)\n                            LowerOut\\text_to_int\\release(element_text)\n                            return: Walk\\state_form_to_int\\note(state "array_element_type" "An Array of pointers to Arrays with written elements is not written yet in this declaration.")\n                        state\\callee := nested_call\n                        written_line := (cast: (int) (LowerOut\\text_word_to_int\\add(text " :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0 || LowerOut\\text_number_to_int\\write(text inner_offset) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text inner_levels) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text inner_extent) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text levels) != 0 || LowerOut\\text_word_to_int\\add(text "U, lm_a") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0))\n                    else:\n                        written_line := (cast: (int) (LowerOut\\text_word_to_int\\add(text " :@KernelLmx ") != 0 || Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text \'(\') != 0 || LowerOut\\text_number_to_int\\write(text offset) != 0 || LowerOut\\text_word_to_int\\add(text "U, ") != 0 || LowerOut\\text_number_to_int\\write(text levels) != 0 || LowerOut\\text_word_to_int\\add(text "U, lm_a") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text ", ") != 0 || LowerOut\\text_number_to_int\\write(text count) != 0 || LowerOut\\text_word_to_int\\add(text "U)\\n") != 0))\n                    if: written_line != 0\n                      LowerOut\\text_to_int\\release(element_text)\n                      return: 2\n')
lay('walk.lm2', '                if: bare = 0 && LowerOut\\text_char_to_int\\put(text \')\') != 0\n                    return: 2\n                if: LowerOut\\text_word_to_int\\add(text "[0]") != 0\n                    return: 2\n', '                if: bare = 0 && LowerOut\\text_char_to_int\\put(text \')\') != 0\n                    return: 2\n                # where the value is a pointer to an Array, it is the address of the Array\'s header already: `@` adds no step\n                header :int 0\n                of_above :@WalkType Walk\\state_to_ref_type\\cell(state)\n                if: of_above != 0\n                    kept_callee :@KernelLmx state\\callee\n                    kept_wanted :@KernelLmx state\\wanted\n                    if: Walk\\state_slot_out_to_int\\type(state above of_above) = 0 && Walk\\state_array_pointer_to_int\\is(state of_above\\type) != 0\n                        header := 1\n                    state\\top := state\\top - 1U\n                    state\\callee := kept_callee\n                    state\\wanted := kept_wanted\n                if: header = 0 && LowerOut\\text_word_to_int\\add(text "[0]") != 0\n                    return: 2\n')
lay('interpreter.lm2', '                    if: measured_one = 0 && measured_at != (cast: (@@) holder\\storage)\n                        measured_one := Interpreter\\state_slot_to_ref_byte\\arrayed(state measured_at)\n', "                    if: measured_one = 0 && measured_at != (cast: (@@) holder\\storage)\n                        measured_one := Interpreter\\state_slot_to_ref_byte\\arrayed(state measured_at)\n                    # `@` over a value whose TYPE is a pointer to an Array, an element of an Array among them: the value is that Array's header\n                    if: measured_one = 0 && measured_at != (cast: (@@) holder\\storage)\n                        pointing :int Interpreter\\state_slot_to_int\\computed(state measured_at)\n                        if: pointing != Interpreter\\flows\\next\n                            return: pointing\n                        if: state\\answer\\type != 0 && Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0 && state\\answer\\magnitude != 0ULL\n                            pointer_fields :@KernelTypeFields (cast: (@KernelTypeFields) state\\answer\\type\\storage)\n                            pointee :@KernelLmx (cast: (@KernelLmx) (pointer_fields\\target)@)\n                            if: pointee != 0\n                                pointee_fields :@KernelTypeFields (cast: (@KernelTypeFields) pointee\\storage)\n                                if: pointee_fields\\family = Types\\arena_to_ref_lmx\\characters(arena) && pointee_fields\\axes != 0\n                                    measured_one := (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))\n")
print('pointer-array laid')
