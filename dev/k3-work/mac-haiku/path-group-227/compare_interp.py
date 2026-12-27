#!/usr/bin/env python3
# compare_interp.py (mac-haiku, 27 December 2026): the interpreter's answers of the catalogue, before (base) and after (edited), name by name.
# Also reports the answers of the methods that translate today on 225 (status 0 and C on the base translation rows, given as the 3rd argument).
#   python3 -B compare_interp.py BASE_INTERP.tsv AFTER_INTERP.tsv TRANSLATE_BASE_ROWS.tsv
import sys


def load(path, columns):
    rows = {}
    with open(path, encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            fields = line.rstrip("\n").split("\t")
            rows[(fields[1], fields[3])] = tuple(fields[4:4 + columns])
    return rows


base = load(sys.argv[1], 2)
after = load(sys.argv[2], 2)
translating = set()
with open(sys.argv[3], encoding="utf-8") as handle:
    next(handle)
    for line in handle:
        fields = line.rstrip("\n").split("\t")
        if fields[4] == "0" and fields[5] == "C":
            translating.add((fields[1], fields[3]))
same = sorted(set(base) & set(after))
differ = [key for key in same if base[key] != after[key]]
print(f"interpreter answers: base {len(base)}, after {len(after)}; equal before and after: {len(same) - len(differ)} of {len(same)}")
print(f"methods that translate today on 225: {len(translating)}; their interpreter answers equal before and after: "
      f"{sum(1 for key in translating if key in base and key in after and base[key] == after[key])} of {len(translating)}")
for key in differ:
    print(f"DIFFERENT {key[0]} {key[1]}: base {base[key][0]} {base[key][1][:100]} | after {after[key][0]} {after[key][1][:100]}")
for key in sorted(translating):
    print(f"TRANSLATING {key[0]} {key[1]}: interpreter base {base.get(key)} after {after.get(key)}")
