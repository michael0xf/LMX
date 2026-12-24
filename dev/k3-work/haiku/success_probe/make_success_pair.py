#!/usr/bin/env python3
# make_success_pair.py (haiku, 23 December 2026, for fifth's probe of the bare success write): one interpreter test with two programs. The first
# writes success := 1 and returns 0 (the program of the probe as before); the second writes success := 1 and then returns success, so the value
# it returns is the value the write left in the cell (1 when the write is reached, and the check then prints "another value: 1"). Both are checked
# against -1 (no program gives it), so the check prints the value each program got or the refusal. Writes success_interp.lm2 beside this file.
# Usage: make_success_pair.py  (on Windows or WSL; no translation here)
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))

def main_block(entry):
    return "main:\n    return: int\n    run:\n        return: %s\\run()\n" % entry

PROGRAMS = {
    "probe": "SuccessProbe:\n    import: @layout\n    return: int\n    run:\n        success := 1\n        return: 0\n" + main_block("SuccessProbe"),
    "read": "SuccessRead:\n    import: @layout\n    return: int\n    run:\n        success := 1\n        return: success\n" + main_block("SuccessRead"),
}

def literal(text):
    return '"' + text.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"') + '"'

out = [
    'include: "<stddef.h>"',
    "",
    "# The bare success write, two programs (haiku, 23 December 2026): each expects -1, which no program gives; the check prints what the interpreter got.",
    "SuccessInterp:",
    "    import: @layout",
    "    return: int",
    "    run:",
    "        failed :int 0",
]
for name in ("probe", "read"):
    out.append("        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(%s, -1, 0)" % literal(PROGRAMS[name]))
    out.append('        Platform\\text_code\\line("success %s: failed so far" failed)' % name)
out += ["        return: failed", "end: SuccessInterp", ""]
io.open(os.path.join(HERE, "success_interp.lm2"), "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("written success_interp.lm2 with", len(PROGRAMS), "programs")
