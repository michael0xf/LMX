"""Is the ids table of NEW the table of BASE without the entries 'void' that the removed rows interned? (no translator)
    python -I -B idtable.py BASE NEW"""
import itertools
import re
import sys
from pathlib import Path

ROW = re.compile(r'\s+l2_ids_table\[\d+U\]: lmx_ids_code\("((?:[^"\\]|\\.)*)", \d+U\)')


def table(p):
    return [m.group(1) for m in map(ROW.match, Path(p).read_text(encoding="utf-8", errors="replace").split("\n")) if m]


b, n = table(sys.argv[1]), table(sys.argv[2])
vi = [i for i, x in enumerate(b) if x == "void"]
print("entries", len(b), len(n), "'void' in base at", vi, "in new at", [i for i, x in enumerate(n) if x == "void"])
need = len(b) - len(n)
found = None
for drop in itertools.combinations(vi, need):
    if [x for i, x in enumerate(b) if i not in drop] == n:
        found = drop
        break
print("new == base without %d 'void' entries at %s" % (need, found))
