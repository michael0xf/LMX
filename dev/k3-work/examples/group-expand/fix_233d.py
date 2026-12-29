#!/usr/bin/env python3
# Over base233 (233D), which holds apply_cells: A METHOD BETWEEN THE FIELDS IS NO FIELD of the group a Structure stands for (row assign_method_between, 136):
# it is neither a place nor a value, and nothing writes over it. Usage: fix_233d.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = r'''                if: label = 0
                    return: 2
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:'''
new = r'''                if: label = 0
                    return: 2
                # a method between the fields is no field: it is neither a place nor a value of the group, and nothing writes over it
                under :@KernelLmx Builder\arena_level_name_to_ref_lmx\only(arena structure label)
                if: under != 0
                    steps :@@ (cast: (@@) under\storage)
                    at :size_t 0U
                    while: at < length(under)
                        head :@KernelLmx Names\arena_slot\lookup(arena steps + at)
                        if: head != 0 && Printer\arena_name_word\equals(arena head "return") != 0
                            return: 1
                        at := at + 1U
                out[0] := (cast: (@) label)
                return: 0
        ---
        state_structure_member_to_ref_lmx:'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
# AN ARRAY FIELD HELD BY VALUE IS ITS OWN NODE (rows assign_fixed, assign_swap_field): a member of an element's Model was written as `*(T**) storage[k]`, the
# form of a value in a cell; for an Array held by value the node itself stands at storage[k], so nothing is read through it
start = t.index("        state_slot_owner_text_to_int:\n")
stop = t.index("\n        ---\n", start)
part = t[start:stop]


def inside(old, new):
    global part
    assert part.count(old) == 1, (old[:100], part.count(old))
    part = part.replace(old, new)


inside(r"""                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                typed_text :int Walk\state_model_text_to_int\spelled(state field_type text)
""", r"""                if: LowerOut\text_word_to_int\add(text "((cast: (@") != 0
                    return: 2
                held_array :int (cast: (int) (Walk\arena_type_to_int\array(arena field_type) != 0 && Walk\arena_type_to_int\pointer(arena field_type) = 0))
                typed_text :int 0
                if: held_array != 0
                    typed_text := LowerOut\text_word_to_int\add(text "KernelLmx")
                else:
                    typed_text := Walk\state_model_text_to_int\spelled(state field_type text)
""")
inside(r"""                if: LowerOut\text_word_to_int\add(text "))@") != 0
""", r"""                closing :@char "))@"
                if: held_array != 0
                    closing := "))"
                if: LowerOut\text_word_to_int\add(text closing) != 0
""")
t = t[:start] + part + t[stop:]
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: a method between the fields is passed over; an Array held by value in an element is its own node")
