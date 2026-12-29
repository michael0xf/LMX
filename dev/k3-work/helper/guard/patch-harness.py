#!/usr/bin/env python3
# patch-harness.py (helper, 29 December 2026; opus, 09:18: the product of each case runs under the guard, LD_PRELOAD, and the tool does not).
# It edits only a copy of the acceptance harness (the copy is ours, not the tree's): the two lines that run a case's product get LD_PRELOAD from
# LMX_GUARD, and their memory limit comes from LMX_PRODUCT_VMEM_KIB (never-given-back memory is raised in our copy, not in the tree's).
# The tool's own runs are not touched. Usage: patch-harness.py HARNESS_COPY
import sys

path = sys.argv[1]
with open(path, encoding="utf-8", newline="") as f:
    text = f.read()
lines = text.split("\n")
edits = [
    (290, 'ulimit -v $((1212 * 1024))', 'ulimit -v ${LMX_PRODUCT_VMEM_KIB:-8388608}'),
    (290, 'exec env PATH="$folder/product:$PATH" timeout 120 lmx',
          'exec env LD_PRELOAD="$LMX_GUARD" PATH="$folder/product:$PATH" timeout 120 lmx'),
    (313, 'ulimit -v $((1212 * 1024))', 'ulimit -v ${LMX_PRODUCT_VMEM_KIB:-8388608}'),
    (313, 'exec timeout 120 "$folder/second/product/lmx"',
          'exec env LD_PRELOAD="$LMX_GUARD" timeout 120 "$folder/second/product/lmx"'),
]
for line_no, old, new in edits:
    i = line_no - 1
    if old not in lines[i]:
        sys.exit("line %d does not hold %r: %s" % (line_no, old, lines[i][:200]))
    lines[i] = lines[i].replace(old, new, 1)
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write("\n".join(lines))
print("harness copy patched: %d edits" % len(edits))
