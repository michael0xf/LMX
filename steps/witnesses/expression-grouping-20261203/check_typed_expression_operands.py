import argparse
import csv
from pathlib import Path
import re
import subprocess


WITNESSES = Path(__file__).resolve().parent
OPERAND_SOURCE = WITNESSES / "numeric-operand-shapes.lm3"
POINTER_SOURCE = WITNESSES / "numeric-pointer-contract.lm3"
NATIVE_CASES = {
    "numeric-name-native-controls": {"incremented": 4, "sum": 6, "from_right": 4, "folded": 5},
    "numeric-update-native-controls": {
        "prior_unsigned": 3,
        "next_unsigned": 5,
        "prior_size": 3000000000,
        "next_size": 2999999998,
        "wide_sum": 3000000000,
    },
}
OPERAND_VALUES = {
    "grouped_literal": (4, 0, 0),
    "grouped_name": (4, 0, 0),
    "suffix": (4, 0, 0),
    "path_value": (4, 0, 0),
    "index_value": (4, 0, 0),
    "dereferenced": (4, 0, 0),
    "call_value": (4, 0, 1),
    "comparison": (0, 1, 0),
    "truth": (0, 1, 0),
}
POINTER_CASES = {
    "pointer_field": ("run-1", 0),
    "explicit_pointer_field": ("ok", 4),
    "structure_index": ("run-1", 0),
    "short_deref": ("ok", 4),
}


def observed_values(log):
    after = re.search(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", log, re.M | re.S)
    if not after:
        return {}
    observed = re.search(r"^([ \t]*)Observed:\n(.*?)^\1end: Observed$", after[1], re.M | re.S)
    if not observed:
        return {}
    fields = re.findall(r"^ +(?:unsigned|size_t|int): (\w+) (-?\d+)U?$", observed[2], re.M)
    return {name: int(value) for name, value in fields}


def check(graph, output, name, source, expected, entry=None, expected_answer="ok"):
    command = [graph, "0", "entry", "0", "--", "run", source, "1"]
    if entry:
        command.append(entry)
    result = subprocess.run(command, cwd=output, capture_output=True, text=True, encoding="utf-8", timeout=20)
    log = result.stdout + result.stderr
    (output / f"{name}.log").write_text(log, encoding="utf-8", newline="\n")
    actual = observed_values(log)
    error = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
    answer = "ok"
    if result.returncode:
        answer = f"{error[1]}-{error[2]}" if error else f"exit-{result.returncode}"
    passed = answer == expected_answer and actual == expected
    return (name, source.stem, entry or "", expected_answer, answer, expected, actual, "PASS" if passed else "FAIL")


def main():
    parser = argparse.ArgumentParser(description="Check typed numeric operands, values and effects")
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    rows = [
        check(graph, output, name, WITNESSES / f"{name}.lm3", expected)
        for name, expected in NATIVE_CASES.items()
    ]
    for name, values in OPERAND_VALUES.items():
        expected = dict(zip(("value", "truth_value", "calls"), values))
        rows.append(check(graph, output, name, OPERAND_SOURCE, expected, f"Trial\\{name}"))
    for name, (answer, value) in POINTER_CASES.items():
        rows.append(check(graph, output, name, POINTER_SOURCE, {"value": value}, f"Trial\\{name}", answer))
    with (output / "results.tsv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(("case", "source", "entry", "expected_answer", "answer", "expected", "actual", "verdict"))
        writer.writerows(rows)
    failures = sum(row[-1] == "FAIL" for row in rows)
    print(f"{len(rows) - failures}/{len(rows)} matched")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
