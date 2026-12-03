"""Check independent Expression runs using the given Graph executable."""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import DRIVER, observe

FIELDS = ("first", "second", "calls", "effects")
CASES = {
    "adjacent": (3, 7, 1, 0),
    "comma": (3, 7, 1, 0),
    "adjacent_links": (6, 9, 1, 0),
    "sum": (10, 90, 1, 0),
    "difference": (3, 90, 1, 0),
    "negative": (1, -2, 1, 0),
    "unary_power": (-4, 90, 1, 0),
    "grouped_power": (4, 90, 1, 0),
    "shift_precedence": (1, 8, 1, 0),
    "shift_associativity": (32, 16, 1, 0),
    "bitwise_precedence": (7, 0, 1, 0),
    "bitwise_compact": (5, 5, 1, 0),
    "bitwise_prefix": (-5, 7, 1, 0),
    "atom": (1, 90, 1, 0),
    "nested": (5, 5, 0, 0),
    "plain_actual": (5, 0, 1, 0),
    "nested_actual": (5, 0, 1, 0),
    "empty": (0, 0, 0, 0),
    "raw": (1, 0, 0, 0),
    "once": (1, 90, 1, 1),
    "linked": (50, 0, 0, 0),
    "linked_actual": (50, 9, 1, 0),
    "alias": (50, 0, 0, 0),
    "returned": (50, 0, 0, 1),
    "returned_actual": (50, 9, 1, 1),
}
REFUSALS = {"cyclic": ("run-4", (0, 0, 0, 0))}
OBSERVED = re.compile(r"^Observed:\n(.*?)^end: Observed$", re.M | re.S)
INTEGER = re.compile(r"^int: (\w+) (-?\d+)$", re.M)
NODE_SPAN = re.compile(r"^ +atom .*? ## @(\d+)\+(\d+) (\d+):\d+", re.M)
TOKENS = {
    1: ("1", "+", "2", "+", "3", "-", "4"),
    2: ("-", "2", "+", "3"),
    3: ("1e-3", "0x1.8p+2"),
    4: ("`a+b`", '"a-b"'),
    5: ("a", "++", "--", "b", "c", "<<=", "d", "e", "**", "f"),
    6: ("f", "::", "int", "->", "int", "int"),
}


def check_tokens(graph, output):
    source = Path(__file__).with_name("expression-tokens.lm3")
    result = subprocess.run(
        [DRIVER, "--root", ROOT, "sandbox-build", "--cwd", output, "--",
         graph, "0", "entry", "0", "--", "p0", source, "nodes"],
        capture_output=True, encoding="utf-8", errors="replace", timeout=120,
    )
    receipt = re.search(r"^sandbox-build log:\s*(.+)$", result.stdout + result.stderr, re.M)
    log = Path(receipt[1].strip()).read_text(encoding="utf-8-sig") if receipt else result.stderr
    (output / "expression-tokens.log").write_text(log, encoding="utf-8")
    if result.returncode != 0:
        print("P0 token dump failed.")
        return 1
    source_bytes = source.read_bytes()
    actual = {line: [] for line in TOKENS}
    for start, length, line in NODE_SPAN.findall(log):
        start, length, line = int(start), int(length), int(line)
        actual[line].append(source_bytes[start:start + length].decode("utf-8"))
    failed = 0
    for line, expected in TOKENS.items():
        if tuple(actual[line]) != expected:
            failed += 1
            print(f"P0 line {line} read {actual[line]}. Expected {expected}.")
    print(f"{len(TOKENS) - failed}/{len(TOKENS)} P0 token rows passed")
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    source = Path(__file__).with_name("expression-sequences.lm3")

    cases = {name: ("ok", fields) for name, fields in CASES.items()} | REFUSALS
    failures = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="\n") as report:
        print("entry", "phase", *FIELDS, "verdict", sep="\t", file=report)
        for name, (expected_phase, expected) in cases.items():
            entry = "Trial\\" + name
            phase, _, lines, _ = observe(graph, output, source, entry, "run")
            block = OBSERVED.search("\n".join(lines))
            fields = {key: int(value) for key, value in INTEGER.findall(block[1])} if block else {}
            actual = tuple(fields.get(field) for field in FIELDS)
            passed = phase == expected_phase and actual == expected
            failures += not passed
            print(entry, phase, *actual, "PASS" if passed else "FAIL", sep="\t", file=report)
            if not passed:
                print(f"{entry} returned {phase} and {actual}. Expected {expected_phase} and {expected}.")
    print(f"{len(cases) - failures}/{len(cases)} Expression runs passed")
    return int(bool(failures + check_tokens(graph, output)))


if __name__ == "__main__":
    raise SystemExit(main())
