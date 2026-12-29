#!/usr/bin/env python3
# `a .(d)[*] b` (opus, 28 December, for 232): the first d axes of both operands are walked and the matrix product takes the cells of the others, vector by vector
# too (LMX_semantics 6.2.4 and 6.4.2, `a .(1)[*] b` of [2][2] is [17 53]; ARRAY_EXPRESSIONS :108, :183). A depth that leaves scalar cells to `[*]`, `.(0)` too, is
# refused by the rule: its base product takes vectors or matrices. Without a depth the code and the refusals are as before. Both roads.
# Over 231 with array-mend-231, mac-numbers' sliceops and array-deref-operand. Usage: apply.py KERNELFOLDER
import pathlib, sys

PROD = "        state_mapped_product_text_to_int:\n"


def read(name):
    p = pathlib.Path(sys.argv[1]) / name
    t = open(p, newline="").read()
    crlf = "\r\n" in t
    return p, (t.replace("\r\n", "\n") if crlf else t), crlf


def write(p, t, crlf):
    open(p, "w", newline="").write(t.replace("\n", "\r\n") if crlf else t)


def swap(t, old, new, what):
    assert t.count(old) == 1, (what, old[:110], t.count(old))
    return t.replace(old, new)


SCALAR = "the depth leaves scalar cells to `[*]`: the matrix product takes vectors or matrices"
BEYOND = "a depth greater than the rank of an Array: that many outer axes do not exist"

# ---- the translator
p, t, crlf = read("walk.lm2")
a = t.index(PROD)
b = t.index("\n        ---\n", a)
g = t[a:b]
g = swap(g, "            dest :@@\n            return: int\n", "            dest :@@\n            depth :int\n            return: int\n", "input")
g = swap(g, """                if: left_rank = 0U || left_rank > 2U || right_rank = 0U || right_rank > 2U || (left_rank = 1U && right_rank = 1U)
                    return: Walk\\state_form_to_int\\note(state "array_form" "`[*]` of these ranks is not written yet.")
                rows :size_t 1U
                if: left_rank = 2U
                    rows := Walk\\state_array_axis_to_size_t\\extent(state left 0U)
                inner :size_t Walk\\state_array_axis_to_size_t\\extent(state left left_rank - 1U)
                other :size_t Walk\\state_array_axis_to_size_t\\extent(state right 0U)
                columns :size_t 1U
                if: right_rank = 2U
                    columns := Walk\\state_array_axis_to_size_t\\extent(state right 1U)
""", """                # `.(d)[*]`: the first d axes of both operands are walked, their extents agree, and the product takes the cells of the others; a cell of no axis is a
                # scalar, which it does not take
                walked :size_t 0U
                if: depth = 0
                    state\\form := 0
                    return: Walk\\state_rule_to_int\\refuse(state "@SCALAR@")
                if: depth > 0
                    walked := (cast: (size_t) depth)
                    if: walked > left_rank || walked > right_rank
                        state\\form := 0
                        return: Walk\\state_rule_to_int\\refuse(state "@BEYOND@")
                    if: walked = left_rank || walked = right_rank
                        state\\form := 0
                        return: Walk\\state_rule_to_int\\refuse(state "@SCALAR@")
                cell_left :size_t left_rank - walked
                cell_right :size_t right_rank - walked
                if: cell_left = 0U || cell_left > 2U || cell_right = 0U || cell_right > 2U || (depth < 0 && cell_left = 1U && cell_right = 1U)
                    return: Walk\\state_form_to_int\\note(state "array_form" "`[*]` of these ranks is not written yet.")
                batch :size_t 1U
                axis :size_t 0U
                while: axis < walked
                    outer_extent :size_t Walk\\state_array_axis_to_size_t\\extent(state left axis)
                    if: outer_extent = 0U
                        return: Walk\\state_form_to_int\\note(state "array_form" "An operation over an Array of a computed length is not written yet.")
                    if: outer_extent != Walk\\state_array_axis_to_size_t\\extent(state right axis)
                        state\\form := 0
                        return: Walk\\state_rule_to_int\\refuse(state "the sizes of the axes of the traversal do not agree")
                    batch := batch * outer_extent
                    axis := axis + 1U
                rows :size_t 1U
                if: cell_left = 2U
                    rows := Walk\\state_array_axis_to_size_t\\extent(state left walked)
                inner :size_t Walk\\state_array_axis_to_size_t\\extent(state left left_rank - 1U)
                other :size_t Walk\\state_array_axis_to_size_t\\extent(state right walked)
                columns :size_t 1U
                if: cell_right = 2U
                    columns := Walk\\state_array_axis_to_size_t\\extent(state right walked + 1U)
""".replace("@SCALAR@", SCALAR).replace("@BEYOND@", BEYOND), "cells")
g = swap(g, """                wanted :size_t 0U
                if: left_rank = 2U
                    wanted := wanted + 1U
                if: right_rank = 2U
                    wanted := wanted + 1U
                if: Walk\\state_array_axis_to_size_t\\rank(state kind 0U) != wanted || (left_rank = 2U && Walk\\state_array_axis_to_size_t\\extent(state kind 0U) != rows) || (right_rank = 2U && Walk\\state_array_axis_to_size_t\\extent(state kind wanted - 1U) != columns)
                    return: Walk\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source's differ")
""", """                wanted :size_t walked
                if: cell_left = 2U
                    wanted := wanted + 1U
                if: cell_right = 2U
                    wanted := wanted + 1U
                taken :int 1
                if: Walk\\state_array_axis_to_size_t\\rank(state kind 0U) != wanted || (cell_left = 2U && Walk\\state_array_axis_to_size_t\\extent(state kind walked) != rows) || (cell_right = 2U && Walk\\state_array_axis_to_size_t\\extent(state kind wanted - 1U) != columns)
                    taken := 0
                axis := 0U
                while: taken != 0 && axis < walked
                    if: Walk\\state_array_axis_to_size_t\\extent(state kind axis) != Walk\\state_array_axis_to_size_t\\extent(state left axis)
                        taken := 0
                    axis := axis + 1U
                if: taken = 0
                    return: Walk\\state_rule_to_int\\refuse(state "the Array does not take that shape: its written extents and the source's differ")
""", "shape")
g = swap(g, """LowerOut\\text_number_to_int\\write(text rows * columns) != 0 || LowerOut\\text_char_to_int\\put(text ']') != 0""",
         """LowerOut\\text_number_to_int\\write(text batch * rows * columns) != 0 || LowerOut\\text_char_to_int\\put(text ']') != 0""", "temporary")
# the batch loop, written only under a depth: the index of its cell is added into the three flat indexes
g = swap(g, """                if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mi" serial " :size_t 0U\\n") != 0""",
         """                outer_indent :size_t indent
                left_step :size_t rows * inner
                right_step :size_t inner * columns
                out_step :size_t rows * columns
                if: walked > 0U
                    if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mb" serial " :size_t 0U\\n") != 0 || Walk\\state_text_number_text_to_int\\line(text indent "while: lm_mb" serial " < ") != 0 || LowerOut\\text_number_to_int\\write(text batch) != 0 || LowerOut\\text_word_to_int\\add(text "U\\n") != 0
                        return: 2
                    indent := indent + 4U
                if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mi" serial " :size_t 0U\\n") != 0""", "batch head")
# the three indexes: `lm_mb * step + ` before each
g = swap(g, """Walk\\state_text_number_text_to_int\\line(text 0U " + lm_pa" serial "[lm_mi") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0""",
         """Walk\\state_text_number_text_to_int\\line(text 0U " + lm_pa" serial "[") != 0 || Walk\\state_mapped_batch_offset_to_int\\written(state text walked left_step serial) != 0 || LowerOut\\text_word_to_int\\add(text "lm_mi") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0""", "left index")
g = swap(g, """Walk\\state_text_number_text_to_int\\line(text 0U "[lm_mk" serial " * ") != 0""",
         """LowerOut\\text_char_to_int\\put(text '[') != 0 || Walk\\state_mapped_batch_offset_to_int\\written(state text walked right_step serial) != 0 || Walk\\state_text_number_text_to_int\\line(text 0U "lm_mk" serial " * ") != 0""", "right index")
g = swap(g, """Walk\\state_text_number_text_to_int\\line(text indent + 8U "lm_pd" serial "[lm_mi") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0""",
         """Walk\\state_text_number_text_to_int\\line(text indent + 8U "lm_pd" serial "[") != 0 || Walk\\state_mapped_batch_offset_to_int\\written(state text walked out_step serial) != 0 || LowerOut\\text_word_to_int\\add(text "lm_mi") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0""", "result index")
g = swap(g, """                if: dest != 0
                    if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mc" serial " :size_t 0U\\n") != 0""",
         """                if: walked > 0U
                    if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mb" serial " := lm_mb") != 0 || LowerOut\\text_number_to_int\\write(text serial) != 0 || LowerOut\\text_word_to_int\\add(text " + 1U\\n") != 0
                        return: 2
                    indent := outer_indent
                if: dest != 0
                    if: Walk\\state_text_number_text_to_int\\line(text indent "lm_mc" serial " :size_t 0U\\n") != 0""", "batch step")
g = swap(g, """LowerOut\\text_number_to_int\\write(text rows * columns) != 0 || LowerOut\\text_word_to_int\\add(text "U\\n") != 0
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent + 4U) != 0""",
         """LowerOut\\text_number_to_int\\write(text batch * rows * columns) != 0 || LowerOut\\text_word_to_int\\add(text "U\\n") != 0
                        return: 2
                    if: LowerOut\\text_count_to_int\\spaces(text indent + 4U) != 0""", "copy back")
g += """
        ---
        state_mapped_batch_offset_to_int:
            state :@WalkState
            text :@LowerText
            walked :size_t
            step :size_t
            serial :size_t
            return: int
            # `lm_mbN * step + ` in front of a flat index of a cell, written only under a depth
            written:
                if: walked = 0U
                    return: 0
                if: Walk\\state_text_number_text_to_int\\line(text 0U "lm_mb" serial " * ") != 0 || LowerOut\\text_number_to_int\\write(text step) != 0 || LowerOut\\text_word_to_int\\add(text "U + ") != 0
                    return: 2
                return: 0"""
t = t[:a] + g + t[b:]
t = swap(t, """                said_depth :int Walk\\state_mapped_depth_to_int\\written(state slot)
                if: said_depth >= 0
                    slot := Walk\\state_mapped_body_to_ref_ref\\bare(state slot)
                    if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "[*]") != 0
                        state\\form := 0
                        return: Walk\\state_form_to_int\\note(state "array_form" "`[*]` with a depth is not written yet.")
                    if: said_depth != 0""", """                said_depth :int Walk\\state_mapped_depth_to_int\\written(state slot)
                if: said_depth >= 0
                    slot := Walk\\state_mapped_body_to_ref_ref\\bare(state slot)
                    if: said_depth != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena slot) "[*]") = 0""", "depth branch")
t = swap(t, """                    return: Walk\\state_mapped_product_text_to_int\\written(state slot name kind text indent dest)
""", """                    return: Walk\\state_mapped_product_text_to_int\\written(state slot name kind text indent dest said_depth)
""", "call")
write(p, t, crlf)

# ---- the interpreter
p, t, crlf = read("interpreter.lm2")
t = swap(t, """                    if: depth >= 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "`[*]` with a depth is not interpreted yet")
                    return: multiplied()
""", """                    return: multiplied()
""", "depth refusal")
a = t.index("            multiplied:\n")
b = t.index("\n        ---\n", a)
g = t[a:b]
start = g.index("                if: rank_one = 0U || rank_one > 2U")
end = g.index("                star :@KernelLmx Names\\arena_bytes_count\\intern")
g = g[:start] + """                walked :size_t 0U
                if: depth = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "@SCALAR@")
                if: depth > 0
                    walked := (cast: (size_t) depth)
                    if: walked > rank_one || walked > rank_two
                        return: Interpreter\\state_rule_to_int\\refuse(state "@BEYOND@")
                    if: walked = rank_one || walked = rank_two
                        return: Interpreter\\state_rule_to_int\\refuse(state "@SCALAR@")
                cell_one :size_t rank_one - walked
                cell_two :size_t rank_two - walked
                if: cell_one = 0U || cell_one > 2U || cell_two = 0U || cell_two > 2U || (depth < 0 && cell_one = 1U && cell_two = 1U)
                    return: Interpreter\\state_rule_to_int\\refuse(state "`[*]` of these ranks is not interpreted yet")
                left_object :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) left\\magnitude))
                right_object :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) right\\magnitude))
                batch :size_t 1U
                rows :size_t 1U
                inner :size_t Interpreter\\state_array_actual_to_size_t\\extent(state left\\type left_object walked)
                if: cell_one = 2U
                    rows := inner
                    inner := Interpreter\\state_array_actual_to_size_t\\extent(state left\\type left_object walked + 1U)
                columns :size_t 1U
                if: cell_two = 2U
                    columns := Interpreter\\state_array_actual_to_size_t\\extent(state right\\type right_object walked + 1U)
                if: inner != Interpreter\\state_array_actual_to_size_t\\extent(state right\\type right_object walked)
                    return: Interpreter\\state_rule_to_int\\refuse(state "the sizes of the axes of the matrix product do not agree")
                rank :size_t walked
                if: cell_one = 2U
                    rank := rank + 1U
                if: cell_two = 2U
                    rank := rank + 1U
                narrow :@KernelLmx Arrays\\rank_to_ref_lmx\\axes(rank)
                if: narrow = 0
                    return: Interpreter\\flows\\memory
                slots :@@ (cast: (@@) narrow\\storage)
                at :size_t 0U
                while: at < walked
                    outer_extent :size_t Interpreter\\state_array_actual_to_size_t\\extent(state left\\type left_object at)
                    if: outer_extent != Interpreter\\state_array_actual_to_size_t\\extent(state right\\type right_object at)
                        return: Interpreter\\state_rule_to_int\\refuse(state "the sizes of the axes of the traversal do not agree")
                    slots[at] := Arrays\\extent_to_ref_byte\\known(outer_extent)
                    batch := batch * outer_extent
                    at := at + 1U
                if: cell_one = 2U
                    slots[at] := Arrays\\extent_to_ref_byte\\known(rows)
                    at := at + 1U
                if: cell_two = 2U
                    slots[at] := Arrays\\extent_to_ref_byte\\known(columns)
                described :@KernelLmx Types\\arena_element_axes\\intern(arena first narrow)
                if: described = 0
                    return: Interpreter\\flows\\memory
                made :@KernelLmx Arrays\\arena_description_parent_count_source\\create(arena described 0 batch * rows * columns 0)
                if: made = 0
                    return: Interpreter\\flows\\memory
""".replace("@SCALAR@", SCALAR).replace("@BEYOND@", BEYOND) + g[end:]
start = g.index("                i :size_t 0U\n                while: flow = Interpreter\\flows\\next && i < rows")
end = g.index("                Memory\\address\\free(kept)")
loop = g[start:end]
loop = loop.replace("first one i * inner + step kept)", "first one b * rows * inner + i * inner + step kept)")
loop = loop.replace("first two step * columns + j kept + 1U)", "first two b * inner * columns + step * columns + j kept + 1U)")
loop = loop.replace("first made i * columns + j kept + 3U)", "first made b * rows * columns + i * columns + j kept + 3U)")
assert loop.count("b * ") == 3, loop.count("b * ")
loop = "".join("    " + line if line.strip() else line for line in loop.splitlines(True))
g = g[:start] + "                b :size_t 0U\n                while: flow = Interpreter\\flows\\next && b < batch\n" + loop + "                    b := b + 1U\n" + g[end:]
t = t[:a] + g + t[b:]
write(p, t, crlf)
print("laid: `.(d)[*]` on both roads")
