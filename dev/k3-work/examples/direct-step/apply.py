#!/usr/bin/env python3
# A step of a path takes a field that stands directly in the Structure reached, nothing further in (s1646/01b): the interpreter refuses a step that would pass over a
# modifier's block, by the translator's own method and words. Base: 6a9eb0ed1 (228). Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = """                if: Printer\\arena_place\\field(arena step) != Printer\\field\\group
                    step_name :@KernelLmx Names\\arena_slot\\lookup(arena step)
"""
new = old + """                    # the field stands under a modifier, which the path has to name: the step does not look into its block (as the translator refuses)
                    if: step_name != 0
                        walking_step :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                        if: walking_step != 0 && Walk\\state_step_modified_to_int\\passed_over(walking_step base step) != 0
                            Interpreter\\state_rule_to_int\\refuse(state "a step of a path takes a physical field: the field stands under a modifier, which the path has to name")
                            return: 0
"""
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
