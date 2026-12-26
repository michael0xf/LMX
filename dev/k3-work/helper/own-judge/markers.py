#!/usr/bin/env python3
# helper, 25 December 2026: a debugging copy of tools/lm3/own_judge.lm3 with a marker line c.puts("label") before the first line that is
# exactly each anchor (the stripped text), so that the last marker printed names the last stage the runner reached. Usage:
#   python3 markers.py SOURCE.lm3 OUT.lm3
import sys

ANCHORS = [
    ("rpath :[4096]char", "M1 args read"),
    ("hsize :size_t 32U", "M2 results read"),
    ("dir :@ c.opendir(@out[0])", "M3 hay built"),
    ("owns :int 0", "M4 folder opened"),
    ("cbytes :size_t 0U", "M7 folder done"),
    ("p :size_t 0U", "M9 first line"),
    ("wstart :@char 0", "M12 words"),
    ("c.free(hay)", "M13 before output"),
    ('c.printf("own %d" owns)', "M10 end"),
]

src_path, out_path = sys.argv[1], sys.argv[2]
with open(src_path, encoding="utf-8") as f:
    lines = f.read().split("\n")
done = set()
out = []
for line in lines:
    stripped = line.strip()
    for anchor, label in ANCHORS:
        if label not in done and stripped == anchor:
            indent = line[: len(line) - len(line.lstrip())]
            out.append(f'{indent}c.puts("{label}")')
            done.add(label)
    out.append(line)
missing = [label for _, label in ANCHORS if label not in done]
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out))
print("markers placed:", len(done), "missing:", missing)
