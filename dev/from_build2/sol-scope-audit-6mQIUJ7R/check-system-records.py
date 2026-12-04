import argparse
import csv
import importlib.util
import sys
from pathlib import Path


job = Path(__file__).resolve().parent
root = job.parents[1]
spec = importlib.util.spec_from_file_location("check_scope", root / "dev/pointer_forms/codex/p2911/check_scope.py")
scope = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scope)
source = job / "sys-check-records.lm3"
controls = [
    ("address", 0, 99, 99, 0),
    ("direct", 0, 99, 99, 0),
    ("stored", 0, 99, 99, 0),
    ("produced", 0, 99, 99, 1),
    ("missing_statement", 1, 5, 99, 0),
    ("missing_initializer", 1, 5, 99, 0),
    ("missing_rhs", 1, 5, 99, 0),
    ("own", 1, 5, 99, 0),
    ("repeated", 1, 2, 2, 0),
]


def main():
    parser = argparse.ArgumentParser(description="Verify structured returns from the ordinary sys check call.")
    parser.add_argument("graph", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    folder = args.folder.resolve()
    folder.mkdir()
    fixtures = folder / "modes"
    fixtures.mkdir()
    failed = 0
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as output, \
            (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="") as mode_list:
        rows = csv.writer(output, delimiter="\t", lineterminator="\n")
        modes = csv.writer(mode_list, delimiter="\t", lineterminator="\n")
        rows.writerow(["entry", "phase", "expected", "actual", "verdict"])
        modes.writerow(["name", "kind", "source", "pin", "entry"])
        for part, *values in controls:
            entry = f"Trial\\{part}"
            expected = [f"int: {name} {value}" for name, value in zip(
                ["issue_count", "issue_code", "issue_fields", "actuals", "called"], [*values, 0], strict=True)]
            phase, diagnostic, lines, _ = scope.observe(graph, folder, source, entry, "run")
            candidates = [value.rsplit(" ", 1)[0] + " " for value in expected]
            if part == "repeated":
                candidates.append("@: saved ")
                expected.append("@: saved ((2 duplicate))")
            actual = [line for line in lines if line.startswith(tuple(candidates))]
            passed = phase == "ok" and not diagnostic and sorted(actual) == sorted(expected)
            verdict = "PASS" if passed else "DIFF"
            rows.writerow([entry, phase, " | ".join(expected), " | ".join(actual), verdict])
            print(entry, phase, verdict, " | ".join(actual), flush=True)
            failed += not passed
            if passed:
                (fixtures / f"{part}.lm3").write_bytes(source.read_bytes())
                log_name = f"{source.stem}-Trial-{part}-run.log"
                log = (folder / log_name).read_text(encoding="utf-8")
                snapshot = scope.AFTER.search(log)[1]
                (fixtures / f"{part}.expected").write_text(snapshot, encoding="utf-8", newline="\n")
                modes.writerow([part, "graph", f"tests/graph/{part}.lm3", "0 1 0", entry])
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
