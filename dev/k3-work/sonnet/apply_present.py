#!/usr/bin/env python3
# DO NOT LAY (27 December): the emitter does not take the form written without `present` either; apply_step.py teaches the emitter the step instead.
# The mend of 225 (the census of sys.translate: 37 programs refused at `l_Records_owner_to_ref_lmx_present(...)\storage`): under state\protos (sys.translate of a selected
# Structure writes machine code) a field read in place writes no call of `present`, the form both writers already write for a source without that method: a null
# owner is then the machine's signal. The C of a program does not change. usage: python3 -I apply_present.py TREE
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/walk.lm2"; b = p.read_bytes(); nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = """                if: present_call = 0
                    return: (cast: (int) (LowerOut\\text_char_to_int\\put(text '(') != 0)) * 2
"""
new = """                if: present_call = 0 || state\\protos != 0
                    return: (cast: (int) (LowerOut\\text_char_to_int\\put(text '(') != 0)) * 2
"""
assert s.count(old) == 2, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied present")
