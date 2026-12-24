#!/usr/bin/env python3
# make_keep_interp.py (haiku, 23 December 2026, for fifth): the two root-keeps programs as interpreter texts in one test file (keep_interp.lm2),
# each with its main: block that calls its entry, checked against -1 (no program gives it), so that the check prints the value each program got.
# The include and the comment lines are left out of the texts. Usage: make_keep_interp.py (in this folder; writes keep_interp.lm2 beside it).
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))

def text_of(name, entry):
    lines = io.open(os.path.join(HERE, name), encoding="utf-8").read().split("\n")
    body = [l for l in lines if not l.startswith("include:") and not l.lstrip().startswith("#")]
    while body and body[-1].strip() == "":
        body.pop()
    body += ["main:", "    return: int", "    run:", "        return: %s\\run()" % entry]
    return "\n".join(body) + "\n"

def literal(text):
    return '"' + text.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"') + '"'

PROGRAMS = [("keep_count.lm2", "KeepCount", "count"), ("keep_bare.lm2", "KeepBare", "bare"), ("keep_outer.lm2", "KeepOuter", "outer")]
out = [
    'include: "<stddef.h>"',
    "",
    "# fifth's two root cases through the interpreter (haiku, 23 December 2026): each expects -1, which no program gives; the check prints the value.",
    "KeepInterp:",
    "    import: @layout",
    "    return: int",
    "    run:",
    "        failed :int 0",
]
for file, entry, tag in PROGRAMS:
    out.append("        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(%s, -1, 0)" % literal(text_of(file, entry)))
    out.append('        Platform\\text_code\\line("keep %s: failed so far" failed)' % tag)
out += ["        return: failed", "end: KeepInterp", ""]
io.open(os.path.join(HERE, "keep_interp.lm2"), "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("written keep_interp.lm2")
