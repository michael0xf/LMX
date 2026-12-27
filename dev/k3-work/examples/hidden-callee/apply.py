#!/usr/bin/env python3
# the writer of a method's hidden places read `state\callee` again after writers inside its loop had set it to 0: `method_group_to_ref_lmx\of(state 0)` -- the translator crashed (examples, 26 December;
# opus: a text of the library). The method called is kept at the entry and read from there, and given back to `state` at each place. Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()
crlf = "\r\n" in text
if crlf:
    text = text.replace("\r\n", "\n")
a = text.index("                above :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state state\\callee)\\parent\n                # the module is an owner too")
b = text.index("\n        state_", a)
body = text[a:b]
head = "                above :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state state\\callee)\\parent\n"
body = body.replace(head, "                called :@KernelLmx state\\callee\n                above :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state called)\\parent\n", 1)
loop = "                    while: index < (cast: (size_t) -1)\n"
assert body.count(loop) == 1
body = body.replace(loop, loop + "                        # a writer of the place before may have named its own callee: the method called is given back\n                        state\\callee := called\n")
n = 0
for old, new in (("Walk\\method_group_to_ref_lmx\\of(state state\\callee)", "Walk\\method_group_to_ref_lmx\\of(state called)"), ("Walk\\state_node_text_size_to_int\\writes(state state\\callee ", "Walk\\state_node_text_size_to_int\\writes(state called "), ("kept_called :@KernelLmx state\\callee\n", "kept_called :@KernelLmx called\n")):
    n += body.count(old)
    body = body.replace(old, new)
assert n >= 5, n
text = text[:a] + body + text[b:]
if crlf:
    text = text.replace("\n", "\r\n")
open(p, "w", newline="").write(text)
