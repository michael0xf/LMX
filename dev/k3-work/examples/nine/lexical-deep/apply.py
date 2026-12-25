#!/usr/bin/env python3
# nine/lexical-deep (examples, 25 December 2026; over fd4d6a9c3). `\d\v`: the reader gives a leading backslash over the path `d\v`. Where no local of the
# activation bears the name of its first step, that path is read and written as `d\v` is: the lexical scope holds `d` (LMX_semantics 13.2). A local of the same
# name keeps the refusal. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
text = open(where, newline="").read()
for steps, then in (("steps", "computed"), ("(cast: (@@) holder\\storage)", "targeted")):
    line = "source :@@ Interpreter\\state_name_to_ref_ref\\declared_in_graph(state Names\\arena_slot\\lookup(arena %s))\n" % steps
    assert text.count(line) == 1, (steps, text.count(line))
    at = text.index(line)
    start = text.rfind("\n", 0, at) + 1
    pad = text[start:at]
    body = [
        "deeper :@@ %s" % steps,
        "if: Printer\\arena_place\\field(arena deeper) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena deeper) \"\\\\\") != 0",
        "    under :@KernelLmx (cast: (@KernelLmx) deeper@)",
        "    if: length(under) > 1U && state\\frame != 0 && Interpreter\\frame_name_to_ref_ref\\place(arena state\\frame Names\\arena_slot\\lookup(arena (cast: (@@) under\\storage))) = 0",
        "        return: Interpreter\\state_slot_to_int\\%s(state deeper)" % then,
        "    ---",
    ]
    text = text[:start] + "".join(pad + one + "\n" for one in body) + text[start:]
open(where, "w", newline="").write(text)
