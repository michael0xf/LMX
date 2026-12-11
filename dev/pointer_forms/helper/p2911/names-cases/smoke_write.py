"""Scratch test: write_md + active_lists against synthetic data, MD to a temp file."""
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scan_names_atoms as s

s.MD = Path(tempfile.gettempdir()) / "names_keys_i_test.md"

picked = [("rowA", ["p1" + s.SOURCE.pattern[:0]]), ]
labels = ["rowA", "rowB"]
counters = {
    "rowA": {"scanned": 10, "files": 3, "refused": 2, "refused_names": 1,
             "atom_occ": 7, "head_occ": 4, "other_occ": 1, "other_files": 1,
             "str_occ": 5, "str_files": 2},
    "rowB": {"scanned": 4, "files": 1, "refused": 0, "refused_names": 0,
             "atom_occ": 2, "head_occ": 0, "other_occ": 0, "other_files": 0,
             "str_occ": 0, "str_files": 0},
}
name_atom = Counter({"`+`": 5, "`->`": 2, "`k1`": 3, "`[]`": 1})
name_head = Counter({"`+`": 2, "`->`": 1, "`k1`": 3, "`[]`": 0})
table = sorted((name, name_atom[name] + name_head[name]) for name in name_atom)
table.sort(key=lambda item: (-item[1], item[0]))
occ_rows = defaultdict(Counter)
occ_rows["rowA"]["`+`"] = 5
occ_rows["rowA"]["`k1`"] = 3
occ_rows["rowB"]["`->`"] = 2
occ_rows["rowB"]["`[]`"] = 1
file_rows = defaultdict(Counter)
for label in labels:
    for name in occ_rows[label]:
        file_rows[label][name] = 1
with tempfile.TemporaryDirectory() as tmp:
    with open(Path(tmp) / "active.tsv", "w", encoding="utf-8", newline="") as handle:
        info = s.active_lists(handle)
        print("active:", info)
s.ALL_ROWS.clear()
s.ALL_ROWS.append({"row": "rowA", "path": s.ROOT / "selfbuild/tests/dyn/x_y.lm2",
                   "refused": True, "names": {"`+`"}})
s.write_md(picked, counters, table, name_atom, name_head, occ_rows, file_rows, labels, info)
text = s.MD.read_text(encoding="utf-8")
print("md bytes:", len(text))
print(text[:1500])
assert "| rowA | 10 | 3 | 2 | 1 | 7 | 4 | 1 | 1 | 5 | 2 |" in text
assert "`+`" in text and "OPERATOR" in text
print("OK")
