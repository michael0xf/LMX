# apply.py KERNELFOLDER, over 220 (700447ced0). NOT PROVEN yet.
# A `const:` block in a method's BODY runs in the interpreter as the translator writes it: its cells are statements and its declarations stand in the
# method. Before, it was «a call of what is not one method». The const question looks from the running block, so that it sees them.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('layout.lm2', '''            bound_cells :@@
''', '''            bound_cells :@@
            # the block whose statements run, 0 outside one: a name asked of the walk is looked for from here
            running_block :@KernelLmx
''')
lay('interpreter.lm2', '''                state\\bound_cells := 0
''', '''                state\\bound_cells := 0
                state\\running_block := 0
''')
lay('interpreter.lm2', '''                flow := Interpreter\\state_structure_to_int\\statements(state code)
                Interpreter\\state_frame_to_int\\left_block(state)
''', '''                kept_block :@KernelLmx state\\running_block
                state\\running_block := code
                flow := Interpreter\\state_structure_to_int\\statements(state code)
                state\\running_block := kept_block
                Interpreter\\state_frame_to_int\\left_block(state)
''')
lay('interpreter.lm2', '''                # `throws:` is the description of the method and `catch:` is passed over on the straight way (html LMX_semantics, 10.3.2)
''', '''                # a `const:` block in a body: its declarations stand in the method as written, its cells are the statements
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "const") != 0
                    return: Interpreter\\state_structure_to_int\\statements(state (cast: (@KernelLmx) slot@))
                # `throws:` is the description of the method and `catch:` is passed over on the straight way (html LMX_semantics, 10.3.2)
''')
lay('interpreter.lm2', '''                walking\\list := walking\\method
                walking\\index := 0U
                if: walking\\method != 0
                    walking\\index := length(walking\\method)
''', '''                walking\\list := walking\\method
                if: state\\running_block != 0
                    walking\\list := state\\running_block
                walking\\index := 0U
                if: walking\\list != 0
                    walking\\index := length(walking\\list)
''')
# a method's body is run here, not through `walked`
lay('interpreter.lm2', '''                        flow := Interpreter\\state_structure_to_int\\statements(state method)
''', '''                        kept_running :@KernelLmx state\\running_block
                        state\\running_block := method
                        flow := Interpreter\\state_structure_to_int\\statements(state method)
                        state\\running_block := kept_running
''')
# a local declared in a `const:` block of the body: its place was declared by a cell of that block
lay('interpreter.lm2', '''                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0
                # the walk looks from a list and a place in it''', '''                here :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(state\\arena cell))
                if: here != 0 && state\\frame != 0 && state\\running_block != 0
                    slots :@@ (cast: (@@) state\\frame\\places\\storage)
                    if: here >= slots && here < slots + state\\frame\\used
                        declarer :@@ (cast: (@@) state\\frame\\declarers[(cast: (size_t) (here - slots))])
                        level :@KernelLmx state\\running_block
                        while: level != 0
                            cells :@@ (cast: (@@) level\\storage)
                            at_cell :size_t 0U
                            while: at_cell < length(level)
                                if: Printer\\arena_place\\field(state\\arena cells + at_cell) = Printer\\field\\frame && Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena cells + at_cell) "const") != 0
                                    held :@KernelLmx (cast: (@KernelLmx) cells[at_cell])
                                    first :@@ (cast: (@@) held\\storage)
                                    if: declarer >= first && declarer < first + length(held)
                                        return: 1
                                at_cell := at_cell + 1U
                            level := level\\parent
                # the walk is asked only where a `const:` block stands on the way up: without one no name here is const, and its look through a
                # method's code does not take every form of it (a held declaration run by the method)
                seen_const :int 0
                up :@KernelLmx state\\running_block
                while: up != 0 && seen_const = 0
                    ups :@@ (cast: (@@) up\\storage)
                    u :size_t 0U
                    while: u < length(up)
                        if: Printer\\arena_place\\field(state\\arena ups + u) = Printer\\field\\frame
                            headed :@KernelLmx Names\\arena_slot\\lookup(state\\arena ups + u)
                            if: headed != 0 && Printer\\arena_name_word\\equals(state\\arena headed "const") != 0
                                seen_const := 1
                        u := u + 1U
                    up := up\\parent
                if: seen_const = 0
                    state\\bound_cells[at + at] := (cast: (@) cell)
                    state\\bound_cells[at + at + 1U] := 0
                    return: 0
                walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                if: walking = 0
                    return: 0
                # the walk looks from a list and a place in it''')
print('const-body laid')
