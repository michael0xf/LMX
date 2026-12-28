#!/usr/bin/env python3
# DO NOT LAY (27 December, late): superseded — the l1_* rows are right by apply_unit_program_graph.py + apply_thread_program_graph.py, no refusal is needed.
# Item 36, sys.translate (opus, 27 December, with apply_alias.py and apply_method.py). A method of the selected Structure that leaves out an input of a method of
# the kernel would read it, in the unit, from a graph that holds no place for it (`the graph holds no place for the input … of the method …`; census:
# l1_emit_expr, l1_text): the call is refused by words. Calls of one method of the kernel by another stand as they were: many such reads are never reached.
# usage: python3 -I apply_unit_method_refusal.py TREE (over join228)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                if: input_named() = 0
                    return: -1
'''
new = '''                if: input_named() = 0
                    return: -1
                # a unit of sys.translate (state protos): the call is the text's own, the method called is not
                if: state\\protos != 0 && Unit\\state_node_to_int\\selected(state holder) = 0 && state\\method != 0 && Unit\\state_node_to_int\\selected(state state\\method) != 0
                    return: Walk\\state_rule_to_int\\refuse(state "a call of this text leaves out an input of a method of the kernel, which a translated text cannot read: give the input")
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied unit method refusal")
