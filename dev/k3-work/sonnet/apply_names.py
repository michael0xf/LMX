#!/usr/bin/env python3
# Item 36, sys.translate: the system TYPE names `ssize_t` and `sbyte` (kernel/types.lm2 gives them as other names of ptrdiff_t and schar) were missing from the
# names the emitter reads, so a method with such an input or result was refused (census: sized_literals). usage: python3 -I apply_names.py TREE
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = "ptrdiff_t intptr_t uintptr_t int8_t"
assert s.count(old) == 1, s.count(old)
s = s.replace(old, "ptrdiff_t intptr_t uintptr_t ssize_t sbyte int8_t")
p.write_bytes(s.replace("\n", nl).encode("utf-8"))
print("applied names")
