"""Run independent Expression tests for update places and conditional branches."""

import argparse
import csv
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).resolve().parent
UPDATE_TEMPLATE = """Probe:
    int: value 0
    int: after 0
    run:
        int: x 5
        int: y 10
        Probe\\value := VALUE
        Probe\\after := x
    end: run
end: Probe
"""

UPDATES = {
    "pre_inc": ("++x", 6, 6),
    "post_inc": ("x++", 5, 6),
    "pre_dec": ("--x", 4, 4),
    "post_dec": ("x--", 5, 4),
    "pre_compact": ("++(x)", 6, 6),
    "post_sum": ("x+++y", 15, 6),
    "post_power": ("x++ ** 2", 25, 6),
    "prefix_power": ("++x ** 2", 36, 6),
    "receiver": ("`var++`(x)", 5, 6),
    "compact_group": ("(1+(2))*(3+(4))", 21, 5),
}
CHOICES = {
    "false": (8, 1, 0, 1),
    "true": (7, 1, 1, 0),
    "explicit": (8, 1, 0, 1),
    "right": (0, 0, 0, 0),
    "right_selected": (7, 0, 1, 0),
    "nested": (8, 1, 0, 1),
    "precedence": (0, 0, 0, 0),
    "retained_address": (19, 0, 0, 0),
}
SNAPSHOT = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)


def cases():
    for name, (expression, value, after) in UPDATES.items():
        yield name, UPDATE_TEMPLATE.replace("VALUE", expression), "Probe\\run", "Probe", {"value": value, "after": after}

    source = (HERE / "conditional-branches.lm3").read_text(encoding="utf-8")
    for name, (value, condition, left, right) in CHOICES.items():
        expected = dict(value=value, condition=condition, left=left, right=right)
        yield f"ternary_{name}", source, f"Trial\\{name}", "Observed", expected

    source = (HERE / "expression-index-update.lm3").read_text(encoding="utf-8")
    yield "update_index", source, "Probe\\run", "Probe", dict(value=20, after=21, calls=1)

    definition = "fn: `var++` (int: x) int\n    return: x + 100\nend: `var++`\n\n"
    for name, expression in (("selected_operator", "x++"), ("selected_receiver", "`var++`(x)")):
        source = definition + UPDATE_TEMPLATE.replace("VALUE", expression)
        yield name, source, "Probe\\run", "Probe", dict(value=105, after=5)

    source = (HERE / "expression-operator-methods.lm3").read_text(encoding="utf-8")
    yield "callable_methods", source, "", "Observed", dict(false_value=8, true_value=7, condition=1, left=1, right=1,
                                                          previous=5, updated=7, final_value=6)


def read_fields(graph, structure):
    fields = re.search(rf"^ *{structure}:\n((?: *int: \w+ -?\d+\n)+)", graph, re.M)
    if fields is None:
        return {}
    return {key: int(value) for key, value in re.findall(r"int: (\w+) (-?\d+)", fields[1])}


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
        rows.writerow(("case", "entry", "expected", "actual", "answer", "verdict"))
        for name, source, entry, structure, expected in cases():
            path = output / f"{name}.lm3"
            path.write_text(source, encoding="utf-8", newline="\n")
            command = [graph, "0", "entry", "0", "--", "run", path, "1"]
            if entry:
                command.append(entry)
            run = subprocess.run(command, cwd=output, capture_output=True, text=True, encoding="utf-8", timeout=25)
            log = run.stdout + run.stderr
            (output / f"{name}.log").write_text(log, encoding="utf-8", newline="\n")
            match = SNAPSHOT.search(log)
            after = match[1] if match else ""
            fields = read_fields(after, structure)
            actual = {key: fields.get(key) for key in expected}
            if name == "ternary_retained_address":
                actual["marker"] = read_fields(after, "Object").get("marker")
                expected["marker"] = 19
            answer = re.search(r"^graph: (?:run|build) answered \d+", log, re.M)
            passed = run.returncode == 0 and actual == expected
            failures += not passed
            rows.writerow((name, entry, expected, actual, answer[0] if answer else run.returncode, "PASS" if passed else "FAIL"))
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
