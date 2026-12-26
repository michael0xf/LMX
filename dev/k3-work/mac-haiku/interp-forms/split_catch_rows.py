#!/usr/bin/env python3
"""Diagnostic split of the items 6 and 7 rows: keep only the new rows whose 1-based numbers are given (the originals stay).

Usage (from the repository root):  python3 -B dev/k3-work/mac-haiku/interp-forms/split_catch_rows.py IN.lm2 OUT.lm2 1,2,3,4
The new rows are the pairs of lines `# items 6 and 7 (26 December 2026): …` and the row that follows them.
"""
import pathlib
import sys

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(keepends=True)
keep = {int(n) for n in sys.argv[3].split(",")}
out, number, skip = [], 0, False
for line in src:
    if line.startswith("        # items 6 and 7 (26 December 2026):"):
        number += 1
        skip = number not in keep
        if skip:
            continue
    elif skip:
        skip = False
        continue
    out.append(line)
pathlib.Path(sys.argv[2]).write_text("".join(out), encoding="utf-8")
print("kept new rows:", sorted(keep), "of", number)
