#!/usr/bin/env python3
# a TYPE value given to a TYPE input (`T :lmx` with `int`) left the generic variant of the method without a name: what stood under the pointer TYPE was the general Structure TYPE, which has
# no fields to name it (a scalar had no name either), the walk returned 2 with no words and the translator said «a fault of the translator, or no memory»: FxIdentity and its like (examples,
# 27 December; opus: the 14 with no words). The general TYPE is named `lmx`, a scalar by its TYPE name. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")
old = """                            if: pointed_type != 0 && (cast: (@KernelTypeFields) pointed_type\\storage)\\family = Types\\arena_to_ref_lmx\\structure(arena)
                                pointed_name := Names\\arena_address\\lookup(arena (cast: (@) (cast: (@KernelLmx) ((cast: (@KernelTypeFields) pointed_type\\storage)\\target)@)))
"""
assert t.count(old) == 1
new = """                            if: pointed_type != 0 && pointed_type = Types\\arena_to_ref_lmx\\structure(arena)
                                pointed_name := Names\\arena_bytes_count\\intern(arena "lmx" 3U)
                            if: pointed_type != 0 && pointed_type != Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@KernelTypeFields) pointed_type\\storage)\\family = Types\\arena_to_ref_lmx\\structure(arena)
                                pointed_name := Names\\arena_address\\lookup(arena (cast: (@) (cast: (@KernelLmx) ((cast: (@KernelTypeFields) pointed_type\\storage)\\target)@)))
                            if: pointed_type != 0 && (cast: (@KernelTypeFields) pointed_type\\storage)\\family != Types\\arena_to_ref_lmx\\structure(arena)
                                pointed_name := Types\\arena_type_to_ref_lmx\\system_name(arena pointed_type)
"""
t = t.replace(old, new)
if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
