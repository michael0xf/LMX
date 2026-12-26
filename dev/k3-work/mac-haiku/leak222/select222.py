#!/usr/bin/env python3
"""The fifty neighbours of the 222 set (the leak edits and R10), picked from tools/lmx_dev/acceptance_cases.tsv, run from the root of the checkout.

The cases are taken in the table's order and by what their test file names: the modules the edits touch. Walk (walk.lm2, R02), Catalogue
(catalogue.lm2, R03), Reader (reader.lm2, R04), Operations and the L1 graph (l1_graph.lm2, R01), the L1 unit and receivers (l1_unit.lm2 and
l1_receivers.lm2, X1 and X2), and the Interpreter (interpreter.lm2, R10). A case of several groups is taken once, under the first group it names.
Quotas: walk 10, catalogue 8, reader 8, operations 6, unit or receivers 6, interpreter 8, then up to 4 of throws, catch and return by name.

Usage: python3 -B dev/k3-work/mac-haiku/leak222/select222.py OUTFILE
"""
import sys
from pathlib import Path

ROOT = Path.cwd()
TABLE = ROOT / "tools/lmx_dev/acceptance_cases.tsv"
TESTS = ROOT / "lmx-dev/kernel-3/tests"

rows = []
for line in TABLE.read_text(encoding="utf-8").splitlines():
    if not line or line.startswith("#"):
        continue
    fields = line.split("\t")
    if len(fields) >= 4:
        rows.append(fields)

GROUPS = [
    ("walk", ("GraphWalk\\", "Walk\\"), 10),
    ("catalogue", ("Catalogue\\",), 8),
    ("reader", ("Reader\\",), 8),
    ("operations", ("Operations\\", "L1Graph\\"), 6),
    ("unit", ("L1Unit\\", "L1Receivers\\", "Receivers\\"), 6),
    ("interpreter", ("Interpreter\\",), 8),
]

picked = []
seen = set()


def text_of(name):
    path = TESTS / name
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


for label, marks, quota in GROUPS:
    count = 0
    for r in rows:
        if count >= quota:
            break
        if r[0] in seen:
            continue
        if label in r[0] or any(m in text_of(r[1]) for m in marks):
            picked.append(r[0])
            seen.add(r[0])
            count += 1
    print(f"{label}: {count}", file=sys.stderr)

count = 0
for r in rows:
    if count >= 4:
        break
    if r[0] in seen:
        continue
    if r[0].startswith(("throws", "catch", "return")):
        picked.append(r[0])
        seen.add(r[0])
        count += 1
print(f"by name: {count}", file=sys.stderr)

# fill up to fifty with the first cases whose test file runs the interpreter or a walk, in the table's order
for r in rows:
    if len(picked) >= 50:
        break
    if r[0] in seen:
        continue
    text = text_of(r[1])
    if "Interpreter\\" in text or "Walk\\" in text:
        picked.append(r[0])
        seen.add(r[0])
print(f"after the fill: {len(picked)}", file=sys.stderr)

picked = picked[:50]
Path(sys.argv[1]).write_text("\n".join(picked) + "\n", encoding="utf-8")
print(f"{len(picked)} cases written to {sys.argv[1]}", file=sys.stderr)
