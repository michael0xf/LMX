#!/usr/bin/env python3
# The mend of 225 (sljit_bool, exit 5): sys.translate of a selected Structure writes machine code from the unit's L1, which has neither a frame Array nor a constant
# table. There (state\protos != 0) a local Array is an Array of the arena, as in 224. usage: python3 -I apply_protos.py TREE (over apply_readonly laid)
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = "source != 0 || state\\method = 0 || state\\method = state\\code_root\n                    return: -1\n"
new = ("source != 0 || state\\method = 0 || state\\method = state\\code_root\n                    return: -1\n"
       "                # sys.translate of a selected Structure writes machine code from the unit's L1, which has no frame Array and no table: only where C is written\n"
       "                if: state\\protos != 0\n                    return: -1\n")
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied protos")
