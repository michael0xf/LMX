#!/usr/bin/env python3
# The mend of 225 over apply_readonly + apply_framed already laid: a list written in a call (`total([1 2 3])`), as an operand of copy or `[a: b]`, of a throw or
# of a post is a value without a name, which the walk makes into a temporary; no use of its made name stands in the text, so it was taken for a constant. A
# constant or an Array of the frame is only a declaration that stands as a statement of the body. usage: python3 -I apply_literal.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''            # 1 where the cell target is the cell at slot or stands below it
            cell:
                arena :@KernelArena state\\arena
                if: slot = target
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                holder :@KernelLmx 0
                if: field = Printer\\field\\composite
                    holder := Names\\arena_slot\\lookup(arena slot)
                else:
                    if: field = Printer\\field\\frame || field = Printer\\field\\group || field = Printer\\field\\square || field = Printer\\field\\declaration
                        holder := (cast: (@KernelLmx) slot@)
                if: holder = 0
'''
new = '''            # 1 where the cell target is a statement: the cell at slot, or a statement of a block below it. An expression is not entered: a list written in
            # it is a value without a name (a temporary of the arena), never a declaration
            cell:
                arena :@KernelArena state\\arena
                if: slot = target
                    return: 1
                field :int Printer\\arena_place\\field(arena slot)
                holder :@KernelLmx 0
                if: field = Printer\\field\\group
                    holder := (cast: (@KernelLmx) slot@)
                if: field = Printer\\field\\frame
                    word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: word != 0 && Walk\\lmx_text_to_int\\among(word "if else while for each until") != 0
                        holder := (cast: (@KernelLmx) slot@)
                if: holder = 0
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied literal")
