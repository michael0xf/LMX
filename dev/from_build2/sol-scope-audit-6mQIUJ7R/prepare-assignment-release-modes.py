from pathlib import Path
import csv
import re
import shutil
import sys


observed, witnesses, fixtures = map(Path, sys.argv[1:])
fixtures.mkdir(parents=True)
with (observed / "results.tsv").open(encoding="utf-8", newline="") as report:
    rows = list(csv.DictReader(report, delimiter="\t"))
if not rows or any(row["verdict"] != "PASS" for row in rows):
    raise SystemExit("All independent assertions must pass before comparing the modes")

with (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="\n") as manifest:
    print("name", "kind", "source", "pin", "entry", sep="\t", file=manifest)
    for row in rows:
        name = row["case"]
        snapshot = re.search(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$",
                             (observed / f"{name}.log").read_text(encoding="utf-8"), re.M | re.S)
        if not snapshot:
            raise ValueError(f"Missing graph for {name}")
        shutil.copyfile(witnesses / f"{row['source']}.lm3", fixtures / f"{name}.lm3")
        (fixtures / f"{name}.expected").write_text(snapshot[1], encoding="utf-8", newline="\n")
        print(name, "graph", f"tests/graph/{name}.lm3", "0 1 0", row["entry"], sep="\t", file=manifest)
