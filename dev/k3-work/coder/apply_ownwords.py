"""A method needs a place of an owner only where a word of its text ends at that place.

The table of needed places (walk.lm2, state_table_to_int) marked a place for every word of the text that is spelled
as it: a method with its own `k`, or with a field `a\\k`, got the hidden formal of the root's `k`. Now a word that
names something of the body or of a level between the body and the owner is no read of the owner's place, and a
field of another Structure is none either.

Usage: python3 -I apply_ownwords.py TREE   (over the join of 226; TREE holds apply_rootowner.py already)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:120])
    s = s.replace(old, new)


# 1. the word of the text: is it the body's own name, or a field of another Structure?
sub('''                            word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + start stop - start)
                            if: word != 0
                                place_at :size_t 0U
                                while: place_at < table\\place_count
                                    if: (cast: (@byte) table\\places[place_at]) = (cast: (@byte) word)
                                        table\\masks[node_at * table\\words + place_at / 64U] := table\\masks[node_at * table\\words + place_at / 64U] | ((cast: (ulonglong) 1) << (place_at % 64U))
                                    place_at := place_at + 1U
''', '''                            word :@KernelLmx Names\\arena_bytes_count\\intern(arena chars + start stop - start)
                            if: word != 0
                                # a word after a `\\` is a field (2 where the `\\` leads the text, a read of the graph); a word without one may be a name of the body itself
                                stepped :int 0
                                if: start > 0U && chars[start - 1U] = '\\\\'
                                    stepped := 1
                                    if: start = 1U
                                        stepped := 2
                                if: stepped = 0 && start = 0U
                                    step_of :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) cells_node))
                                    if: step_of != 0 && Printer\\arena_name\\composite(arena step_of) = 0 && length(step_of) = 1U && ((cast: (@char) step_of\\storage))[0] = '\\\\'
                                        # `\\name` alone is a `\\` of one cell, a read of the lexical scope above in the graph; after another step it is a field
                                        if: length(cells_node) = 1U
                                            stepped := 2
                                        else: if: position > 0U
                                            stepped := 1
                                # a word that reads nothing: in a comment or a literal, a label or a failure name, the name of an input in a call's list
                                own_word :int Walk\\state_word_to_int_silent\\said(state stack positions depth node word)
                                if: stepped = 0 && own_word = 0
                                    own_word := Walk\\state_word_to_int_own\\held(state stack positions depth word)
                                    over :@KernelLmx node\\parent
                                    while: own_word = 0 && over != 0 && (cast: (@byte) over) != (cast: (@byte) owner) && (cast: (@byte) node) != (cast: (@byte) owner)
                                        if: Walk\\state_holder_name_to_ref_lmx\\level(state over word) != 0
                                            own_word := 1
                                        over := over\\parent
''')

# 2. nothing is found for an own name; a field that no step before names is no name of the owner; the place is marked here
sub('''                                if: start > 0U && chars[start - 1U] = '\\\\' && path_node != 0
                                    found := Walk\\state_holder_name_to_ref_lmx\\level(state path_node word)
                                else:
''', '''                                if: own_word = 0 && start > 0U && chars[start - 1U] = '\\\\' && path_node != 0
                                    found := Walk\\state_holder_name_to_ref_lmx\\level(state path_node word)
                                else: if: own_word = 0
''')
sub('''                                                level_at := level_at + 1U
                                            if: found != 0
                                                level_node := level_node\\parent
                                path_node := found
''', '''                                                level_at := level_at + 1U
                                            if: found != 0
                                                level_node := level_node\\parent
                                if: stepped = 1 && path_node = 0 && found != 0 && found\\parent != 0 && (cast: (@byte) found\\parent) = (cast: (@byte) owner)
                                    found := 0
                                # the place is read where the word is a name the body does not hold itself, or a field of the owner
                                if: own_word = 0 && (stepped = 0 || (stepped = 1 && found != 0 && (cast: (@byte) found\\parent) = (cast: (@byte) owner)))
                                    place_at :size_t 0U
                                    while: place_at < table\\place_count
                                        if: (cast: (@byte) table\\places[place_at]) = (cast: (@byte) word)
                                            table\\masks[node_at * table\\words + place_at / 64U] := table\\masks[node_at * table\\words + place_at / 64U] | ((cast: (ulonglong) 1) << (place_at % 64U))
                                        place_at := place_at + 1U
                                path_node := found
''')

# 3. the names a body holds itself
groups = '''        # THE NAMES A BODY HOLDS ITSELF: a declaration or a record, a loop head in parentheses, the names of a block headed by a TYPE (`int: a b`, `int: a := 3`), under `@` or `const`
        state_slot_name_to_int_declaring:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            depth :size_t
            return: int
            declares:
                arena :@KernelArena state\\arena
                kind :int Printer\\arena_place\\field(arena slot)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: kind = Printer\\field\\declaration || kind = Printer\\field\\record
                    return: (cast: (int) (label = name))
                if: depth > 8U || (kind != Printer\\field\\frame && kind != Printer\\field\\group)
                    return: 0
                block :int 0
                if: kind = Printer\\field\\frame
                    if: label = 0 || Printer\\arena_name\\composite(arena label) != 0
                        return: 0
                    block := Walk\\lmx_word_to_int\\type_word(label)
                    if: block = 0 && Printer\\arena_name_word\\equals(arena label "const") = 0 && (length(label) = 0U || (cast: (@char) label\\storage)[0] != '@')
                        return: 0
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) held\\storage)
                at :size_t 0U
                while: at < length(held)
                    if: block != 0 && Walk\\state_slot_name_to_int_declaring\\named(state cells + at name) != 0
                        return: 1
                    if: Walk\\state_slot_name_to_int_declaring\\declares(state cells + at name depth + 1U) != 0
                        return: 1
                    at := at + 1U
                return: 0
            # 1 where the cell of such a block is the name, or gives it a first value
            named:
                arena :@KernelArena state\\arena
                kind :int Printer\\arena_place\\field(arena slot)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: kind = Printer\\field\\atom
                    return: (cast: (int) (label = name))
                if: kind != Printer\\field\\frame || label = 0 || Printer\\arena_name_word\\equals(arena label ":=") = 0
                    return: 0
                held :@KernelLmx (cast: (@KernelLmx) slot@)
                if: held = 0 || Records\\value\\type_of((cast: (@byte) held)) != Types\\arena_to_ref_lmx\\structure(arena) || length(held) = 0U
                    return: 0
                first :@@ (cast: (@@) held\\storage)
                return: (cast: (int) (Printer\\arena_place\\field(arena first) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena first) = name))
        ---
        state_word_to_int_silent:
            state :@WalkState
            stack :@@
            positions :@size_t
            depth :size_t
            node :@KernelLmx
            word :@KernelLmx
            return: int
            said:
                arena :@KernelArena state\\arena
                list :@KernelLmx (cast: (@KernelLmx) stack[depth - 1U])
                cells :@@ (cast: (@@) list\\storage)
                at :size_t positions[depth - 1U] - 1U
                kind :int Printer\\arena_place\\field(arena cells + at)
                if: kind = Printer\\field\\comment || kind = Printer\\field\\literal
                    return: 1
                # the head of a label: a frame whose one cell is the block it names
                if: kind = Printer\\field\\frame && Names\\arena_slot\\lookup(arena cells + at) = word
                    held :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                    if: held != 0 && Records\\value\\type_of((cast: (@byte) held)) = Types\\arena_to_ref_lmx\\structure(arena) && length(held) = 1U
                        inner :@@ (cast: (@@) held\\storage)
                        inner_name :@KernelLmx Names\\arena_slot\\lookup(arena inner)
                        if: Printer\\arena_place\\field(arena inner) = Printer\\field\\frame && inner_name != 0 && Walk\\lmx_text_to_int\\among(inner_name "retryable while for each") != 0
                            return: 1
                if: depth < 2U
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) stack[depth - 2U])
                over_cells :@@ (cast: (@@) over\\storage)
                over_at :size_t positions[depth - 2U] - 1U
                over_name :@KernelLmx Names\\arena_slot\\lookup(arena over_cells + over_at)
                if: Printer\\arena_place\\field(arena over_cells + over_at) != Printer\\field\\frame || over_name = 0 || Printer\\arena_name\\composite(arena over_name) != 0
                    return: 0
                if: kind = Printer\\field\\atom && Walk\\lmx_text_to_int\\among(over_name "break continue redo retry throws catch") != 0
                    return: 1
                if: kind = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena over_name "catch") != 0 && Names\\arena_slot\\lookup(arena cells + at) = word
                    return: 1
                # `f(name := value)`: the atom is the first cell of the `:=`, which stands directly in the list of a call, and the called method has an input of the name
                if: at != 0U || depth < 3U || kind != Printer\\field\\atom || Printer\\arena_name_word\\equals(arena over_name ":=") = 0
                    return: 0
                call_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 3U])
                call_cells :@@ (cast: (@@) call_list\\storage)
                call_at :size_t positions[depth - 3U] - 1U
                call_name :@KernelLmx Names\\arena_slot\\lookup(arena call_cells + call_at)
                if: Printer\\arena_place\\field(arena call_cells + call_at) != Printer\\field\\frame || call_name = 0 || Printer\\arena_name\\composite(arena call_name) != 0
                    return: 0
                if: Unit\\state_slot_to_int\\method(state call_cells + call_at) != 0
                    return: 0
                target :@KernelLmx 0
                path_name :@KernelLmx 0
                if: depth >= 4U && call_at > 0U
                    path_name := Names\\arena_address\\lookup(arena (cast: (@) call_list))
                if: path_name != 0 && Printer\\arena_name\\composite(arena path_name) = 0 && length(path_name) = 1U && ((cast: (@char) path_name\\storage))[0] = '\\\\'
                    head_name :@KernelLmx Names\\arena_slot\\lookup(arena call_cells)
                    upper :@KernelLmx node
                    while: target = 0 && head_name != 0 && upper != 0
                        target := Walk\\state_holder_name_to_ref_lmx\\level(state upper head_name)
                        upper := upper\\parent
                    step :size_t 1U
                    while: target != 0 && step <= call_at
                        step_name :@KernelLmx Names\\arena_slot\\lookup(arena call_cells + step)
                        if: step_name = 0
                            return: 0
                        target := Walk\\state_holder_name_to_ref_lmx\\level(state target step_name)
                        step := step + 1U
                else:
                    above :@KernelLmx node
                    while: target = 0 && above != 0
                        target := Walk\\state_holder_name_to_ref_lmx\\level(state above call_name)
                        above := above\\parent
                if: target = 0 || (cast: (@byte) target) = (cast: (@byte) (cast: (@KernelLmx) (call_cells + call_at)@))
                    return: 0
                if: Walk\\state_holder_name_to_ref_lmx\\level(state target word) != 0
                    return: 1
                if: target\\parent != 0 && Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @target)) = 0 && Walk\\state_holder_name_to_ref_lmx\\level(state target\\parent word) != 0
                    return: 1
                return: 0
        ---
        state_word_to_int_own:
            state :@WalkState
            stack :@@
            positions :@size_t
            depth :size_t
            name :@KernelLmx
            return: int
            # 1 where the word at the current place of the scan of a body names a place the body holds itself: declared before it at one of its levels, or the name in the declaration it stands in
            held:
                arena :@KernelArena state\\arena
                level :size_t 0U
                while: level < depth
                    list :@KernelLmx (cast: (@KernelLmx) stack[level])
                    cells :@@ (cast: (@@) list\\storage)
                    now :size_t positions[level] - 1U
                    at :size_t 0U
                    while: at < now
                        if: Walk\\state_slot_name_to_int_declaring\\declares(state cells + at name 0U) != 0
                            return: 1
                        at := at + 1U
                    level := level + 1U
                here_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 1U])
                here_cells :@@ (cast: (@@) here_list\\storage)
                here_at :size_t positions[depth - 1U] - 1U
                here_kind :int Printer\\arena_place\\field(arena here_cells + here_at)
                if: here_kind = Printer\\field\\declaration || here_kind = Printer\\field\\record
                    return: (cast: (int) (Names\\arena_slot\\lookup(arena here_cells + here_at) = name))
                if: depth < 2U
                    return: 0
                over_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 2U])
                over_cells :@@ (cast: (@@) over_list\\storage)
                over_at :size_t positions[depth - 2U] - 1U
                over_kind :int Printer\\arena_place\\field(arena over_cells + over_at)
                over_name :@KernelLmx Names\\arena_slot\\lookup(arena over_cells + over_at)
                if: here_at = 0U && (over_kind = Printer\\field\\declaration || over_kind = Printer\\field\\record)
                    return: (cast: (int) (over_name = name))
                if: over_kind = Printer\\field\\frame && over_name != 0 && Printer\\arena_name\\composite(arena over_name) = 0 && Walk\\lmx_word_to_int\\type_word(over_name) != 0
                    return: (cast: (int) (here_kind = Printer\\field\\atom))
                if: here_at != 0U || depth < 3U || over_kind != Printer\\field\\frame || over_name = 0 || Printer\\arena_name_word\\equals(arena over_name ":=") = 0
                    return: 0
                top_list :@KernelLmx (cast: (@KernelLmx) stack[depth - 3U])
                top_cells :@@ (cast: (@@) top_list\\storage)
                top_at :size_t positions[depth - 3U] - 1U
                top_name :@KernelLmx Names\\arena_slot\\lookup(arena top_cells + top_at)
                return: (cast: (int) (Printer\\arena_place\\field(arena top_cells + top_at) = Printer\\field\\frame && top_name != 0 && Printer\\arena_name\\composite(arena top_name) = 0 && Walk\\lmx_word_to_int\\type_word(top_name) != 0))
        ---
'''
sub('''        state_table_size_to_int:
            state :@WalkState
''', groups + '''        state_table_size_to_int:
            state :@WalkState
''')

p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied ownwords')
