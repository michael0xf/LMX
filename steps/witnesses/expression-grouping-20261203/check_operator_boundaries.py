"""Run from the LMX build checkout with GRAPH and a new output directory."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "dev/pointer_forms/codex/p2911"))
from check_scope import observe

FIELDS = ("entered", "operatorCalls", "leftSeen", "rightSeen")
# A rejected expression must leave both methods uncalled.
CASES = {
    "single": ("ok", (1, 1, 13, 0)),
    "single_spaced_group": ("ok", (1, 1, 13, 0)),
    "comma": ("ok", (1, 1, 3, 10)),
    "adjacent": ("ok", (1, 1, 3, 10)),
    "connected": ("ok", (1, 1, 4, 0)),
    "missing_left": ("rejected", (0, 0, 0, 0)),
    "missing_left_two": ("rejected", (0, 0, 0, 0)),
    "missing_right": ("rejected", (0, 0, 0, 0)),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).resolve().with_name("operator-boundaries.lm3")
    failed = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="\n") as report:
        print("entry", "phase", *FIELDS, "verdict", sep="\t", file=report)
        for name, expected in CASES.items():
            entry = "Case\\" + name
            phase, _, lines, _ = observe(graph, output, source, entry, "run")
            seen = {}
            for line in lines:
                if line == "end: Observed":
                    break
                parts = line.split()
                if len(parts) == 3 and parts[0] == "int:" and parts[1] in FIELDS:
                    seen[parts[1]] = int(parts[2])
            actual = tuple(seen.get(field) for field in FIELDS)
            outcome = "rejected" if phase.startswith("run-") else phase
            passed = (outcome, actual) == expected
            print(entry, phase, *actual, "PASS" if passed else "FAIL", sep="\t", file=report)
            if not passed:
                failed += 1
                print(f"{entry} produced {(phase, actual)}, expected {expected}")
    print(f"{len(CASES) - failed}/{len(CASES)} operator boundary cases passed")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
