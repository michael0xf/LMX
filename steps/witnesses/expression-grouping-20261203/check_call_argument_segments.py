"""Check the two argument spellings in separate runs of the same input."""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).with_name("call-argument-segments.lm3").resolve(strict=True)

    failures = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="\n") as report:
        print("entry", "phase", "Observed\\value", "verdict", sep="\t", file=report)
        for entry in (r"Case\comma", r"Case\semicolon"):
            phase, _, lines, _ = observe(graph, output, source, entry, "run")
            observed = re.search(r"^Observed:\nint: value (-?\d+)\nend: Observed$", "\n".join(lines), re.M)
            value = int(observed[1]) if observed else None
            passed = phase == "ok" and value == 7
            failures += not passed
            verdict = "PASS" if passed else "FAIL"
            print(entry, phase, value, verdict, sep="\t", file=report)
            print(f"{entry} {phase} Observed\\value={value} {verdict}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
