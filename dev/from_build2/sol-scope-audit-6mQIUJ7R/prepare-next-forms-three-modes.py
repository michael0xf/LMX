"""Prepare full-graph comparisons for marker-verified operator cases."""

import csv
from pathlib import Path
import re
import shutil
import sys

observed, fixtures = map(Path, sys.argv[1:])
fixtures.mkdir(parents=True)
snapshot = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)

with (observed / "results.tsv").open(encoding="utf-8", newline="") as report:
    rows = list(csv.DictReader(report, delimiter="\t"))
if not rows or any(row["verdict"] != "PASS" for row in rows):
    raise SystemExit("Every case must have passed its independent marker assertions")

with (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="") as manifest:
    print("name", "kind", "source", "pin", "entry", sep="\t", file=manifest)
    for row in rows:
        name = row["case"]
        source_name = f"{name}.lm3"
        result = snapshot.search((observed / f"{name}.log").read_text(encoding="utf-8"))
        if result is None:
            raise ValueError(f"Missing final graph for {name}")
        shutil.copyfile(observed / source_name, fixtures / source_name)
        (fixtures / f"{name}.expected").write_text(result[1], encoding="utf-8", newline="\n")
        print(name, "graph", f"tests/graph/{source_name}", "0 1 0", row["entry"], sep="\t", file=manifest)

print(f"Prepared {len(rows)} snapshots")
