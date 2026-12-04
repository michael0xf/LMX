"""Check language-level sys check and write fixtures for the three execution modes.

    python -I -B check_system_check.py GRAPH NEW_OUTPUT_DIR
"""
import argparse
import csv
import importlib.util
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("check_scope", HERE / "check_scope.py")
SCOPE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SCOPE)


def controls():
    records = "sys-check-records"
    yield records, "", ("int: duplicate 1", "int: duplicate 2", "int: called 0")
    for entry in ("address", "direct", "stored", "produced"):
        actuals = int(entry == "produced")
        yield records, f"Trial\\{entry}", (
            "int: issue_count 0", "int: issue_code 99", f"int: actuals {actuals}", "int: called 0")
    for entry in ("missing_statement", "missing_initializer", "missing_rhs", "own"):
        yield records, f"Trial\\{entry}", ("int: issue_count 1", "int: issue_code 5", "int: called 0")
    yield records, r"Trial\repeated", (
        "int: issue_count 1", "int: issue_code 2", "int: issue_fields 2", "int: called 0", "@: saved ((2 duplicate))")
    yield "sys-namespace-key", r"Trial\run", ("int: user 31", "int: issues 0", "int: called 0")
    shadows = "sys-lexical-shadow"
    yield shadows, r"Trial\local_variable", ("int: before 0", "int: after 5", "int: called 0")
    yield shadows, r"Own\run", ("int: local_structure 77", "int: called 0")
    yield shadows, r"Trial\through_method", ("int: enclosing_structure 77", "int: called 0")
    yield shadows, r"Trial\sibling", ("int: sibling 0", "int: called 0")
    yield "sys-root-shadow", r"Trial\run", ("int: root_shadow 33",)
    for entry in ("named", "structural"):
        yield "structure-result-composition", f"Trial\\{entry}", ("int: count 1", "int: called 1")
    admission = "sys-check-admission"
    reports = {
        "unknown_head": "((3 missing))",
        "wrapped_head": "((3 missing))",
        "wrong_type": "((4 need))",
        "ambiguous": "((3 choose))",
        "method": "((3 missing))",
        "known_prefix": "((4 pair))",
    }
    for entry, report in reports.items():
        yield admission, f"Trial\\{entry}", (f"@: issues {report}", "int: effects 0")
    for entry in ("written", "computed", "int_variant", "address_variant", "shadow"):
        yield admission, f"Trial\\{entry}", ("@: issues ()", "int: effects 0", "int: written 99")
    caller = "sys-check-caller-binding"
    yield caller, r"Caller\check", ("int: diagnostics 0", "int: effects 0")
    yield caller, r"Caller\run", ("int: diagnostics 99", "int: effects 1")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    output = args.output.resolve()
    fixtures = output / "modes"
    output.mkdir(parents=True)
    fixtures.mkdir()
    total = failures = 0
    with (output / "results.tsv").open("w", encoding="utf-8", newline="") as report, \
            (fixtures / "rows.tsv").open("w", encoding="utf-8", newline="") as rows_file:
        results = csv.writer(report, delimiter="\t", lineterminator="\n")
        modes = csv.writer(rows_file, delimiter="\t", lineterminator="\n")
        results.writerow(["file", "entry", "phase", "expected", "observed", "verdict"])
        modes.writerow(["name", "kind", "source", "pin", "entry"])
        for name, entry, expected in controls():
            source = HERE / f"{name}.lm3"
            operation = "run" if entry else "check"
            phase, diagnostics, lines, _ = SCOPE.observe(graph, output, source, entry, operation)
            prefixes = tuple(" ".join(value.split(" ", 2)[:2]) + " " for value in expected)
            observed = [line for line in lines if line.startswith(prefixes)]
            passed = phase == "ok" and not diagnostics and sorted(observed) == sorted(expected)
            results.writerow([name, entry, phase, " | ".join(expected), " | ".join(observed), "PASS" if passed else "DIFF"])
            if passed and entry:
                row = name + "-" + entry.replace("\\", "-")
                log = (output / f"{row}-run.log").read_text(encoding="utf-8")
                (fixtures / f"{row}.lm3").write_bytes(source.read_bytes())
                (fixtures / f"{row}.expected").write_text(SCOPE.AFTER.search(log)[1], encoding="utf-8", newline="\n")
                modes.writerow([row, "graph", f"tests/graph/{row}.lm3", "0 1 0", entry])
            total += 1
            failures += not passed
        admission = HERE / "sys-check-admission.lm3"
        for entry, code in (("unknown_head", 3), ("wrong_type", 4), ("ambiguous", 3)):
            for operation in ("native", "forced"):
                selected = f"Cases\\{entry}"
                phase, _, _, has_l1 = SCOPE.observe(graph, output, admission, selected, operation)
                passed = phase == f"emit-{code}" and not has_l1
                results.writerow([admission.stem, selected, f"{operation}/{phase}", f"emit-{code}",
                                  f"L1 written {int(has_l1)}", "PASS" if passed else "DIFF"])
                total += 1
                failures += not passed
    print(f"{total - failures}/{total} passed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
