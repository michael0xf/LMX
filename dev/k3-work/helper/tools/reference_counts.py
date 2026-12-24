#!/usr/bin/env python
# The walker over the kernel test references: it recomputes the byte counts of every == header
# and rewrites the file where they differ. The formats:
#   fold-reference.txt            == name source-bytes expected-bytes
#   reader-numbers-reference.txt  == name source-bytes tree-bytes comments
#   walk-own-reference.txt        == name source-bytes expected-bytes, the source many lines,
#                                  the expected block from the `list code` line to the next ==
# The expected block's count is its length up to the next == inclusive of the final newline;
# the source's count is its lines' lengths plus their newlines. Run:
#   python reference_counts.py <file>:<columns: 2|3|own> [...]
import sys


def fix(path, ncols):
    data = open(path, "rb").read()
    lines = data.split(b"\n")
    entries = []
    for i, ln in enumerate(lines):
        if ln.startswith(b"== "):
            parts = ln.split(b" ")
            entries.append((i, parts[1], [int(x) for x in parts[2:]]))
    fixed, checked = 0, 0
    out = lines[:]
    for k, (i, name, nums) in enumerate(entries):
        if len(nums) != ncols:
            print("BAD COLUMN COUNT", path, name, nums, "want", ncols)
            sys.exit(1)
        last = k + 1 == len(entries)
        start = i + 1
        end = entries[k + 1][0] if not last else len(lines)
        region = lines[start:end]
        if last and (not region or region[-1] != b""):
            print("NO TRAILING NEWLINE at", name)
            sys.exit(1)
        if ncols == 2 and region.count(b"list code") == 1:
            cut = region.index(b"list code")
            src = b"\n".join(region[:cut]) + b"\n"
            exp = b"\n".join(region[cut:])
            want = [len(src), len(exp) + (0 if last else 1)]
        else:
            src = region[0]
            exp = b"\n".join(region[1:])
            want = [len(src) + 1, len(exp) + (0 if last else 1)]
            if ncols == 3:
                want.append(nums[2])
        if nums != want:
            print("FIX", name.decode(), nums, "->", want)
            out[i] = b"== " + name + b" " + b" ".join(str(w).encode() for w in want)
            fixed += 1
        checked += 1
    if fixed:
        open(path, "wb").write(b"\n".join(out))
    print(path, "entries", checked, "fixed", fixed)


for arg in sys.argv[1:]:
    path, cols = arg.rsplit(":", 1)
    fix(path, int(cols))
