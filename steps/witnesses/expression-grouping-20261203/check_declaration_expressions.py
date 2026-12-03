import argparse
import csv
from pathlib import Path
import re
import subprocess


SOURCE = Path(__file__).with_name("expression-declarations.lm3")
CASES = {
    "int_call": ("ok", (17, 0, 0)),
    "int_call_operand": ("ok", (18, 0, 0)),
    "int_call_uninitialized": ("run-5", (0, 0, 0)),
    "int_call_literal": ("ok", (18, 0, 0)),
    "reached_declaration": ("ok", (6, 5, 1)),
    "embedded_declaration": ("ok", (6, 0, 1)),
    "skipped_declaration": ("ok", (1, 0, 0)),
    "literal_declaration": ("ok", (6, 5, 0)),
    "literal_unparenthesized": ("ok", (6, 5, 0)),
    "literal_direct": ("ok", (5, 5, 0)),
    "shadowing": ("ok", (6, 17, 6)),
    "duplicate_later": ("run-2", (0, 0, 0)),
    "duplicate_earlier": ("run-2", (0, 0, 0)),
    "repeated": ("ok", (10, 5, 2)),
    "declaration_actual": ("run-4", (0, 0, 0)),
}


def main():
    parser = argparse.ArgumentParser(description="Check declaration values, visibility and effects")
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    failures = 0
    with (output / "results.tsv").open("w", newline="", encoding="utf-8") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(("case", "source", "entry", "expected_answer", "answer", "expected", "actual", "verdict"))
        for name, (expected_answer, expected) in CASES.items():
            entry = f"Trial\\{name}"
            command = [graph, "0", "entry", "0", "--", "run", SOURCE, "1", entry]
            run = subprocess.run(command, cwd=output, capture_output=True, text=True, encoding="utf-8", timeout=20)
            log = run.stdout + run.stderr
            (output / f"{name}.log").write_text(log, encoding="utf-8", newline="\n")
            snapshot = re.search(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", log, re.M | re.S)
            observed = re.search(r"^ *Observed:\n((?: +int: \w+ -?\d+\n)+)", snapshot[1], re.M) if snapshot else None
            actual = tuple(map(int, re.findall(r"int: \w+ (-?\d+)", observed[1]))) if observed else None
            error = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
            answer = "ok" if run.returncode == 0 else f"{error[1]}-{error[2]}" if error else f"exit-{run.returncode}"
            passed = answer == expected_answer and actual == expected
            failures += not passed
            rows.writerow((name, SOURCE.stem, entry, expected_answer, answer, expected, actual, "PASS" if passed else "FAIL"))
    print(f"{len(CASES) - failures}/{len(CASES)} matched")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
