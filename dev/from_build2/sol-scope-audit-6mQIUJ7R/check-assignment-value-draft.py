"""Verify value snapshots from writes, with separate caller-scope checks."""

import argparse
import csv
from pathlib import Path
import re
import subprocess


CASES = {
    "one": (7, 7, 0, 0),
    "chained": (7, 707, 0, 0),
    "two_writes": (79, 9, 0, 0),
    "field": (38, 37, 0, 0),
    "index": (9, 8, 1, 0),
    "pointer": (9, 8, 0, 0),
    "skipped": (1, 5, 0, 0),
    "looping": (0, -1, 3, 2),
}
ACTUALS = {
    "adjacent": (6005, 88, 0),
    "enclosed": (6002, 88, 0),
    "compose": (50005, 88, 0),
    "demanded": (8007, 88, 1),
    "skipped_actual": (1100, 88, 0),
}
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)
FIELDS = re.compile(r"^ *Observed:\n((?: +int: \w+ -?\d+\n)+)", re.M)


def check(graph, output, rows, source, markers, entry_prefix="Trial\\"):
    failures = 0
    for name, expected in markers.items():
        command = [graph, "0", "entry", "0", "--", "run", source, "1"]
        if entry_prefix:
            command.append(entry_prefix + name)
        run = subprocess.run(command, cwd=output, capture_output=True, text=True, encoding="utf-8", timeout=15)
        log = run.stdout + run.stderr
        (output / f"{name}.log").write_text(log, encoding="utf-8", newline="\n")
        snapshot = AFTER.search(log)
        found = FIELDS.search(snapshot[1]) if snapshot else None
        actual = tuple(map(int, re.findall(r"int: \w+ (-?\d+)", found[1]))) if found else None
        answer = re.search(r"^graph: (?:run|build) answered \d+", log, re.M)
        passed = run.returncode == 0 and expected == actual
        failures += not passed
        rows.writerow((name, expected, actual, answer[0] if answer else run.returncode, "PASS" if passed else "FAIL"))
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--include-actuals", action="store_true")
    parser.add_argument("--include-structural", action="store_true")
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    path = Path(__file__).resolve().parent
    output = args.output.resolve()
    output.mkdir(parents=True)
    with (output / "results.tsv").open("w", encoding="utf-8", newline="") as report:
        rows = csv.writer(report, delimiter="\t", lineterminator="\n")
        rows.writerow(("case", "expected", "actual", "answer", "verdict"))
        failures = check(graph, output, rows, path / "assignment-value-controls.lm3", CASES)
        failures += check(graph, output, rows, path / "assignment-value-method.lm3",
                          {"method": (79, 9, 38, 37, 3, -1, 2)}, entry_prefix="")
        if args.include_actuals:
            failures += check(graph, output, rows, path / "assignment-actual-shapes.lm3", ACTUALS)
            failures += check(graph, output, rows, path / "assignment-actual-method.lm3",
                              {"method_actual": (6005, 6002, 88)}, entry_prefix="")
        if args.include_structural:
            failures += check(graph, output, rows, path / "assignment-structural-actuals.lm3",
                              {"ordinary": (6002, 11, 88), "explicit": (6002, 11, 88)})
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
