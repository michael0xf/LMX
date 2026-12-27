#!/usr/bin/env python3
# repeat4_compare.py (mac-haiku, 27 December 2026): reads silent14/repeat4-225.tsv (written by repeat4.py) and says, for each of the four
# neighbours: whether the same tool gives the same lmx.c and lmx.lmx in its two rounds (round 1 against round 2), and whether the two
# tools differ in the same round. Repeats that differ would mean a random difference; then the cross-tool difference is not yet explained.
#   python3 -B repeat4_compare.py
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "repeat4-225.tsv", encoding="utf-8"), delimiter="\t"))
by = {(r["round"], r["tool"], r["name"]): r for r in rows}
names = sorted({r["name"] for r in rows})
print("name\texit r1/r2 (unpatched, patched)\tsame tool, rounds equal (lmx.c, lmx.lmx)\tcross tool, round 1 (lmx.c, lmx.lmx)")
for n in names:
    exits = "/".join(by[(f"r{k}", t, n)]["exit"] for k in (1, 2) for t in ("unpatched", "patched"))
    same = []
    for t in ("unpatched", "patched"):
        a, b = by[("r1", t, n)], by[("r2", t, n)]
        same.append(f"{t}: c={'yes' if a['lmx.c sha256'] == b['lmx.c sha256'] else 'NO'} "
                    f"lmx={'yes' if a['lmx.lmx sha256'] == b['lmx.lmx sha256'] else 'NO'}")
    u, p = by[("r1", "unpatched", n)], by[("r1", "patched", n)]
    cross = f"c={'same' if u['lmx.c sha256'] == p['lmx.c sha256'] else 'differs'} lmx={'same' if u['lmx.lmx sha256'] == p['lmx.lmx sha256'] else 'differs'}"
    print(f"{n}\t{exits}\t{'; '.join(same)}\t{cross}")
