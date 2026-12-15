from pathlib import Path
import csv
import re
import shutil
import sys


job = Path(__file__).resolve().parent
observed, fixtures = map(Path, sys.argv[1:])
fixtures.mkdir(parents=True)
snapshot = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)
with (observed / "results.tsv").open(encoding="utf-8", newline="") as report:
    rows = [row for row in csv.DictReader(report, delimiter="\t") if row["verdict"] == "PASS"]
if len(rows) < 10:
    raise SystemExit("Expected at least the nine standalone controls and one skipped actual")

with (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="\n") as manifest:
    print("name", "kind", "source", "pin", "entry", sep="\t", file=manifest)
    for row in rows:
        name = row["case"]
        source = "assignment-value-controls.lm3"
        entry = f"Trial\\{name}"
        if name == "method":
            source = "assignment-value-method.lm3"
            entry = ""
        if name == "method_actual":
            source = "assignment-actual-method.lm3"
            entry = ""
        if name in {"adjacent", "enclosed", "compose", "demanded", "skipped_actual"}:
            source = "assignment-actual-shapes.lm3"
        if name in {"ordinary", "explicit"}:
            source = "assignment-structural-actuals.lm3"
        result = snapshot.search((observed / f"{name}.log").read_text(encoding="utf-8"))
        if not result:
            raise ValueError(f"Missing graph for {name}")
        shutil.copyfile(job / source, fixtures / f"{name}.lm3")
        (fixtures / f"{name}.expected").write_text(result[1], encoding="utf-8", newline="\n")
        print(name, "graph", f"tests/graph/{name}.lm3", "0 1 0", entry, sep="\t", file=manifest)
