# apply_unsure.py KERNELFOLDER, the second half of bare-local, over apply_value.py: the written value tells what a bare `@` holds only where the text of the method proves it
import sys
def one(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:120]); t=t.replace(a,b)
# THE WRITTEN VALUE TELLS WHAT A BARE `@` HOLDS ONLY WHERE THE TEXT OF THE METHOD PROVES IT (fable_pc, 27 December, WALK-NOTES «Section 57, the assumption withdrawn», 1 and 2)
p=sys.argv[1]+'/walk.lm2'; t=open(p,encoding='utf-8').read()
one('''        state_recorded_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
''','''        # A place declared with a bare `@`, a local of the method that is walked or an input of its group, and the model of the value written in its declaration
        state_cell_model_to_int_told:
            state :@WalkState
            cell :@@
            model :@KernelLmx
            return: int
            # 1 where the text of the method does not prove that the place holds the model: an input, whose actual the text does not show; a local to which a value of another or of no known model is
            # assigned, or whose address is taken. An assignment of 0 changes nothing
            unsure:
                if: state\\flat = 0 || state\\method = 0 || cell = 0 || model = 0
                    return: 0
                if: state\\group != 0 && (cast: (@byte) cell) >= (cast: (@byte) state\\group\\storage) && (cast: (@byte) cell) < (cast: (@byte) ((cast: (@@) state\\group\\storage) + length(state\\group)))
                    return: 1
                name :@KernelLmx Names\\arena_slot\\lookup(state\\arena cell)
                if: name = 0 || Walk\\state_node_cell_to_int_told\\holds(state state\\method cell 0U) = 0
                    return: 0
                if: state\\told_depth > 3
                    return: 1
                state\\told_depth := state\\told_depth + 1
                answer :int Walk\\state_node_name_model_to_int_told\\changed(state state\\method name model 0U)
                state\\told_depth := state\\told_depth - 1
                return: answer
        ---
        state_node_cell_to_int_told:
            state :@WalkState
            node :@KernelLmx
            cell :@@
            depth :size_t
            return: int
            # 1 where the cell stands in the code of node, at any depth
            holds:
                if: node = 0 || depth > 200U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(state\\arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                if: (cast: (@byte) cell) >= (cast: (@byte) cells) && (cast: (@byte) cell) < (cast: (@byte) (cells + length(node)))
                    return: 1
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(state\\arena cells + at)
                    if: kind = Printer\\field\\frame || kind = Printer\\field\\group
                        if: Walk\\state_node_cell_to_int_told\\holds(state (cast: (@KernelLmx) cells[at]) cell depth + 1U) != 0
                            return: 1
                    at := at + 1U
                return: 0
        ---
        state_node_name_model_to_int_told:
            state :@WalkState
            node :@KernelLmx
            name :@KernelLmx
            model :@KernelLmx
            depth :size_t
            return: int
            changed:
                arena :@KernelArena state\\arena
                if: node = 0 || depth > 200U || Records\\value\\type_of((cast: (@byte) node)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                at :size_t 0U
                while: at < length(node)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    child :@KernelLmx (cast: (@KernelLmx) cells[at])
                    if: child = 0 || (kind != Printer\\field\\frame && kind != Printer\\field\\group && kind != Printer\\field\\square && kind != Printer\\field\\declaration) || Records\\value\\type_of((cast: (@byte) child)) != Types\\arena_to_ref_lmx\\structure(arena)
                        at := at + 1U
                        continue
                    if: kind = Printer\\field\\frame && label != 0 && Printer\\arena_name\\composite(arena label) = 0 && length(child) != 0U
                        aim :@@ (cast: (@@) child\\storage)
                        writes :int Walk\\lmx_text_to_int\\among(label ":= += -= *= /= %= <<= >>= &= ^= |= var++ var-- ++var --var ++ --")
                        aimed :int (cast: (int) (Printer\\arena_place\\field(arena aim) = Printer\\field\\atom && Names\\arena_slot\\lookup(arena aim) = name))
                        # `(a b) := …`: the name among the places of a group
                        if: writes != 0 && Printer\\arena_place\\field(arena aim) = Printer\\field\\group && aim@ != 0
                            several :@KernelLmx (cast: (@KernelLmx) aim@)
                            one :size_t 0U
                            while: one < length(several)
                                if: Names\\arena_slot\\lookup(arena (cast: (@@) several\\storage) + one) = name
                                    return: 1
                                one := one + 1U
                        if: writes != 0 && aimed != 0
                            if: Walk\\lmx_text_to_int\\among(label ":=") = 0 || length(child) < 2U
                                return: 1
                            if: Walk\\state_slot_to_int\\written_zero(state aim + 1U) = 0 && Walk\\state_written_value_to_ref_lmx\\of(state child aim + 1U 0U) != model
                                return: 1
                        # the address of the place goes out; `name@` after the name is a read through it
                        if: aimed != 0 && length(child) = 1U && Walk\\lmx_text_to_int\\among(label "@") != 0 && Operations\\list_node_to_int\\usage(state\\ops child) != 3
                            return: 1
                    if: Walk\\state_node_name_model_to_int_told\\changed(state child name model depth + 1U) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_recorded_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
''')
one('''                return: Builder\\arena_type_count\\pointers(arena described 1U 0)
        ---
        state_written_to_ref_lmx:
''','''                aimed_at :@KernelLmx Builder\\arena_type_count\\pointers(arena described 1U 0)
                if: Walk\\state_cell_model_to_int_told\\unsure(state cell aimed_at) != 0
                    return: 0
                return: aimed_at
        ---
        state_written_to_ref_lmx:
''')
one('''                return: Walk\\state_written_value_to_ref_lmx\\of(state declaration ((cast: (@@) declaration\\storage) + 2U) 0U)
        ---
        # the model Structure that the local named at slot goes by''','''                told :@KernelLmx Walk\\state_written_value_to_ref_lmx\\of(state declaration ((cast: (@@) declaration\\storage) + 2U) 0U)
                typed :@KernelLmx Walk\\state_slot_at_to_ref_lmx\\written(state cell 1U)
                typed_chars :@char Builder\\arena_word_to_ref_char\\text(arena typed)
                if: told != 0 && typed_chars != 0 && length(typed) = 1U && typed_chars[0] = '@'
                    if: Walk\\state_cell_model_to_int_told\\unsure(state cell told) != 0
                        return: 0
                return: told
        ---
        # the model Structure that the local named at slot goes by''')
open(p,'w',encoding='utf-8').write(t)
p=sys.argv[1]+'/layout.lm2'; t=open(p,encoding='utf-8').read()
one('''            entry_through :int
''','''            entry_through :int
            # how deep the question stands, what a value written to a bare place is (state_cell_model_to_int_told): `o := q`, `q := o` ends
            told_depth :int
''')
open(p,'w',encoding='utf-8').write(t)

print('bare-local, the second half, lies')
