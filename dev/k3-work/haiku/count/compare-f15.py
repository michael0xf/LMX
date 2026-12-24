# compare-f15.py (haiku, 24 December 2026): the old run 83709d1c1 against the full count of f15eab394, row by row, both classified by the
# expected exits of the f15eab394 table. Usage: python -I -B compare-f15.py OLD.tsv NEW.tsv. Prints the kinds of both, the transitions of the
# rows in both runs, and the kinds of the rows that the old run did not reach. Reads only.
import csv
import sys
from collections import Counter


def load(path):
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        index = {name: i for i, name in enumerate(header)}
        rows = {}
        for cells in reader:
            if not cells or cells[0].startswith("#"):
                continue
            key = (cells[index["case"]], cells[index["entry"]])
            rows[key] = cells[index["kind"]]
    return header, rows


old_header, old = load(sys.argv[1])
new_header, new = load(sys.argv[2])
print("old columns:", old_header)
print("new columns:", new_header)
print("old rows:", len(old), "new rows:", len(new))
print("old kinds:", dict(Counter(old.values())))
print("new kinds:", dict(Counter(new.values())))
common = [k for k in old if k in new]
print("rows in both:", len(common), "| old only:", len([k for k in old if k not in new]), "| new only:", len([k for k in new if k not in old]))
transitions = Counter((old[k], new[k]) for k in common)
print("transitions of the rows in both (old kind -> new kind: rows):")
for (a, b), n in sorted(transitions.items(), key=lambda item: -item[1]):
    print(f"  {a} -> {b}: {n}")
only_new = Counter(new[k] for k in new if k not in old)
print("kinds of the rows the old run did not reach:", dict(only_new))
print("rows that were value same in the old run and are not value same now (case, entry, new kind):")
for k in sorted(common):
    if old[k] == "value same" and new[k] != "value same":
        print(f"  {k[0]} | {k[1]} | {new[k]}")
