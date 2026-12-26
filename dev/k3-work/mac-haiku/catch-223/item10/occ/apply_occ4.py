#!/usr/bin/env python3
# apply_occ4.py KERNEL (mac-haiku, 26 December 2026): the name in the const refusal of a composite write (part 2). The three refusals of a composite
# under const (the assignment inside an expression, the prefix and the suffix increment) print state\wanted, which holds the occurrence's number or the
# right side there. Before each refusal the question that occurrence asks (Walk\state_slot_number_to_int\parsed) gives the cell's number and name;
# when it answers, state\wanted := the name. Nothing else changes. Each anchor must be found exactly once, or the script stops.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
walk = kernel / "walk.lm2"
src = walk.read_text(encoding="utf-8")
REFUSE = 'outcome := Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'
PLACE = "if: Walk\\state_slot_to_int\\place(state {slot}) != 0"
CONST = "if: Walk\\state_slot_const_written\\const_written(state {slot}) != 0"
SITES = [
    # (label, slot, indent of the place line, indent of the refusal line)
    ("infix assignment", "operands", 28, 36),
    ("prefix increment", "(cast: (@@) holder\\storage)", 28, 36),
    ("suffix increment", "(cast: (@@) holder\\storage)", 24, 32),
]
for label, slot, p_ind, r_ind in SITES:
    c_ind = p_ind + 4
    anchor = "\n" + "\n".join([
        " " * p_ind + PLACE.format(slot=slot),
        " " * c_ind + CONST.format(slot=slot),
        " " * r_ind + REFUSE,
    ])
    found = src.count(anchor)
    if found != 1:
        sys.exit(f"{label}: anchor found {found} times, expected 1")
    ind = " " * r_ind
    src = src.replace(anchor, "\n" + "\n".join([
        " " * p_ind + PLACE.format(slot=slot),
        " " * c_ind + CONST.format(slot=slot),
        ind + "const_number :size_t 0U",
        ind + "const_name :@KernelLmx 0",
        ind + f"if: Walk\\state_slot_number_to_int\\parsed(state {slot} @const_number @const_name) != 0",
        ind + "    state\\wanted := const_name",
        ind + REFUSE,
    ]), 1)
walk.write_text(src, encoding="utf-8")
print("applied: walk.lm2 3 name edits")
