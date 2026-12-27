#!/usr/bin/env python3
# apply_occ5.py KERNEL (mac-haiku, 26 December 2026): the name in the const refusal of a composite written by name in a statement (part 2,
# the statement road): `(0)value := 8`, `((0)field) := 5`, `(1)v += 2`. That refusal prints state\wanted, which holds the occurrence's number or
# the right side. Before it, the question that occurrence asks (Walk\state_slot_number_to_int\parsed) gives the name, and state\wanted := the
# name. The bare-name refusal above it is unchanged. The anchor must be found exactly once, or the script stops.
import pathlib, sys

kernel = pathlib.Path(sys.argv[1])
walk = kernel / "walk.lm2"
src = walk.read_text(encoding="utf-8")
IF = "if: Walk\\state_slot_const_written\\const_written(state written + each_named) != 0"
RET = 'return: Walk\\state_rule_to_int\\refuse(state "the binding is const: nothing writes it by name (LMX_semantics :1648)")'
anchor = "\n" + " " * 24 + IF + "\n" + " " * 28 + RET
found = src.count(anchor)
if found != 1:
    sys.exit(f"statement composite site: anchor found {found} times, expected 1")
new = "\n".join([
    " " * 24 + IF,
    " " * 28 + "const_number :size_t 0U",
    " " * 28 + "const_name :@KernelLmx 0",
    " " * 28 + "if: Walk\\state_slot_number_to_int\\parsed(state written + each_named @const_number @const_name) != 0",
    " " * 32 + "state\\wanted := const_name",
    " " * 28 + RET,
])
src = src.replace(anchor, "\n" + new, 1)
walk.write_text(src, encoding="utf-8")
print("applied: walk.lm2 1 name edit (statement composite site)")
