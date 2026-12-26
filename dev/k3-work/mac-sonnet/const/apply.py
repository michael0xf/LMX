# apply.py KERNELFOLDER, over 218 (05ae3c39d2) with book-finds, bigint-view and books-bc. NOT PROVEN yet.
# `const` protects a binding (LMX_semantics :1640, :1648): nothing writes it by its bare name, in both roads; a path `\` and a write through a
# pointer follow the slot's and the target's rules. A method inside `const:` is written into the C like any other.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


# the one question, asked by the walk and by the interpreter
lay('walk.lm2', '''        state_name_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: int
            forwards:
''', '''        state_name_to_int_const:
            state :@WalkState
            name :@KernelLmx
            return: int
            # 1 where the declaration that binds name here stands in a `const:` block
            bound:
                if: name = 0
                    return: 0
                arena :@KernelArena state\\arena
                kept :@KernelLmx state\\wanted
                state\\wanted := name
                met :c.NameHit sys.c\\zero(c.NameHit)
                found :int Walk\\state_into_to_int\\find(state @met)
                state\\wanted := kept
                if: (found != 1 && found != 2) || met\\owner = 0
                    return: 0
                label :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) met\\owner))
                return: (cast: (int) (label != 0 && Printer\\arena_name_word\\equals(arena label "const") != 0))
        ---
        state_name_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: int
            forwards:
''')
# the translator: a write by a bare name, one target or a group of them
lay('walk.lm2', '''                if: Walk\\state_slot_to_int\\lacking(state slot) != 0
                    return: 1
                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
''', '''                if: Walk\\state_slot_to_int\\lacking(state slot) != 0
                    return: 1
                # `const` protects a binding: nothing writes it by its bare name (LMX_semantics :1640, :1648)
                if: Walk\\lmx_text_to_int\\among(word ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var") != 0 && length(body) != 0U
                    written :@@ inner
                    named_count :size_t 1U
                    if: Printer\\arena_place\\field(arena inner) = Printer\\field\\group
                        several :@KernelLmx (cast: (@KernelLmx) inner@)
                        written := (cast: (@@) several\\storage)
                        named_count := length(several)
                    each_named :size_t 0U
                    while: each_named < named_count
                        if: Printer\\arena_place\\field(arena written + each_named) = Printer\\field\\atom && Walk\\state_name_to_int_const\\bound(state Names\\arena_slot\\lookup(arena written + each_named)) != 0
                            state\\wanted := Names\\arena_slot\\lookup(arena written + each_named)
                            return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")
                        each_named := each_named + 1U
                # a group at the left, or the bare name of a Structure there: the group assignment (state_many_text_to_int)
''')
# a method inside a modifier block is a method like any other
lay('l1_emit_fn.lm2', '''                    else:
                        if: L1EmitDecl\\code_child\\check(arena member) != 0''', '''                    else:
                        # a method inside `const:` or `immutable:` is a method like any other: the block's own members are pushed
                        if: L1EmitDecl\\modifier\\kind(arena member) != 0
                            if: L1EmitFn\\pushing\\children(unit (cast: (@KernelLmx) member@)) != 0
                                return: 1
                        if: L1EmitDecl\\code_child\\check(arena member) != 0''')
# the one place of the kernel that wrote a `const:` binding: the answer's writer took over its input `words`
lay('door.lm2', '''                # a decimal is written by the way back of its encoder (Printer); an infinity and what is no number have no spelling that reads back
''', '''                said :@char words
                # a decimal is written by the way back of its encoder (Printer); an infinity and what is no number have no spelling that reads back
''')
lay('door.lm2', '''                            words := "a decimal that is an infinity or no number has no text"
''', '''                            said := "a decimal that is an infinity or no number has no text"
''')
lay('door.lm2', '''                if: words != 0
                    count := count + 1U
''', '''                if: said != 0
                    count := count + 1U
''')
lay('door.lm2', '''                if: words != 0
                    slots[at] := (cast: (@) Literal\\arena_bytes_count\\text(arena words Memory\\text\\measure(words)))
''', '''                if: said != 0
                    slots[at] := (cast: (@) Literal\\arena_bytes_count\\text(arena said Memory\\text\\measure(said)))
''')
# the interpreter asks the same question; the answer of a write cell is kept, so that a loop does not ask the walk again
lay('layout.lm2', '''            stored_into :@KernelLmx
''', '''            stored_into :@KernelLmx
            # for const: the write cells already asked about, pairs of cell and answer, 1024 of them, found by the cell's address; 0 until the first
            bound_cells :@@
''')
lay('interpreter.lm2', '''                state\\stored_into := 0
                state\\structured_count := 0U
''', '''                state\\stored_into := 0
                state\\bound_cells := 0
                state\\structured_count := 0U
''')
lay('interpreter.lm2', '''        # a pointer of TYPE given into a place of TYPE place: the one TYPE, or either of them the universal pointer `@` (as C passes `void *`)
''', '''        state_cell_to_int_const:
            state :@InterpreterState
            cell :@@
            return: int
            # 1 where the bare name at cell writes a const binding, as the translator's walk tells it (LMX_semantics :1640, :1648)
            bound:
                if: Printer\\arena_place\\field(state\\arena cell) != Printer\\field\\atom
                    return: 0
                if: state\\bound_cells = 0
                    state\\bound_cells := (cast: (@@) Memory\\count_size\\allocate(2048U sizeof(@)))
                    if: state\\bound_cells = 0
                        return: 0
                    Memory\\destination_value_count\\fill(state\\bound_cells 0 2048U * sizeof(@))
                at :size_t ((cast: (size_t) (cast: (uintptr_t) cell)) >> 3) % 1024U
                if: state\\bound_cells[at + at] = (cast: (@) cell)
                    return: (cast: (int) (state\\bound_cells[at + at + 1U] != 0))
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0
                # the walk looks from a list and a place in it: the method's own list with its DATA, the level the write stands in
                kept_list :@KernelLmx walking\\list
                kept_index :size_t walking\\index
                walking\\list := walking\\method
                walking\\index := 0U
                if: walking\\method != 0
                    walking\\index := length(walking\\method)
                answer :int Walk\\state_name_to_int_const\\bound(walking Names\\arena_slot\\lookup(state\\arena cell))
                walking\\list := kept_list
                walking\\index := kept_index
                state\\bound_cells[at + at] := (cast: (@) cell)
                state\\bound_cells[at + at + 1U] := 0
                if: answer != 0
                    state\\bound_cells[at + at + 1U] := (cast: (@) cell)
                return: answer
        ---
        # a pointer of TYPE given into a place of TYPE place: the one TYPE, or either of them the universal pointer `@` (as C passes `void *`)
''')
CONSTANT = '''Interpreter\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'''
lay('interpreter.lm2', '''                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
''', '''                    flow := Interpreter\\state_slot_to_int\\targeted(state left_cells + at)
                    if: flow = Interpreter\\flows\\next && Interpreter\\state_cell_to_int_const\\bound(state left_cells + at) != 0
                        flow := ''' + CONSTANT + '''
''')
lay('interpreter.lm2', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
''', '''                if: Interpreter\\state_cell_to_int_const\\bound(state cells) != 0
                    return: ''' + CONSTANT + '''
                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)
''')
lay('interpreter.lm2', '''                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
''', '''                if: Interpreter\\state_cell_to_int_const\\bound(state (cast: (@@) holder\\storage)) != 0
                    return: ''' + CONSTANT + '''
                aimed :int Interpreter\\state_slot_to_int\\targeted(state (cast: (@@) holder\\storage))
''')
print('const laid')
