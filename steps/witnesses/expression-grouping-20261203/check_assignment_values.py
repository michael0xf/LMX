"""Check the value, written place and effects of assignments in expressions."""

import argparse
import csv
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).resolve().parent
SNAPSHOT = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)
OBSERVED = re.compile(r"^ *Observed:\n((?: +int: \w+ -?\d+\n)+)", re.M)
ANSWER = re.compile(r"^graph: (run|build) answered (\d+)$", re.M)


def cases():
    groups = {
        "assignment-value-controls": {
            "one": (7, 7, 0, 0),
            "chained": (7, 707, 0, 0),
            "two_writes": (79, 9, 0, 0),
            "field": (38, 37, 0, 0),
            "index": (9, 8, 1, 0),
            "pointer": (9, 8, 0, 0),
            "skipped": (1, 5, 0, 0),
            "looping": (0, -1, 3, 2),
        },
        "assignment-actual-shapes": {
            "adjacent": (6005, 88, 0),
            "enclosed": (6002, 88, 0),
            "compose": (50005, 88, 0),
            "demanded": (8007, 88, 1),
            "skipped_actual": (1100, 88, 0),
        },
        "assignment-actual-order": {
            "later_actual": (3005, 88),
            "later_write": (3002, 88),
            "required_write": (4003, 88),
            "compound_default": (103102, 88),
            "compound_prior": (7006, 88),
            "named_in_place": (56, 88),
            "uninitialized_formal": (6005, 88),
        },
        "assignment-actual-default": {
            "computed": (104103, 1, 100, 88),
        },
        "assignment-actual-unary-place": {
            "index_update": (20001, 21, 88),
            "index_read": (20001, 20, 88),
            "negation": (-2997, 0, 88),
            "postfix": (100101, 0, 88),
            "prefix": (101101, 0, 88),
        },
        "assignment-actual-effects": {
            "inc_with_other": (101101, 88, 0),
            "compound_all_pure": (103007102, 88, 0),
            "compound_beside_effect": (103001102, 88, 1),
            "plain_beside_effect": (90001, 89, 1),
            "prefix_beside_effect": (101001101, 88, 1),
            "postfix_beside_effect": (100001101, 88, 1),
            "nested_selection": (103001112, 88, 1),
        },
        "assignment-structural-actuals": {
            "ordinary": (6002, 11, 88),
            "explicit": (6002, 11, 88),
        },
        "assignment-required-effects": {
            "and_reached": (1003, 88, 0, 1),
            "grouped_deep": (9004, 88, 0, 1),
        },
    }
    refusals = {
        "assignment-actual-order": {
            "required_skipped": (0, 0),
            "named_out_of_place": (0, 0),
        },
        "assignment-required-effects": {
            "effect_then_skipped": (0, 0, 1, 0),
            "other_name": (0, 0, 0, 0),
            "inner_call": (0, 0, 0, 0),
            "index_free": (0, 0, 0, 0),
        },
    }
    for source, entries in groups.items():
        for name, values in entries.items():
            yield name, source, f"Trial\\{name}", "ok", values
        for name, values in refusals.get(source, {}).items():
            yield name, source, f"Trial\\{name}", "run-5", values

    yield "method_value", "assignment-value-method", "", "ok", (79, 9, 38, 37, 3, -1, 2)
    yield "method_actual", "assignment-actual-method", "", "ok", (6005, 6002, 88)
    yield "method_required", "assignment-required-method", "", "ok", (4003, 88, 1)


def run_case(graph, output, name, source, entry):
    command = [graph, "0", "entry", "0", "--", "run", HERE / f"{source}.lm3", "1"]
    if entry:
        command.append(entry)
    run = subprocess.run(command, cwd=output, capture_output=True, text=True, encoding="utf-8", timeout=25)
    log = run.stdout + run.stderr
    (output / f"{name}.log").write_text(log, encoding="utf-8", newline="\n")
    snapshot = SNAPSHOT.search(log)
    fields = OBSERVED.search(snapshot[1]) if snapshot else None
    actual = tuple(map(int, re.findall(r"int: \w+ (-?\d+)", fields[1]))) if fields else None
    error = ANSWER.search(log)
    if error:
        answer = f"{error[1]}-{error[2]}" if run.returncode else f"unexpected-{error[1]}-{error[2]}"
    else:
        answer = f"exit-{run.returncode}" if run.returncode else "ok"
    return answer, actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True)
    failures = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="") as report:
        rows = csv.writer(report, delimiter="\t", lineterminator="\n")
        rows.writerow(("case", "source", "entry", "expected_answer", "answer", "expected", "actual", "verdict"))
        for name, source, entry, expected_answer, expected in cases():
            answer, actual = run_case(graph, output, name, source, entry)
            passed = answer == expected_answer and actual == expected
            failures += not passed
            rows.writerow((name, source, entry, expected_answer, answer, expected, actual, "PASS" if passed else "FAIL"))
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
