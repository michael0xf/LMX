#!/usr/bin/env python3
# make_interp_case.py (haiku, 23 December 2026, for fable_pc): the three programs of fable_pc as program TEXTS for the interpreter check.
# Each text is the program without its include line and without comment lines, with a main: block that calls the program's entry (the
# interpreter takes its program from main:, as interpreter_check.lm2 does). The texts are written as LMX string literals in one test file
# that calls InterpreterCheck\text_expected_rule_to_int\program on each with the expected value -1 (no program gives it), so that the check prints
# the value the interpreter got, as "another value". Also writes the observed variant of program 1 (turns_root_observed.lm2): the same program
# that prints the place before each sys.endturn().
# Usage: python3 make_interp_case.py <folder with the three .lm2 files> <entries: Turns\run Client\run SendParent\run>
import io
import os
import sys

folder = sys.argv[1]
entries = sys.argv[2:5]
names = ["turns_root.lm2", "post_block.lm2", "send_parent.lm2"]
mains = []
for name, entry in zip(names, entries):
    lines = io.open(os.path.join(folder, name), encoding="utf-8").read().split("\n")
    body = [l for l in lines if not l.startswith("include:") and not l.lstrip().startswith("#")]
    while body and body[-1] == "":
        body.pop()
    mod = entry.split("\\")[0]
    body += ["main:", "    return: int", "    run:", "        return: " + entry + "()"]
    mains.append("\n".join(body) + "\n")


def lmx_literal(text):
    return '"' + text.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"') + '"'


out = ['include: "<stddef.h>"', "",
       "# The three programs of fable_pc as interpreter texts (haiku, 23 December 2026; made by make_interp_case.py from the three .lm2 files).",
       "# Each check expects -1, which no program gives: the check prints the value the interpreter got as \"another value\", or its refusal.",
       "FableThreeInterp:", "    import: @layout", "    return: int", "    run:", "        failed :int 0"]
for text in mains:
    out.append("        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(" + lmx_literal(text) + ", -1, 0)")
out += ['        Platform\\text_code\\line("fable three interpreter: failed" failed)', "        return: failed", "end: FableThreeInterp", ""]
io.open(os.path.join(folder, "fable_three_interp.lm2"), "w", encoding="utf-8", newline="\n").write("\n".join(out))

observed = io.open(os.path.join(folder, "turns_root.lm2"), encoding="utf-8").read()
observed = observed.replace("        if: Turns\\n < 3\n",
                            '        Platform\\text_code\\line("turn, the place holds" Turns\\n)\n        if: Turns\\n < 3\n')
io.open(os.path.join(folder, "turns_root_observed.lm2"), "w", encoding="utf-8", newline="\n").write(observed)
print("written: fable_three_interp.lm2, turns_root_observed.lm2")
