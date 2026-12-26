#!/usr/bin/env python3
# TinyCC on macOS defines __GNUC__ (4), so the five prototypes of the sized atomics, guarded by `!defined(__GNUC__) || defined(__clang__)`, are skipped there: the calls are implicit
# `int` functions, a pointer read by __atomic_load_8 is cut to 32 bits, and every program of the join of 224 ends by a fault on the Mac (the empty one too).
#   python3 -B apply_mac_guard.py TREE   (over the join of 224: kernel/target.lm2)
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/target.lm2"
t = p.read_bytes()
old = b'"!defined(__GNUC__) || defined(__clang__)"'
assert t.count(old) == 5, t.count(old)
p.write_bytes(t.replace(old, b'"!defined(__GNUC__) || defined(__clang__) || defined(__TINYC__)"'))
print("applied: TinyCC keeps the atomic prototypes")
