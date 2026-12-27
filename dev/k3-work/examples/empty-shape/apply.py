#!/usr/bin/env python3
# a call through a value whose Structure TYPE describes no Structure (an empty target) set the group of its labels to 0; the places of 0 were then asked for and told as a refusal of memory
# («places : no memory for the list of places», exit 14 «or no memory»): curry and the other names of the library with no words (examples, 27 December; opus). The labels stay with the called
# group then. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
lines = t.split("\n")
out, laid, i = [], 0, 0
while i < len(lines):
    l = lines[i]
    out.append(l)
    if l.lstrip().startswith("shape_owner :@KernelLmx "):
        ind = l[:len(l) - len(l.lstrip(" "))]
        body = []
        j = i + 1
        while j < len(lines) and (not lines[j].strip() or len(lines[j]) - len(lines[j].lstrip(" ")) >= len(ind)):
            body.append(lines[j])
            j += 1
        if any("label_group := shape_owner" in b for b in body):
            out.append(ind + "if: shape_owner != 0")
            out += [("    " + b) if b.strip() else b for b in body]
            laid += 1
            i = j
            continue
    i += 1
assert laid == 1, laid
t = "\n".join(out)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
