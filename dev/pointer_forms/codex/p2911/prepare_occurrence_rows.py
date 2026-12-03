"""Prepare three-mode Graph rows for computed occurrence selectors or calls through Relay.

    python -I -B prepare_occurrence_rows.py GRAPH NEW_DIRECTORY
    python -I -B prepare_occurrence_rows.py --chain GRAPH NEW_DIRECTORY

The graph from check supplies the initial storage. Each expected run changes only
the explicitly listed slots. Run the emitted selected.tsv with rows_set.py.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_scope import observe


CASES = [
    ("read_at", 22, 0),
    ("write_at", 33, 0),
    ("choose_body", 22, 0),
    ("effect_once", 122, 0),
    ("nested_index", 22, 0),
    ("skipped", 0, 0),
    ("outside", 0, 3),
    ("wrong_type", 0, 4),
]

CHAIN_CASES = [("good", 7, 0), ("keep", 42, 0), ("replace_field", 1, 0), ("replace_method", 7, 0)]


def expected_write(graph, declaration, result):
    changed, n = re.subn(r"^    " + re.escape(declaration) + "$", "    " + result, graph, flags=re.M)
    if n != 1:
        raise ValueError(f"Expected exactly one {declaration!r}, got {n}")
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--chain", action="store_true", help="prepare executable calls through Relay")
    args = parser.parse_args()
    if args.chain:
        source = Path(__file__).with_name("selected_call_chain.lm3")
        cases, owner, prefix = CHAIN_CASES, "Use", "chain_"
    else:
        source = Path(__file__).with_name("occurrence_expr.lm3")
        cases, owner, prefix = CASES, "Case", "occurrence_"
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    fixtures = out / "fixtures"
    fixtures.mkdir()
    phase, _, _, _ = observe(args.graph.resolve(strict=True), out, source, "", "check")
    log = (out / (source.stem + "-check.log")).read_text(encoding="utf-8")
    before = re.search(r"^GRAPH-BEFORE-BEGIN\n(.*?)^GRAPH-BEFORE-END$", log, re.MULTILINE | re.DOTALL)
    if phase != "ok" or before is None:
        raise ValueError(f"Cannot build fixture: {phase}")
    with (out / "selected.tsv").open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(["name", "kind", "source", "pin", "entry"])
        for entry, seen, answer in cases:
            expected = expected_write(before[1], "int: seen 0", f"int: seen {seen}")
            if entry == "effect_once":
                expected = expected_write(expected, "int: calls 0", "int: calls 1")
            if entry == "write_at":
                expected = expected_write(expected, "int: x 22", "int: x 33")
            if entry == "replace_field":
                expected = expected_write(expected, "int: v 2", "int: w 9")
            name = prefix + entry
            (fixtures / (name + ".lm3")).write_bytes(source.read_bytes())
            (fixtures / (name + ".expected")).write_text(expected, encoding="utf-8", newline="\n")
            pin = f"1 1 {answer}" if answer else "0 1 0"
            rows.writerow([name, "graph", f"tests/graph/{name}.lm3", pin, owner + chr(92) + entry])


if __name__ == "__main__":
    main()
