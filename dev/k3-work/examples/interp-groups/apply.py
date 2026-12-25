# apply.py KERNELFOLDER: paths of the interpreter that name members of type groups (mac-opus's list): `S\int\a` read and written, `\a` of an outer level. interpreter.lm2;
# over 204 (10c3b39fc)
import sys, os

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8').read()
count = 0


def lay(old, new):
    global text, count
    assert text.count(old) == 1, (text.count(old), old[:140])
    text = text.replace(old, new)
    count += 1


# a member of a type group, `S\int\a`: the group holds pairs `a := 4`, whose value is the second cell
lay('''                    last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                    cells :@@ (cast: (@@) base\\storage)
                    at :size_t 0U
                    while: at < length(base)
                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = last
                            found := cells + at
                            count := count + 1U
''', '''                    last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 1U)
                    cells :@@ (cast: (@@) base\\storage)
                    at :size_t 0U
                    while: at < length(base)
                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = last
                            found := cells + at
                            count := count + 1U
                        if: group_head != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) != 0 && Printer\\arena_name\\composite(arena Names\\arena_slot\\lookup(arena cells + at)) = 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + at) ":=") != 0
                            pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                            if: length(pair) = 2U && Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage)) = last && (Printer\\arena_place\\field(arena (cast: (@@) pair\\storage) + 1U) = Printer\\field\\literal || Printer\\arena_place\\field(arena (cast: (@@) pair\\storage) + 1U) = Printer\\field\\record)
                                found := (cast: (@@) pair\\storage) + 1U
                                count := count + 1U
                                of_group := 1
''')
lay('''                count :size_t 0U
                if: Interpreter\\state_slot_to_int\\composed(state steps + length(holder) - 1U) != 0
''', '''                count :size_t 0U
                of_group :int 0
                # the TYPE word that the step before the last one is, asked once: a computed step, `(f(x))`, has no name
                group_head :@KernelLmx 0
                if: length(holder) > 2U && Printer\\arena_place\\field(arena steps + length(holder) - 2U) = Printer\\field\\atom
                    before_last :@KernelLmx Names\\arena_slot\\lookup(arena steps + length(holder) - 2U)
                    if: before_last != 0 && Printer\\arena_name\\composite(arena before_last) = 0 && Types\\arena_bytes_description\\get(arena (cast: (@char) before_last\\storage) length(before_last)) != 0
                        group_head := before_last
                if: Interpreter\\state_slot_to_int\\composed(state steps + length(holder) - 1U) != 0
''')
lay('''                state\\target := (cast: (@byte) found@)
                state\\aimed_type := 0
                return: Interpreter\\flows\\next
        ---
        # a place declared''', '''                state\\target := (cast: (@byte) found@)
                state\\aimed_type := 0
                # a member of a group is of the TYPE its group is headed by (the compiled code writes it so)
                if: of_group != 0
                    state\\aimed_type := Interpreter\\state_word_to_ref_lmx\\typed(state group_head)
                return: Interpreter\\flows\\next
        ---
        # a place declared''')

# the leading `\\a` finds a member of a type group of an outer level, its value the second cell of its pair; only the path of one step asks for it
lay('''            declared_in_graph:''', '''            member_above:
                arena :@KernelArena state\\arena
                here :@KernelLmx state\\frame\\group
                while: here != 0
                    cells :@@ (cast: (@@) here\\storage)
                    at :size_t 0U
                    while: at < length(here)
                        head_name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                        if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && head_name != 0 && Printer\\arena_name\\composite(arena head_name) = 0 && Types\\arena_bytes_description\\get(arena (cast: (@char) head_name\\storage) length(head_name)) != 0
                            grouped :@KernelLmx (cast: (@KernelLmx) cells[at])
                            member :size_t 0U
                            while: member < length(grouped)
                                pair_cell :@@ (cast: (@@) grouped\\storage) + member
                                if: Printer\\arena_place\\field(arena pair_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena pair_cell) ":=") != 0
                                    pair :@KernelLmx (cast: (@KernelLmx) pair_cell@)
                                    if: length(pair) = 2U && Names\\arena_slot\\lookup(arena (cast: (@@) pair\\storage)) = name
                                        # a member of a group is of the TYPE its group is headed by
                                        state\\aimed_type := Interpreter\\state_word_to_ref_lmx\\typed(state head_name)
                                        return: (cast: (@@) pair\\storage) + 1U
                                member := member + 1U
                        at := at + 1U
                    here := here\\parent
                return: 0
            declared_in_graph:''')

lay('''                        source :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state Names\\arena_slot\\lookup(arena steps))
''', '''                        source :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state Names\\arena_slot\\lookup(arena steps))
                        if: source = 0
                            source := Interpreter\\state_name_to_ref_ref\\member_above(state Names\\arena_slot\\lookup(arena steps))
''')

lay('''                        source :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
''', '''                        source :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
                        if: source = 0
                            source := Interpreter\\state_name_to_ref_ref\\member_above(state Names\\arena_slot\\lookup(arena (cast: (@@) holder\\storage)))
''')

open(path, 'w', encoding='utf-8').write(text)
print('interp-groups', count)
