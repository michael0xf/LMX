# copy.py KERNELFOLDER, over 222 with ./apply.py. NOT PROVEN yet. walk.lm2, interpreter.lm2.
# `(a b) := (copy(@Pair))` (LMX_grammar :1162): the single wrappers come off and the copied Structure gives its fields by their positions, as a returned
# group does; the count is that of the Model and is checked before the first store. A returned Array on the right is not written here.
import sys, os


def lay(name, old, new, count=1):
    path = os.path.join(sys.argv[1], name)
    text = open(path, encoding='utf-8', newline='').read()
    assert text.count(old) == count, (name, text.count(old), old[:140])
    open(path, 'w', encoding='utf-8', newline='').write(text.replace(old, new))


lay('walk.lm2', '''                if: places != values
                    if: values = 1U && Printer\\arena_place\\field(arena cell + 1U) = Printer\\field\\frame
                        called_shown :@WalkType Walk\\state_to_ref_type\\cell(state)
''', '''                if: places != values
                    # the single wrappers of the right side come off; a copied Structure gives its fields by their positions
                    right :@@ cell + 1U
                    while: Printer\\arena_place\\field(arena right) = Printer\\field\\group && length((cast: (@KernelLmx) right@)) = 1U
                        right := (cast: (@@) ((cast: (@KernelLmx) right@))\\storage)
                    if: values = 1U && Printer\\arena_place\\field(arena right) = Printer\\field\\frame
                        head :@KernelLmx Names\\arena_slot\\lookup(arena right)
                        if: head != 0 && Printer\\arena_name_word\\equals(arena head "copy") != 0 && Walk\\state_name_to_ref_lmx\\structure(state head) = 0
                            shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                            if: shown = 0
                                return: 2
                            state\\callee := 0
                            of_copy :int Walk\\state_slot_out_to_int\\type(state right shown)
                            state\\top := state\\top - 1U
                            state\\callee := 0
                            if: of_copy != 0
                                return: of_copy
                            model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state shown\\type 0)
                            if: model != 0
                                return: Walk\\state_group_assign_text_to_int\\assigned(state cell model model places indent text)
                    if: values = 1U && Printer\\arena_place\\field(arena cell + 1U) = Printer\\field\\frame
                        called_shown :@WalkType Walk\\state_to_ref_type\\cell(state)
''')
lay('interpreter.lm2', '''                    while: length(rights) = 1U && Printer\\arena_place\\field(arena (cast: (@@) rights\\storage)) = Printer\\field\\group
                        rights := (cast: (@KernelLmx) ((cast: (@@) rights\\storage))[0])
''', '''                    while: length(rights) = 1U && Printer\\arena_place\\field(arena (cast: (@@) rights\\storage)) = Printer\\field\\group
                        rights := (cast: (@KernelLmx) ((cast: (@@) rights\\storage))[0])
                    # one call left for several places: its Structure gives its fields by their positions (`copy(@Pair)`)
                    if: length(rights) = 1U && length(lefts) > 1U && Printer\\arena_place\\field(arena (cast: (@@) rights\\storage)) = Printer\\field\\frame
                        one_got :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) rights\\storage))
                        if: one_got != Interpreter\\flows\\next
                            return: one_got
                        if: Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0 && state\\answer\\magnitude != 0ULL
                            whole :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                            if: Records\\value\\type_of((cast: (@byte) whole)) = Types\\arena_to_ref_lmx\\structure(arena)
                                rights := whole
                                given := 1
''')
# a field of a copied Structure is a declaration: its TYPE is the declared one, not that of a value
lay('walk.lm2', '''        state_group_assign_text_to_int:
            state :@WalkState
''', '''        state_group_field_to_ref_lmx:
            state :@WalkState
            cell :@@
            return: @KernelLmx
            declared:
                arena :@KernelArena state\\arena
                if: Builder\\list_place_to_int\\cell(state\\ops cell) != Builder\\cells\\declaration
                    return: 0
                if: Printer\\arena_place\\field(arena cell) = Printer\\field\\record
                    return: WalkText\\arena_slot_to_lmx\\recorded(arena cell)
                declared_name :@KernelLmx 0
                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cell @declared_name)
                if: head = 0
                    return: 0
                reading :int 0
                told :@KernelLmx Builder\\arena_head_status_to_ref_lmx\\classify(arena head @reading 0 0 Walk\\state_head_to_ref_lmx\\base(state head))
                if: reading != 0
                    return: 0
                return: told
        ---
        state_group_assign_text_to_int:
            state :@WalkState
''')
lay('walk.lm2', '''                    type :@KernelLmx Walk\\state_group_cell_to_ref_lmx\\typed(state answering cells + at)
''', '''                    type :@KernelLmx Walk\\state_group_field_to_ref_lmx\\declared(state cells + at)
                    if: type = 0
                        type := Walk\\state_group_cell_to_ref_lmx\\typed(state answering cells + at)
''')
print('group-assign copy laid')
