# apply.py KERNELFOLDER: paths the interpreter did not find (opus's list, «a path whose Structure is not found»): a step through a pointer member of a Structure, `Holder\model\a`;
# a path begun by an element of an Array of pointers, `xs[1]\n`; the head path `S\int\a`, `S\(1)int\c`. interpreter.lm2; over 206 (c9e72137e) after mac-sonnet's root-field
import sys, os

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8').read()
count = 0


def lay(old, new):
    global text, count
    assert text.count(old) == 1, (text.count(old), old[:140])
    text = text.replace(old, new)
    count += 1


# a step through a pointer member
lay('''                if: Printer\\arena_place\\field(arena step) != Printer\\field\\group
                    return: Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena step))
''', '''                if: Printer\\arena_place\\field(arena step) != Printer\\field\\group
                    step_name :@KernelLmx Names\\arena_slot\\lookup(arena step)
                    directly :@KernelLmx Interpreter\\state_base_name_to_ref_lmx\\stepped(state base step_name)
                    if: directly != 0
                        return: directly
                    return: Interpreter\\state_base_name_to_ref_lmx\\pointed(state base step_name)
''')

lay('''                seen :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(walking base name)
                if: walking\\named != 1
                    return: 0
                return: seen
''', '''                seen :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(walking base name)
                if: walking\\named != 1
                    return: 0
                return: seen
            # the Structure that the pointer member name of base points at (html 5.5.1): its value is read, or computed where the graph holds the declaration yet
            pointed:
                arena :@KernelArena state\\arena
                if: base = 0 || name = 0
                    return: 0
                cells :@@ (cast: (@@) base\\storage)
                member :@@ 0
                at :size_t 0U
                while: at < length(base)
                    if: Names\\arena_slot\\lookup(arena cells + at) = name
                        if: member != 0
                            return: 0
                        member := cells + at
                    at := at + 1U
                if: member = 0
                    return: 0
                flow :int Interpreter\\flows\\next
                if: Printer\\arena_place\\field(arena member) = Printer\\field\\record
                    flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) member@) state\\answer)
                else:
                    if: Printer\\arena_place\\field(arena member) != Printer\\field\\declaration
                        return: 0
                    declared :@KernelLmx (cast: (@KernelLmx) member@)
                    parts :@@ (cast: (@@) declared\\storage)
                    if: length(declared) != 3U
                        return: 0
                    called :@KernelLmx 0
                    type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state Builder\\arena_place_declared_to_ref_lmx\\head(arena member @called))
                    if: type = 0 || Interpreter\\state_type_to_int\\pointered(state type) = 0
                        return: 0
                    seen_frame :@InterpreterFrame (cast: (@InterpreterFrame) Memory\\count_size\\allocate(1U sizeof(InterpreterFrame)))
                    if: seen_frame = 0
                        return: 0
                    Memory\\destination_value_count\\fill(seen_frame 0 sizeof(InterpreterFrame))
                    seen_frame\\group := base
                    seen_frame\\places := Graph\\arena_parent_count\\create(arena 0 0U)
                    reading :@InterpreterFrame state\\frame
                    state\\frame := seen_frame
                    flow := Interpreter\\flows\\memory
                    if: seen_frame\\places != 0
                        flow := Interpreter\\state_slot_to_int\\computed(state parts + 2U)
                    state\\frame := reading
                    Memory\\address\\free(seen_frame)
                if: flow != Interpreter\\flows\\next
                    return: 0
                if: Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) = 0 || state\\answer\\magnitude = 0ULL
                    return: 0
                pointee :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                if: Arena\\arena_address\\held_value(arena pointee) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0
                    return: 0
                if: Records\\value\\type_of(pointee) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                return: (cast: (@KernelLmx) pointee)
''')

# `xs[1]\\n`: the element is a pointer to a Structure
lay('''                    if: state\\aimed_type != 0 || state\\target = 0 || Records\\value\\type_of(state\\target) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path whose Structure is not found is not interpreted yet")''', '''                    if: state\\aimed_type != 0 && state\\target != 0 && Interpreter\\state_type_to_int\\pointered(state state\\aimed_type) != 0
                        through :int Interpreter\\state_type_record_value_to_int\\loaded(state state\\aimed_type state\\target state\\answer)
                        if: through != Interpreter\\flows\\next
                            return: through
                        if: state\\answer\\magnitude = 0ULL
                            return: Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")
                        led :@byte (cast: (@byte) (cast: (uintptr_t) state\\answer\\magnitude))
                        if: Arena\\arena_address\\held_value(arena led) = 0 && Interpreter\\frame_top_to_int\\owned(state\\frame state\\own_top) = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a pointer to what the interpreter holds no record of")
                        state\\target := led
                        state\\aimed_type := 0
                    if: state\\aimed_type != 0 || state\\target = 0 || Records\\value\\type_of(state\\target) != Types\\arena_to_ref_lmx\\structure(arena)
                        return: Interpreter\\state_rule_to_int\\refuse(state "a path whose Structure is not found is not interpreted yet")''')

# the head path: the walk to the base stops at the container, and the TYPE word counts in it
lay('''                i :size_t 1U
                while: base != 0 && i + 1U < length(holder)
                    base := Interpreter\\state_base_step_to_ref_lmx\\reached(state base steps + i)
                    i := i + 1U
                if: base = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a path whose Structure is not found is not interpreted yet")''', '''                i :size_t 1U
                reach :size_t length(holder) - 1U
                if: Interpreter\\state_holder_to_ref_lmx\\headed(state holder) != 0
                    reach := reach - 1U
                while: base != 0 && i < reach
                    base := Interpreter\\state_base_step_to_ref_lmx\\reached(state base steps + i)
                    i := i + 1U
                if: base = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a path whose Structure is not found is not interpreted yet")''')

start = text.index('                group_head :@KernelLmx 0\n                if: length(holder) > 2U && Printer\\arena_place\\field(arena steps + length(holder) - 2U)')
end = text.index('                if: Interpreter\\state_slot_to_int\\composed(state steps + length(holder) - 1U) != 0\n', start)
text = text[:start] + '''                # the system TYPE word that the step before the last one is headed by: the walk to base stopped before it
                group_head :@KernelLmx Interpreter\\state_holder_to_ref_lmx\\headed(state holder)
''' + text[end:]
count += 1

start = text.index('                    cells :@@ (cast: (@@) base\\storage)\n                    at :size_t 0U\n                    while: at < length(base)\n                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names')
end = text.index('                if: count != 1U\n                    return: Interpreter\\state_rule_to_int\\refuse(state "a path that names no one value', start)
text = text[:start] + '''                    cells :@@ (cast: (@@) base\\storage)
                    at :size_t 0U
                    # a head path counts the single declarations of the TYPE and the groups under the word, in order; `(n)` picks one of them
                    wanted :longlong -1LL
                    seen :longlong 0LL
                    head_type :@KernelLmx 0
                    if: group_head != 0
                        head_type := Types\\arena_bytes_description\\get(arena (cast: (@char) group_head\\storage) length(group_head))
                        if: Printer\\arena_place\\field(arena steps + length(holder) - 2U) = Printer\\field\\composite
                            counted :int Interpreter\\state_slot_to_int\\numbered(state steps + length(holder) - 2U)
                            if: counted != Interpreter\\flows\\next
                                return: counted
                            wanted := (cast: (longlong) state\\answer\\magnitude)
                    while: at < length(base)
                        if: group_head = 0
                            if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = last
                                found := cells + at
                                count := count + 1U
                        else:
                            group_here :int (cast: (int) (Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = group_head))
                            written_here :int 0
                            if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Records\\value\\type_of((cast: (@byte) cells[at])) = head_type
                                written_here := 1
                            if: group_here != 0 || written_here != 0
                                if: wanted < 0LL || seen = wanted
                                    if: written_here != 0 && Names\\arena_slot\\lookup(arena cells + at) = last
                                        found := cells + at
                                        count := count + 1U
                                    if: group_here != 0
                                        members :@KernelLmx (cast: (@KernelLmx) cells[at])
                                        member_cells :@@ (cast: (@@) members\\storage)
                                        m :size_t 0U
                                        while: m < length(members)
                                            if: Printer\\arena_place\\field(arena member_cells + m) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena member_cells + m) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena member_cells + m) ":=") != 0
                                                pair :@KernelLmx (cast: (@KernelLmx) member_cells[m])
                                                if: length(pair) = 2U && Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage)) = last && (Printer\\arena_place\\field(arena (cast: (@@) pair\\storage) + 1U) = Printer\\field\\literal || Printer\\arena_place\\field(arena (cast: (@@) pair\\storage) + 1U) = Printer\\field\\record)
                                                    found := (cast: (@@) pair\\storage) + 1U
                                                    count := count + 1U
                                                    of_group := 1
                                            m := m + 1U
                                seen := seen + 1LL
                        at := at + 1U
                    if: wanted >= 0LL && count = 0U
                        return: Interpreter\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                    ---
''' + text[end:]
count += 1

lay('''        state_slot_type_name_to_int:
            state :@InterpreterState''', '''        state_holder_to_ref_lmx:
            state :@InterpreterState
            holder :@KernelLmx
            return: @KernelLmx
            # the system TYPE word that heads the step before the last one, `S\\int\\a`, `S\\(1)int\\c`; 0 where the path has none
            headed:
                arena :@KernelArena state\\arena
                if: length(holder) < 3U
                    return: 0
                slot :@@ (cast: (@@) holder\\storage) + length(holder) - 2U
                word :@KernelLmx 0
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                    word := Names\\arena_slot\\lookup(arena slot)
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\composite
                    parts :@KernelLmx (cast: (@KernelLmx) slot@)
                    if: length(parts) = 2U && Printer\\arena_place\\field(arena (cast: (@@) parts\\storage) + 1U) = Printer\\field\\atom
                        word := Names\\arena_slot\\lookup(arena (cast: (@@) parts\\storage) + 1U)
                if: word = 0 || Printer\\arena_name\\composite(arena word) != 0 || Types\\arena_bytes_description\\get(arena (cast: (@char) word\\storage) length(word)) = 0
                    return: 0
                return: word
        ---
        state_slot_type_name_to_int:
            state :@InterpreterState''')

open(path, 'w', encoding='utf-8').write(text)
print('interp-path', count)
