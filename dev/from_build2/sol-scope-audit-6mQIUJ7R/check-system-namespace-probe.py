import csv
import importlib.util
import sys
from pathlib import Path


job = Path(__file__).resolve().parent
root = job.parents[1]
spec = importlib.util.spec_from_file_location("check_scope", root / "dev/pointer_forms/codex/p2911/check_scope.py")
scope = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scope)
cases = job.parent / "sol-sys-lexical-sonnet"
graph = Path(sys.argv[1]).resolve(strict=True)
folder = Path(sys.argv[2]).resolve()
folder.mkdir()
controls = [
    ("sys-controls", r"Trial\by_expression", "system_by_expression 0"),
    ("sys-controls", r"Trial\by_pointer", "system_by_pointer 0"),
    ("sys-controls", r"Trial\bad", "system_bad 5"),
    ("sys-controls", r"Trial\local_variable", "before_local 0; after_local 5"),
    ("sys-controls", r"Own\run", "own_structure 77"),
    ("sys-controls", r"Trial\through_method", "own_through_method 77"),
    ("sys-controls", r"Trial\sibling", "sibling 0"),
    ("sys-root-shadow", r"Trial\run", "root_shadow 33"),
]
failed = 0
with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as output:
    rows = csv.writer(output, delimiter="\t", lineterminator="\n")
    rows.writerow(["file", "entry", "phase", "expected", "actual", "verdict"])
    for name, entry, markers in controls:
        expected = ["int: " + line for line in markers.split("; ")]
        if name == "sys-controls":
            expected.append("int: called 0")
        phase, _, lines, _ = scope.observe(graph, folder, cases / (name + ".lm3"), entry, "run")
        actual = [line for line in lines if any(line.startswith(value.rsplit(" ", 1)[0] + " ") for value in expected)]
        passed = phase == "ok" and sorted(actual) == sorted(expected)
        verdict = "PASS" if passed else "DIFF"
        rows.writerow([name, entry, phase, "; ".join(expected), "; ".join(actual), verdict])
        output.flush()
        print(entry, phase, verdict, "; ".join(actual), flush=True)
        failed += not passed
sys.exit(bool(failed))
