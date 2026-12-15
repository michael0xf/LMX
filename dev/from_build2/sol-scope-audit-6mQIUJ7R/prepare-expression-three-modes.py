"""Prepare full cross-executor snapshots after independent marker assertions."""

import csv
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parents[2]
source = base / "steps/witnesses/expression-grouping-20261203/expression-sequences.lm3"
observations, fixtures = map(Path, sys.argv[1:])
fixtures.mkdir(parents=True)
after = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)
with (observations / "results.tsv").open(encoding="utf-8", newline="") as f:
    rows = [row for row in csv.DictReader(f, delimiter="\t") if row["verdict"] == "PASS" and row["phase"] == "ok"]
if not rows:
    raise SystemExit("There are no positive and independently verified runs to compare.")
with (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="\n") as f:
    print("name", "kind", "source", "pin", "entry", sep="\t", file=f)
    for row in rows:
        entry = row["entry"]
        name = entry.split("\\")[1]
        observed = observations / f"{source.stem}-Trial-{name}-run.log"
        snapshot = after.search(observed.read_text(encoding="utf-8"))
        if snapshot is None:
            raise ValueError(f"Missing graph snapshot in {observed}")
        (fixtures / f"{name}.lm3").write_bytes(source.read_bytes())
        (fixtures / f"{name}.expected").write_text(snapshot[1], encoding="utf-8", newline="\n")
        print(name, "graph", f"tests/graph/{name}.lm3", "0 1 0", entry, sep="\t", file=f)
print(f"Prepared {len(rows)} verified snapshots.")
