"""A field of a block of the Model behind a pointer, `p\\position\\x` by `p :@Model @Item`, in the translator (mac, for 232; books s1430/05a; NOT-WRITTEN-230).

A field behind a pointer of requirement `@Model` is read by its name in the Model and by the number of reads that the Model gives (`Walk state_slot_owner_text_to_int
pointed_field`); `state_owner_cell_to_size_t\\reads` already counts one read for each block that the line of the field stands in. Only the route and the search stopped at
one name: a path of blocks of the Model before the field now goes there, and the field is sought in the block reached, the reads still counted from the Model. Read and
store are the same text.

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def edit(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


# the block that the steps between the pointer and the last name reach, each of them a block of the Structure before; 0 where one is not
edit('''        state_slot_owner_text_to_int:
            state :@WalkState
            slot :@@
            owner :@KernelLmx
''', '''        state_model_path_to_ref_lmx:
            state :@WalkState
            model :@KernelLmx
            path :@KernelLmx
            return: @KernelLmx
            # the Structure in which the last name of a path behind a pointer stands: the Model, or the block of it that the names between lead to; 0 where one is no block
            blocks:
                arena :@KernelArena state\\arena
                operands :@@ (cast: (@@) path\\storage)
                reached :@KernelLmx model
                step :size_t 1U
                while: reached != 0 && step + 1U < length(path)
                    if: Printer\\arena_place\\field(arena operands + step) != Printer\\field\\atom
                        return: 0
                    state\\wanted := Names\\arena_slot\\lookup(arena operands + step)
                    state\\found := 0
                    met :c.NameHit sys.c\\zero(c.NameHit)
                    met\\level := 2
                    Walk\\state_container_limit_into_to_int\\scan(state reached (cast: (size_t) -1) @met)
                    reached := 0
                    if: met\\hits = 1 && met\\unknown = 0 && met\\cell != 0 && Printer\\arena_place\\field(arena met\\cell) = Printer\\field\\frame && (met\\cell)@ != 0 && Records\\value\\type_of((cast: (@byte) (met\\cell)@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        reached := (cast: (@KernelLmx) (met\\cell)@)
                    step := step + 1U
                return: reached
        ---
        state_slot_owner_text_to_int:
            state :@WalkState
            slot :@@
            owner :@KernelLmx
''')
# a path through blocks: straight to the field (the address of a signature is asked of a field of the Model itself)
edit('''                steps :@KernelLmx (cast: (@KernelLmx) slot@)
                state\\wanted := Names\\arena_slot\\lookup(arena (cast: (@@) steps\\storage) + length(steps) - 1U)
                state\\found := 0
                seen :c.NameHit sys.c\\zero(c.NameHit)
''', '''                steps :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(steps) > 2U && Walk\\state_model_path_to_ref_lmx\\blocks(state owner steps) != owner
                    return: pointed_field()
                state\\wanted := Names\\arena_slot\\lookup(arena (cast: (@@) steps\\storage) + length(steps) - 1U)
                state\\found := 0
                seen :c.NameHit sys.c\\zero(c.NameHit)
''')
edit('''                member :@KernelLmx Names\\arena_slot\\lookup(arena operands + length(holder) - 1U)
                state\\wanted := member
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state model (cast: (size_t) -1) @met)
                # the Model states the field without a value''', '''                member :@KernelLmx Names\\arena_slot\\lookup(arena operands + length(holder) - 1U)
                # the field stands in the Model, or in a block of it that the names between lead to
                sought :@KernelLmx model
                if: length(holder) > 2U
                    blocked :@KernelLmx Walk\\state_model_path_to_ref_lmx\\blocks(state model holder)
                    if: blocked != 0
                        sought := blocked
                state\\wanted := member
                state\\found := 0
                met :c.NameHit sys.c\\zero(c.NameHit)
                met\\level := 2
                Walk\\state_container_limit_into_to_int\\scan(state sought (cast: (size_t) -1) @met)
                # the Model states the field without a value''')
edit('''                if: state\\flat != 0 && (length(holder) = 2U || group_worded != 0) && Printer\\arena_place\\field(arena operands + length(holder) - 1U) = Printer\\field\\atom
''', '''                # blocks of the Model between the pointer and the field: `p\\position\\x`
                if: state\\flat != 0 && length(holder) > 2U && group_worded = 0
                    block_base :@KernelLmx Walk\\state_path_to_ref_lmx\\pointer_word(state operands)
                    state\\wanted := block_base
                    state\\found := 0
                    if: block_base != 0 && Walk\\state_to_int\\find(state) = 1
                        block_model :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state state\\found 0)
                        if: block_model != 0 && Walk\\state_model_path_to_ref_lmx\\blocks(state block_model holder) != 0
                            group_worded := 1
                if: state\\flat != 0 && (length(holder) = 2U || group_worded != 0) && Printer\\arena_place\\field(arena operands + length(holder) - 1U) = Printer\\field\\atom
''')
# the walk that TYPES a path behind a pointer went into a Structure of the Model only where it holds methods; a block of data is entered too
edit('''                            is_group :int (cast: (int) (state\\named = 1 && inside != 0 && Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inside)) != 0))
                            state\\named := kept_behind
''', '''                            # a group of methods, or a block of data whose field is read through the pointer
                            is_group :int (cast: (int) (state\\named = 1 && inside != 0))
                            state\\named := kept_behind
''')
edit('''                        if: out\\view != 0 && (level_named != 1 || inner = 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inner)) = 0)
''', '''                        # behind a pointer: a Structure by its name (the way to a method, or a block of the block), or a field of a block of data
                        viewed :@KernelLmx out\\container
                        if: out\\view != 0 && (level_named != 1 || inner = 0) && (level_named != 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @viewed)) != 0)
''')
# a field reached ends the view: the value is a value of the path, no method named behind a pointer
edit('''                                    out\\path_owner := met\\owner
                                    out\\container := 0
                                    Walk\\state_name_place_to_int\\row(state name 5)
                                    return: 0
                                # a field whose TYPE is a pointer to a TYPE of C''', '''                                    out\\path_owner := met\\owner
                                    out\\container := 0
                                    out\\view := 0
                                    Walk\\state_name_place_to_int\\row(state name 5)
                                    return: 0
                                # a field whose TYPE is a pointer to a TYPE of C''')
# a block behind a pointer as a value is not written yet: it must not be taken for the block of the Model
edit('''                if: value_due != 0 && outcome = 0 && out\\container != 0
                    ended_block :@KernelLmx''', '''                if: value_due != 0 && outcome = 0 && out\\container != 0 && out\\view = 0
                    ended_block :@KernelLmx''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
