#!/usr/bin/env python3
# mac, 23 December 2026: what ~2000 rows of the native table add to a product's text: one line each, `(@Module\group\method N)`,
# under `natives:`, the paths of the methods as the text itself nests them (module, group, method by indentation). Appends them
# to a copy of a product's <name>.lmx.   python3 -B dev/k3-work/mac/native-measure/lines.py <in.lmx> <out.lmx> [<how many>]
import re, sys
source = open(sys.argv[1], encoding="utf-8", errors="replace").read()
want = int(sys.argv[3]) if len(sys.argv) > 3 else 1966
paths, at = [], {}
for line in source.split("\n"):
    m = re.match(r"^( *)([A-Za-z_]\w*):\s*(#.*)?$", line)
    if not m:
        continue
    depth = len(m.group(1)) // 4
    at[depth] = m.group(2)
    for d in [d for d in at if d > depth]:
        del at[d]
    if depth == 3 and 1 in at and 2 in at:
        paths.append("\\".join((at[1], at[2], at[3])))
rows = [f"    (@{paths[i % len(paths)]} {i})" for i in range(want)]
block = "natives:\n" + "\n".join(rows) + "\n"
open(sys.argv[2], "w", encoding="utf-8").write(source.rstrip("\n") + "\n" + block)
print(f"method paths found {len(paths)}; lines {want}; bytes added {len(block.encode())}; text before {len(source.encode())}")
