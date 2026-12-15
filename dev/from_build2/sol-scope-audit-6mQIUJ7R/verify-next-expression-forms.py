"""Independent Graph cases for the next Expression slice."""
from pathlib import Path
import argparse
import csv
import re
import subprocess

JOB = Path(__file__).resolve().parent
SOURCE = """Probe:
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
BASIC = {
    "pre_inc": ("++x", 6, 6),
    "post_inc": ("x++", 5, 6),
    "pre_dec": ("--x", 4, 4),
    "post_dec": ("x--", 5, 4),
    "pre_compact": ("++(x)", 6, 6),
    "post_sum": ("x+++y", 15, 6),
    "post_power": ("x++ ** 2", 25, 6),
    "prefix_power": ("++x ** 2", 36, 6),
    "receiver": ("\x60var++\x60(x)", 5, 6),
    "compact_group": ("(1+(2))*(3+(4))", 21, 5),
}
COND = {
    "false": (8, 1, 0, 1),
    "true": (7, 1, 1, 0),
    "explicit": (8, 1, 0, 1),
    "right": (0, 0, 0, 0),
    "right_selected": (7, 0, 1, 0),
    "nested": (8, 1, 0, 1),
    "precedence": (0, 0, 0, 0),
    "retained_address": (19, 0, 0, 0),
}
OBSERVED = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)


def cases():
    for name, (expression, value, after) in BASIC.items():
        yield name, SOURCE.replace("VALUE", expression), "Probe\\run", "Probe", {"value": value, "after": after}
    for name, (value, cond, left, right) in COND.items():
        yield "ternary_" + name, (JOB / "conditional-runtime.lm3").read_text(encoding="utf-8"), "Trial\\" + name, "Observed", {
            "value": value, "condition": cond, "left": left, "right": right}
    fixture = (JOB / "update-index-controls-base/update.lm3").read_text(encoding="utf-8")
    yield "update_index", fixture, "Probe\\run", "Probe", {"value": 20, "after": 21, "calls": 1}
    prefix = "fn: \x60var++\x60 (int: x) int\n    return: x + 100\nend: \x60var++\x60\n\n"
    for name, expression in (("selected_operator", "x++"), ("selected_receiver", "\x60var++\x60(x)")):
        yield name, prefix + SOURCE.replace("VALUE", expression), "Probe\\run", "Probe", {"value": 105, "after": 5}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("graph", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    args.output.mkdir()
    failures = 0
    with (args.output / "results.tsv").open("w", encoding="utf-8", newline="") as report:
        rows = csv.writer(report, delimiter="\t", lineterminator="\n")
        rows.writerow(("case", "entry", "expected", "actual", "answer", "verdict"))
        for name, source, entry, section, expected in cases():
            case = args.output / (name + ".lm3")
            case.write_text(source, encoding="utf-8", newline="\n")
            result = subprocess.run([args.graph, "0", "entry", "0", "--", "run", case, "1", entry],
                                    cwd=args.output, capture_output=True, text=True, encoding="utf-8", timeout=25)
            log = result.stdout + result.stderr
            (args.output / (name + ".log")).write_text(log, encoding="utf-8", newline="\n")
            snapshot = OBSERVED.search(log)
            after = snapshot[1] if snapshot else ""
            observed = re.search(rf"^{section}:\n((?: *int: \w+ -?\d+\n)+)", after, re.M)
            fields = {key: int(number) for key, number in re.findall(r"int: (\w+) (-?\d+)", observed[1])} if observed else {}
            actual = {key: fields.get(key) for key in expected}
            if name == "ternary_retained_address":
                marker = re.search(r"^Object:\n +int: marker (-?\d+)$", after, re.M)
                actual["marker"] = int(marker[1]) if marker else None
                expected["marker"] = 19
            answer = re.search(r"^graph: (?:run|build) answered \d+", log, re.M)
            passed = result.returncode == 0 and actual == expected
            failures += not passed
            rows.writerow((name, entry, expected, actual, answer[0] if answer else result.returncode, "PASS" if passed else "FAIL"))
            print(name, "PASS" if passed else "FAIL", actual, answer[0] if answer else result.returncode)
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())

