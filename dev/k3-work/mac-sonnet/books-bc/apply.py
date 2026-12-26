# apply.py KERNELFOLDER, over 218 (05ae3c39d2), after nothing else of mac-sonnet. NOT PROVEN yet. The interpreter's silent faults of the check of the books:
# 1. s2408/03a  a store by a path into a place under `immutable` is refused, the translator's question and words (one method in modifiers.lm2, asked by both).
# 2. s1801/02b  a second handler of one failure among the catch containers of a block is refused, the translator's words.
# 3. s2148/01b  the offset of several coordinates does not wrap: it is past the Array's end, the failure `interpreter` (LMX_semantics :2156).
# 4. s2177/01b  `type(p)` of a pointer place to an Array is the pointer's TYPE, not the Array's.
# 5. s2433/02a  single wrappers round the right side of a group assignment go: `(x y) := (((y x)))`.
# 6. s0254/01b  two addresses compare as addresses, whatever they point to.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# 1. immutable
lay('modifiers.lm2', '''        arena_name_to_int:
''', '''        arena_node_to_int:
            arena :@KernelArena
            node :@KernelLmx
            return: int
            # 1 where node or a Structure above it is the body of `immutable`: what stands under the mark is one constructed value that nothing changes
            frozen:
                above :@KernelLmx node
                while: above != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        return: 1
                    above := above\\parent
                return: 0
        ---
        arena_name_to_int:
''')
lay('walk.lm2', '''            holds:
                arena :@KernelArena state\\arena
                above :@KernelLmx node
                while: above != 0
                    label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) above))
                    if: label != 0 && Printer\\arena_name_word\\equals(arena label "immutable") != 0
                        return: 1
                    above := above\\parent
                return: 0
''', '''            holds:
                return: Modifiers\\arena_node_to_int\\frozen(state\\arena node)
''')
lay('layout.lm2', '''            path_base :@KernelLmx
''', '''            path_base :@KernelLmx
            # the Structure whose field the last target by a path named, 0 for any other target: a store asks whether it is immutable
            stored_into :@KernelLmx
''')
lay('interpreter.lm2', '''                state\\path_base := 0
                state\\structured_count := 0U
''', '''                state\\path_base := 0
                state\\stored_into := 0
                state\\structured_count := 0U
''')
lay('interpreter.lm2', '''            targeted:
                arena :@KernelArena state\\arena
                state\\target := 0
                state\\aimed_type := 0
''', '''            targeted:
                arena :@KernelArena state\\arena
                state\\target := 0
                state\\aimed_type := 0
                state\\stored_into := 0
''')
lay('interpreter.lm2', '''                    state\\path_base := base
                    return: Interpreter\\state_slot_to_int\\element(state closing)
''', '''                    state\\path_base := base
                    indexed :int Interpreter\\state_slot_to_int\\element(state closing)
                    state\\stored_into := base
                    return: indexed
''')
lay('interpreter.lm2', '''                state\\target := (cast: (@byte) found@)
                state\\aimed_type := 0
                # a member of a group is of the TYPE its group is headed by (the compiled code writes it so)''', '''                state\\target := (cast: (@byte) found@)
                state\\aimed_type := 0
                state\\stored_into := base
                # a member of a group is of the TYPE its group is headed by (the compiled code writes it so)''')
FROZEN = '''if: state\\stored_into != 0 && Modifiers\\arena_node_to_int\\frozen(state\\arena state\\stored_into) != 0
'''
lay('interpreter.lm2', '''                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
                    if: flow = Interpreter\\flows\\next
''', '''                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
                    if: flow = Interpreter\\flows\\next && state\\stored_into != 0 && Modifiers\\arena_node_to_int\\frozen(state\\arena state\\stored_into) != 0
                        flow := Interpreter\\state_rule_to_int\\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
                    if: flow = Interpreter\\flows\\next
''')
lay('interpreter.lm2', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
                if: aimed != Interpreter\\flows\\next
                    return: aimed
''', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
                if: aimed != Interpreter\\flows\\next
                    return: aimed
                ''' + FROZEN + '''                    return: Interpreter\\state_rule_to_int\\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
''')
lay('interpreter.lm2', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
                if: aimed != Interpreter\\flows\\next
                    return: aimed
''', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
                if: aimed != Interpreter\\flows\\next
                    return: aimed
                ''' + FROZEN + '''                    return: Interpreter\\state_rule_to_int\\refuse(state "the place is immutable: nothing writes it (LMX_semantics :1548)")
''')

# 2. two handlers of one failure
lay('interpreter.lm2', '''                        if: handler = 0
                            return: flow
                        state\\skip_to := 0
                        # the places of the catch container are those of the handler: a block round it
''', '''                        if: handler = 0
                            return: flow
                        if: Interpreter\\state_structure_name_to_int\\twice(state code failed) != 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a second handler of one failure at the level of one block")
                        state\\skip_to := 0
                        # the places of the catch container are those of the handler: a block round it
''')
lay('interpreter.lm2', '''        state_structure_name_at_to_ref_lmx:
''', '''        state_structure_name_to_int:
            state :@InterpreterState
            code :@KernelLmx
            name :@KernelLmx
            return: int
            # 1 where more than one handler of the failure name stands among the catch containers of the block
            twice:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) code\\storage)
                seen :int 0
                over :size_t 0U
                while: over < length(code)
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + over)
                    if: word != 0 && Printer\\arena_place\\field(arena cells + over) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "catch") != 0
                        container :@KernelLmx (cast: (@KernelLmx) cells[over])
                        bodies :@@ (cast: (@@) container\\storage)
                        in_it :size_t 0U
                        while: in_it < length(container)
                            if: Printer\\arena_place\\field(arena bodies + in_it) = Printer\\field\\frame && Names\\arena_slot\\lookup(arena bodies + in_it) = name
                                seen := seen + 1
                            in_it := in_it + 1U
                    over := over + 1U
                return: (cast: (int) (seen > 1))
        ---
        state_structure_name_at_to_ref_lmx:
''')

# 3. the offset of several coordinates
lay('interpreter.lm2', '''                    offset := offset * extent + (cast: (size_t) answer\\magnitude)
                    at := at + 1U
                # several coordinates make the offset''', '''                    # «Index computation must not wrap an invalid mathematical result into a valid element» (LMX_semantics :2156)
                    if: extent != 0U && offset > ((cast: (size_t) -1) - (cast: (size_t) answer\\magnitude)) / extent
                        return: Interpreter\\state_failure_to_int\\raised(state)
                    offset := offset * extent + (cast: (size_t) answer\\magnitude)
                    at := at + 1U
                # several coordinates make the offset''')

# 4. type(p)
lay('interpreter.lm2', '''                measured :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells)
                if: measured != 0
                    described := Records\\value\\type_of(measured)
''', '''                measured :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells)
                # a pointer place to an Array has the TYPE of the pointer, not of the Array it points to, as sizeof measures it
                if: measured != 0 && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                    here :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena cells))
                    if: here != 0 && here@ != 0 && Interpreter\\state_type_to_ref_lmx\\behind(state Records\\value\\type_of((cast: (@byte) here@))) != 0
                        measured := 0
                if: measured != 0
                    described := Records\\value\\type_of(measured)
''')

# 5. wrappers round the right side
lay('interpreter.lm2', '''                else:
                    rights := (cast: (@KernelLmx) (cells + 1U)@)
                if: length(lefts) != length(rights)
''', '''                else:
                    rights := (cast: (@KernelLmx) (cells + 1U)@)
                    # single wrappers go, the group of the values stays: `(((y x)))` is `(y x)`
                    while: length(rights) = 1U && Printer\\arena_place\\field(arena (cast: (@@) rights\\storage)) = Printer\\field\\group
                        rights := (cast: (@KernelLmx) ((cast: (@@) rights\\storage))[0])
                if: length(lefts) != length(rights)
''')

# 6. two addresses
lay('interpreter.lm2', '''                    if: right = 0 || (Interpreter\\state_type_type_to_int\\passes(state left\\type right\\type) = 0 && (left\\type != 0 || left\\magnitude != 0ULL) && (right\\type != 0 || right\\magnitude != 0ULL))
''', '''                    # two addresses compare as addresses, whatever they point to
                    if: right = 0 || (Interpreter\\state_type_type_to_int\\passes(state left\\type right\\type) = 0 && (left\\type != 0 || left\\magnitude != 0ULL) && (right\\type != 0 || right\\magnitude != 0ULL) && (Interpreter\\state_type_to_int\\pointered(state left\\type) = 0 || Interpreter\\state_type_to_int\\pointered(state right\\type) = 0))
''')
print('books-bc laid')
