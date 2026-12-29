#!/usr/bin/env python3
# Over base233 with element-path (233H): AN INDEX ON AN ARRAY OF A NESTED BLOCK IS A FIELD, NOT A METHOD (opus, 29 December: element_row_deep, element_row_pointer,
# `p\detail\cells[2]`). The step into the block `detail` behind a pointer leaves the Model as the view of the path; a plain field step clears it, the indexed step
# inside a container did not, so the whole path was read as a method named and not called. Usage: fix_index_view.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = r'''                            state\pathtype := (cast: (@KernelLmx) (of_fields\target)@)
                            state\steptype := state\pathtype
                            out\path_cell := array_cell
                            out\path_owner := array_owner
                            out\container := 0
                            return: 0
'''
new = r'''                            state\pathtype := (cast: (@KernelLmx) (of_fields\target)@)
                            state\steptype := state\pathtype
                            out\path_cell := array_cell
                            out\path_owner := array_owner
                            out\container := 0
                            out\view := 0
                            return: 0
'''
assert t.count(old) == 1, t.count(old)
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
print("laid: an indexed step inside a block is a field, the view goes with it")
