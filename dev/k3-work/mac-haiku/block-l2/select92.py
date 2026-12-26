#!/usr/bin/env python3
"""The fifty neighbours of the L2 change, picked from tools/lmx_dev/acceptance_cases.tsv (run from the root of the checkout).

By subject, from the names of the table: interpreter_*, throws*, catch*, return*, const*, immutable*, root_* (the first ones in
the table's order, as many as the quota says). The table has no case named by else, if or while: those come from the statements
their test file holds (`else:`, `if:`, `while:`), the first ten not picked yet. The list is written one case a line.

Usage: python3 -B dev/k3-work/mac-haiku/block-l2/select92.py OUTFILE
"""
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
rows = []
for line in (ROOT / "tools/lmx_dev/acceptance_cases.tsv").read_text(encoding="utf-8").splitlines():
    if not line or line.startswith("#"):
        continue
    fields = line.split("\t")
    if len(fields) >= 4:
        rows.append(fields)

QUOTA = [("interpreter_", 8), ("throws", 8), ("catch", 5), ("return", 5), ("const", 4), ("immutable", 2), ("root_", 8)]
picked = []
for prefix, count in QUOTA:
    taken = [r[0] for r in rows if r[0].startswith(prefix) and r[0] not in picked]
    picked += taken[:count]

STATEMENT = re.compile(r"\b(else|while|if):")
by_statement = []
for r in rows:
    if r[0] in picked:
        continue
    source = ROOT / "lmx-dev/kernel-3/tests" / r[1]
    if not source.is_file():
        continue
    if STATEMENT.search(source.read_text(encoding="utf-8", errors="replace")):
        by_statement.append(r[0])
picked += by_statement[:10]
picked = picked[:50]

Path(sys.argv[1]).write_text("\n".join(picked) + "\n", encoding="utf-8")
print(f"picked {len(picked)} of {len(rows)} rows; by statement in the test file: {min(10, len(by_statement))}")
