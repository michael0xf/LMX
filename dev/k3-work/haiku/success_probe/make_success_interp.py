#!/usr/bin/env python3
# make_success_interp.py (haiku, 23 December 2026, for fifth): the program success_user.lm2 as an interpreter text, the same way make_interp_case.py
# makes the three programs of fable_pc: without the include and the comment lines, with a main: block that calls the entry, written as an LMX string
# in a test file that calls InterpreterCheck\text_expected_rule_to_int\program with the expected value -1 (no program gives it), so that the check
# prints what the interpreter got. Usage: make_success_interp.py <folder of success_user.lm2> (writes success_interp.lm2 beside it)
import io
import os
import sys

folder = sys.argv[1]
lines = io.open(os.path.join(folder, "success_user.lm2"), encoding="utf-8").read().split("\n")
body = [l for l in lines if not l.startswith("include:") and not l.lstrip().startswith("#")]
while body and body[-1] == "":
    body.pop()
body += ["main:", "    return: int", "    run:", "        return: SuccessProbe\\run()"]
text = "\n".join(body) + "\n"
literal = '"' + text.replace("\\", "\\\\").replace("\n", "\\n").replace('"', '\\"') + '"'
out = ['include: "<stddef.h>"', "",
       "# The success program as an interpreter text (haiku, 23 December 2026): the check expects -1, which no program gives, and prints the value the",
       "# interpreter got (\"another value\") or its refusal.",
       "SuccessInterp:", "    import: @layout", "    return: int", "    run:", "        failed :int 0",
       "        failed := failed + InterpreterCheck\\text_expected_rule_to_int\\program(" + literal + ", -1, 0)",
       '        Platform\\text_code\\line("success interpreter: failed" failed)', "        return: failed", "end: SuccessInterp", ""]
io.open(os.path.join(folder, "success_interp.lm2"), "w", encoding="utf-8", newline="\n").write("\n".join(out))
print("written: success_interp.lm2")
