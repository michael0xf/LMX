"""Exercise a selected call in a field index and after a pointer assignment.

    python -I -B check_call_sources.py GRAPH NEW_DIRECTORY
    python -I -B check_call_sources.py --chain GRAPH NEW_DIRECTORY
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_scope import observe


def cases(inputs):
    source = Path(__file__).with_name("selected_index_call.lm3")
    for method, value in (("direct", None), ("good", 22), ("plain", 22)):
        yield "index-" + method, source, "Use\\" + method, value, "int: seen {}"

    base = Path(__file__).with_name("selected_rebind.lm2")
    declarations, sep, body = base.read_text(encoding="utf-8").partition("D := Bad\n")
    if not sep or body != "Observed\\seen := D\\Run()\nreturn\n":
        raise ValueError(f"Cannot derive the call variants from {base}")
    for variant, assigns, call, value in (
        ("bad", "D := Bad", r"D\Run()", None),
        ("bad-named", "D := Bad", r"D\Run(v := 5)", None),
        ("good", "D := Good", r"D\Run()", 7),
        ("replaced", "D := Bad\nD := Good", r"D\Run()", 7),
        ("stored", "@: Shelf (stored: Bad\\Run())", r"Good\Run()", 7),
    ):
        for place in ("field", "local"):
            name = variant + "-" + place
            if name == "bad-field":
                source = base
            else:
                source = inputs / (name + ".lm2")
                code = [assigns, r"Observed\seen := " + call]
                if place == "local":
                    code = ["int: a 0", assigns, "a := " + call, r"Observed\seen := a"]
                source.write_text(declarations + "\n".join([*code, "return", ""]), encoding="utf-8", newline="\n")
            yield name, source, "", value, "@: Observed ((int seen {}))"


def chain_cases():
    source = Path(__file__).with_name("selected_call_chain.lm3")
    for method, value in (("bad", None), ("good", 7), ("keep", 42),
                          ("replace_field", 1), ("replace_method", 7)):
        yield method, source, "Use\\" + method, value, "int: seen {}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--chain", action="store_true", help="test calls through Relay, including graph writes before the call")
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    directory = args.output.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    if args.chain:
        selected = chain_cases()
    else:
        inputs = directory / "inputs"
        inputs.mkdir()
        selected = cases(inputs)
    passed = total = 0
    with (directory / "results.tsv").open("w", encoding="utf-8", newline="") as output:
        rows = csv.writer(output, delimiter="\t", lineterminator="\n")
        rows.writerow(["case", "entry", "operation", "source_sha256", "expected_phase", "actual_phase",
                       "duplicate", "expected_field", "field_observed", "has_L1", "verdict"])
        for name, source, entry, value, field in selected:
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            logs = directory / name
            logs.mkdir()
            for operation in ("check", "run", "native", "forced"):
                phase, names, lines, has_l1 = observe(graph, logs, source, entry, operation)
                expected = "ok"
                if value is None and operation != "check":
                    expected = "run-2" if operation == "run" else "emit-2"
                expected_field = ""
                if operation in ("check", "run"):
                    expected_field = field.format(value if operation == "run" and value is not None else 0)
                observed = expected_field in lines if expected_field else False
                emits = value is not None and operation in ("native", "forced")
                ok = (phase == expected and names == ([] if expected == "ok" else ["v"])
                      and has_l1 == emits and (not expected_field or observed))
                rows.writerow([name, entry, operation, digest, expected, phase, ",".join(names),
                               expected_field, int(observed), int(has_l1), "PASS" if ok else "DIFF"])
                passed += int(ok)
                total += 1
    print(f"{passed}/{total} passed; Graph SHA-256 {hashlib.sha256(graph.read_bytes()).hexdigest()}")
    return int(passed != total)


if __name__ == "__main__":
    raise SystemExit(main())
