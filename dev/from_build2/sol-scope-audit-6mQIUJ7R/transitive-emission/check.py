import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "dev/pointer_forms/codex/p2911"))
from check_scope import observe
from check_emitted_methods import installed_methods

parser = argparse.ArgumentParser()
parser.add_argument("graph", type=Path)
parser.add_argument("report", type=Path)
args = parser.parse_args()
source = Path(__file__).with_name("transitive.lm3")
args.report.mkdir()
failures = 0
for name, value, methods in [("keep", 42, []), ("take", 7, ["leaf", "relay"])]:
    for operation in ("run", "native", "forced"):
        phase, _, lines, emitted = observe(args.graph, args.report, source, f"Case\\{name}", operation)
        observed = next((line for line in lines if line.startswith("int: seen ")), "")
        installed = []
        if emitted:
            content = (args.report / f"transitive-Case-{name}-{operation}.lm1").read_text(encoding="utf-8")
            installed = installed_methods(content, ["leaf", "relay", "unused"])
        if operation == "run":
            passed = phase == "ok" and not emitted and observed == f"int: seen {value}"
        else:
            passed = phase == "ok" and emitted and installed == (methods if operation == "native" else [])
        failures += not passed
        print(f"{name} {operation} {phase} {observed} {installed} {('PASS' if passed else 'DIFF')}")
sys.exit(bool(failures))
