"""Check that admission uses the graph reached by each selected call."""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("graph", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
source = ROOT / "build2/sol-scope-inert-sonnet/review/control_repaired_model.lm3"
args.output.mkdir()
checks = [
    ("", "check", "ok", "char: missing"),
    (r"Case\keep", "run", "ok", "int: seen 42"),
    (r"Case\select", "run", "run-4", "int: seen 0"),
    (r"Case\repair", "run", "ok", "int: seen 7"),
    (r"Case\keep", "native", "ok", ""),
    (r"Case\select", "native", "emit-4", ""),
    (r"Case\repair", "native", "ok", ""),
    (r"Case\keep", "forced", "ok", ""),
    (r"Case\select", "forced", "emit-4", ""),
    (r"Case\repair", "forced", "ok", ""),
]
failures = 0
with (args.output / "results.tsv").open("x", encoding="utf-8", newline="\n") as report:
    print("entry", "op", "expected", "actual", "checked field", "L1", "verdict", sep="\t", file=report)
    for entry, op, expected, value in checks:
        phase, _, lines, emitted = observe(args.graph, args.output, source, entry, op)
        expected_output = op in ("native", "forced") and expected == "ok"
        has_field = not value or value in lines
        if entry == r"Case\repair" and op == "run":
            has_field = has_field and "char: missing" not in lines
        ok = phase == expected and has_field and emitted == expected_output
        failures += not ok
        result = (entry, op, expected, phase, value if has_field else "missing", emitted, "PASS" if ok else "FAIL")
        print(*result, sep="\t", file=report)
        print(*result, sep="\t")
sys.exit(bool(failures))
