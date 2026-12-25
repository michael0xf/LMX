# apply.py KERNELFOLDER, interpreter.lm2 over 207 (d68226d63), with or without ../root-field (in 208):
# - a written list with calls as an actual of an Array input, `f([g() 2])`: filled in the caller's frame, in the order written;
# - `(p q r) := f()`: a returned group is assigned by position;
# - `g[i]` where g :lmx holds a Structure: its i-th field
import sys, os

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8').read()


def lay(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old[:140])
    text = text.replace(old, new)


# 1. lists with calls
lay('''            # whether the cell is `until: c`
            postcondition:''', '''            # whether the cell is a written list one of whose items is a call: it is filled in the caller's frame, where the call's names are seen
            call_list:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\square
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: word = 0 || Printer\\arena_name_word\\equals(arena word "[") = 0
                    return: 0
                items :@KernelLmx (cast: (@KernelLmx) slot@)
                at :size_t 0U
                while: at < length(items)
                    if: Interpreter\\state_slot_to_int\\calling(state (cast: (@@) items\\storage) + at) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # whether the cell is `until: c`
            postcondition:''')
lay('''                            passed :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state valued)
                            if: passed = 0 && Interpreter\\state_group_position_to_int\\typed_by_input(state callee\\parent target) != 0
                                passed := Interpreter\\state_slot_to_ref_byte\\written_text(state valued)
                            if: passed != 0
                                Interpreter\\state_value_object_to_int\\handed(state state\\answer passed)
                            else:
                                flow := Interpreter\\state_slot_to_int\\computed(state valued)
                            ---
''', '''                            listed_as :@KernelLmx 0
                            if: Interpreter\\state_slot_to_int\\call_list(state valued) != 0
                                listed_as := Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target)
                            passed :@byte 0
                            if: listed_as != 0
                                flow := Interpreter\\state_type_slot_to_int\\listed(state listed_as valued)
                                if: flow = Interpreter\\flows\\next
                                    passed := state\\target
                                ---
                            else:
                                passed := Interpreter\\state_slot_to_ref_byte\\arrayed(state valued)
                                if: passed = 0 && Interpreter\\state_group_position_to_int\\typed_by_input(state callee\\parent target) != 0
                                    passed := Interpreter\\state_slot_to_ref_byte\\written_text(state valued)
                                ---
                            if: flow = Interpreter\\flows\\next
                                if: passed != 0
                                    Interpreter\\state_value_object_to_int\\handed(state state\\answer passed)
                                else:
                                    flow := Interpreter\\state_slot_to_int\\computed(state valued)
                                ---
''')
lay('''        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''', '''        state_group_position_to_ref_lmx:
            state :@InterpreterState
            group :@KernelLmx
            position :size_t
            return: @KernelLmx
            # the TYPE the input at position is declared with where that is an Array; 0 for any other
            input_array:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\declaration
                        if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena cells + at)) = 0
                            if: seen = position
                                declared :@KernelLmx 0
                                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)
                                # `xs :[]int` stands as the record of its place already: its own TYPE is the answer
                                type :@KernelLmx Records\\value\\type_of((cast: (@byte) (cells + at)@))
                                if: head != 0
                                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                                if: type = 0 || Interpreter\\state_type_to_ref_lmx\\element(state type) = 0
                                    return: 0
                                return: type
                            seen := seen + 1U
                        ---
                    at := at + 1U
                return: 0
        ---
        # AN INPUT THAT IS ANOTHER INPUT'S TYPE''')

# 2. a returned group assigned by position
lay('''                lefts :@KernelLmx (cast: (@KernelLmx) cells@)
                if: Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\group
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                rights :@KernelLmx (cast: (@KernelLmx) (cells + 1U)@)
                if: length(lefts) != length(rights) || length(lefts) = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                right_cells :@@ (cast: (@@) rights\\storage)
''', '''                lefts :@KernelLmx (cast: (@KernelLmx) cells@)
                # the values: a group written on the right, or the Structure that an expression there gives, `(p q r) := f()`, taken by position
                rights :@KernelLmx 0
                given :int 0
                if: Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\group
                    got :int Interpreter\\state_slot_to_int\\computed(state cells + 1U)
                    if: got != Interpreter\\flows\\next
                        return: got
                    if: Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) = 0 || state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                    rights := (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: Records\\value\\type_of((cast: (@byte) rights)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                    given := 1
                else:
                    rights := (cast: (@KernelLmx) (cells + 1U)@)
                if: length(lefts) != length(rights) || length(lefts) = 0U
                    return: Interpreter\\state_rule_to_int\\refuse(state "an assignment of this form is not interpreted yet")
                right_cells :@@ (cast: (@@) rights\\storage)
''')
lay('''                    copies[at] := 0
                    one :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\instance_at(state right_cells + at)
                    if: one != 0
''', '''                    copies[at] := 0
                    if: given != 0
                        flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) right_cells[at]) held + at)
                        at := at + 1U
                        continue
                    one :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\instance_at(state right_cells + at)
                    if: one != 0
''')

# 3. a field of a Structure by its number, through a `lmx` place
lay('''                if: kind = 0 && more = 0U && Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) != 0
                    # `p[i]` is what stands i of its TYPE after p''', '''                if: kind = 0 && more = 0U && Records\\value\\type_of(record) = Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    # `g[i]` of a `lmx` place is the i-th field of the Structure it holds
                    seen_place :int Interpreter\\state_from_found_to_int\\needed(state state\\frame found)
                    if: seen_place != Interpreter\\flows\\next
                        return: seen_place
                    numbered_at :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) holder\\storage))
                    if: numbered_at != Interpreter\\flows\\next
                        return: numbered_at
                    if: state\\answer\\floating != 0 || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0 || (state\\answer\\negative != 0 && state\\answer\\magnitude != 0ULL)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index that is no integer is not interpreted yet")
                    field_at :ulonglong state\\answer\\magnitude
                    loaded_at :int Interpreter\\state_record_value_to_int\\loaded(state record state\\answer)
                    if: loaded_at != Interpreter\\flows\\next
                        return: loaded_at
                    if: state\\answer\\magnitude = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                    whole :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                    if: Records\\value\\type_of((cast: (@byte) whole)) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index of what is no Array of a system TYPE or of pointers is not interpreted yet")
                    if: field_at >= (cast: (ulonglong) length(whole))
                        return: Interpreter\\state_failure_to_int\\raised(state)
                    state\\target := (cast: (@byte) ((cast: (@@) whole\\storage))[(cast: (size_t) field_at)])
                    state\\aimed_type := 0
                    state\\aimed_at := 0
                    return: Interpreter\\flows\\next
                if: kind = 0 && more = 0U && Interpreter\\state_type_to_int\\pointered(state Records\\value\\type_of(record)) != 0
                    # `p[i]` is what stands i of its TYPE after p''')
open(path, 'w', encoding='utf-8', newline='\n').write(text)
print('lists-groups laid')
