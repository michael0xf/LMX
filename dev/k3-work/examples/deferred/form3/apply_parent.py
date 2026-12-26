#!/usr/bin/env python3
# form 3, the translator, step 3 (examples, 26 December 2026): `parent(step)` of a held declaration, or of any piece, is the Structure where it is written (LMX_semantics :1264): the record of a
# piece carries it, `home`, where the receiver names the input as a value, `parent(step)` or `step` passed on. Usage: apply_held.py KERNELFOLDER, then apply_parent.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new, count=1):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == count, (name, old, text.count(old))
    texts[name] = text.replace(old, new)


# the record of a piece has a place for the Structure where it is written
lay("unit.lm2", r"""struct: lm_record\n    entry :@ 0\n    context :@ 0\n""", r"""struct: lm_record\n    entry :@ 0\n    context :@ 0\n    home :@ 0\n""")

# whether a method names the input as a value: `parent(step)`, `M\\f(step)`; its own call `step()` is a frame of that label and no such word
lay("walk.lm2", """        state_group_name_to_int_piece:
            state :@WalkState
""", """        state_slot_name_to_int_valued:
            state :@WalkState
            slot :@@
            name :@KernelLmx
            return: int
            # 1 where the word name stands as a value at or under the cell
            valued:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\atom
                    return: (cast: (int) (Names\\arena_slot\\lookup(arena slot) = name))
                holder :@KernelLmx 0
                if: field = Printer\\field\\composite
                    holder := Names\\arena_slot\\lookup(arena slot)
                else:
                    if: field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\square || field = Printer\\field\\declaration
                        holder := (cast: (@KernelLmx) slot@)
                if: holder = 0
                    return: 0
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Walk\\state_slot_name_to_int_valued\\valued(state cells + at name) != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        state_group_name_to_int_piece:
            state :@WalkState
""")

# the caller writes it where the receiver asks
lay("walk.lm2", """                    if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\\\context := (cast: (@) @lm_cx") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before ")\\n") != 0
                        return: 2
""", """                    if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\\\context := (cast: (@) @lm_cx") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before ")\\n") != 0
                        return: 2
                    asked_home :int 0
                    of_receiver :@@ (cast: (@@) receiver\\storage)
                    asked_in :size_t 0U
                    while: asked_home = 0 && asked_in < length(receiver)
                        asked_home := Walk\\state_slot_name_to_int_valued\\valued(state of_receiver + asked_in (cast: (@KernelLmx) inputs_here[k]))
                        asked_in := asked_in + 1U
                    if: asked_home != 0
                        # the Structure the cell of the piece stands in, as the interpreter takes it: the call, or the pair `label := piece`
                        piece_written :@KernelLmx (cast: (@KernelLmx) actual@)
                        if: piece_written != 0 && piece_written\\parent != 0
                            if: Walk\\state_to_int\\reading(state) != 0
                                return: 2
                            if: LowerOut\\text_count_to_int\\spaces(before indent) != 0 || LowerOut\\text_word_to_int\\add(before "lm_rp") != 0 || LowerOut\\text_number_to_int\\write(before number) != 0 || LowerOut\\text_word_to_int\\add(before "\\\\home := (cast: (@) ") != 0
                                return: 2
                            written_in :int Walk\\state_owner_text_text_to_int\\graph_owner(state piece_written\\parent before)
                            if: written_in != 0
                                return: written_in
                            if: LowerOut\\text_word_to_int\\add(before ")\\n") != 0
                                return: 2
""")

# the receiver reads it from the record: the TYPE, then the text
lay("walk.lm2", """                if: of_word != 0 && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\atom && Walk\\state_word_to_int_supplied\\supplied(state of_word) != 0
""", """                if: of_word != 0 && Printer\\arena_place\\field(arena (cast: (@@) holder\\storage)) = Printer\\field\\atom && Walk\\state_word_to_int_supplied\\supplied(state of_word) != 0 && Walk\\state_group_name_to_int_piece\\handed(state state\\group state\\method of_word) = 0
""")
lay("walk.lm2", """                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && """, """                    if: Walk\\lmx_text_to_int\\among(name "parent") != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom
                        of_input :@KernelLmx Names\\arena_slot\\lookup(arena operands)
                        if: of_input != 0 && Walk\\state_group_name_to_int_piece\\handed(state state\\group state\\method of_input) != 0
                            if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) (cast: (@lm_record) ") != 0 || LowerOut\\text_lmx_to_int\\add(text of_input) != 0 || LowerOut\\text_word_to_int\\add(text ")\\\\home)") != 0
                                return: 2
                            return: 0
                    frame_operand :int (cast: (int) (Walk\\lmx_text_to_int\\among(name "length") != 0 && """)

# the words kept for a refusal at the call are those of the method being written now
lay("unit.lm2", """                state\\ruled := 0
                state\\top := 0U
                # the body is written first""", """                state\\ruled := 0
                state\\foreign_said := 0
                state\\top := 0U
                # the body is written first""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
