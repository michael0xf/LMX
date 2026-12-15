"""Check that an address remains an expression under parentheses."""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe


def fields_in(block, lines):
    start = lines.index(block + ":")
    end = lines.index("end: " + block, start)
    return lines[start + 1 : end]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = Path(__file__).with_name("address-operand-groups.lm3").resolve(strict=True)
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    cases = (
        ("plain", 117, 1, 117),
        ("grouped", 117, 1, 117),
        ("nested", 117, 1, 117),
        ("address_path", 17, 0, 17),
        ("address_base", 31, 0, 17),
        ("address_index", 31, 0, 17),
    )
    failures = 0
    with (output / "results.tsv").open("x", encoding="utf-8", newline="\n") as stream:
        print("entry", "phase", "seen", "entered", "called", "chosen score", "verdict", sep="\t", file=stream)
        for entry, seen, entered, score in cases:
            phase, _, lines, _ = observe(graph, output, source, f"Case\\{entry}", "run")
            observed = fields_in("Observed", lines) if "Observed:" in lines else []
            chosen = fields_in("chosen", lines) if "chosen:" in lines else []
            actual = tuple(next((line for line in observed if line.startswith(f"int: {key} ")), "")
                           for key in ("seen", "entered", "called"))
            actual_score = next((line for line in chosen if line.startswith("int: score ")), "")
            expected = (f"int: seen {seen}", f"int: entered {entered}", "int: called 0")
            passed = phase == "ok" and actual == expected and actual_score == f"int: score {score}"
            failures += not passed
            print(entry, phase, *actual, actual_score, "PASS" if passed else "FAIL", sep="\t", file=stream)
    print(f"{len(cases) - failures}/{len(cases)} address operands passed")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
