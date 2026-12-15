import csv
from pathlib import Path
import re
import shutil


job = Path(__file__).resolve().parent
inputs = job / "explicit-preflight-final-baseline"
source = job / "selected-explicit-call.lm3"
fixtures = job / "explicit-preflight-release-modes"
fixtures.mkdir()
snapshot_re = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)

with (inputs / "results.tsv").open(encoding="utf-8", newline="") as report:
    rows = [
        row for row in csv.DictReader(report, delimiter="\t")
        if row["operation"] == "run" and row["observed"] == "ok" and row["verdict"] == "PASS"
    ]
assert len(rows) == 6
with (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="") as manifest:
    print("name", "kind", "source", "pin", "entry", sep="\t", file=manifest)
    for row in rows:
        name = row["entry"].split("\\")[1]
        program = source
        if name == "run":
            program = inputs / "wide_pointer_scope.lm3"
        log = (inputs / f"{program.stem}-Use-{name}-run.log").read_text(encoding="utf-8")
        snapshot = snapshot_re.search(log)[1]
        shutil.copyfile(program, fixtures / f"{name}.lm3")
        (fixtures / f"{name}.expected").write_text(snapshot, encoding="utf-8", newline="\n")
        print(name, "graph", f"tests/graph/{name}.lm3", "0 1 0", row["entry"], sep="\t", file=manifest)
