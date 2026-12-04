"""Check language-level sys check and translate across the three execution modes.

    python -I -B check_system_check.py GRAPH NEW_OUTPUT_DIR
"""
import argparse
import csv
import hashlib
import importlib.util
import re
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
        "int_variant": "((3 pick))",
        "address_variant": "((3 pick))",
        "computed_variant": "((3 pick))",
        "group_to_pair": "((5 pair))",
    }
    for entry, report in reports.items():
        yield admission, f"Trial\\{entry}", (f"@: issues {report}", "int: effects 0")
    for entry in ("written", "computed", "shadow", "whole_group", "separate_arguments"):
        yield admission, f"Trial\\{entry}", ("@: issues ()", "int: effects 0", "int: written 99")
    yield admission, r"Cases\whole_group", ("int: result 2", "int: effects 1")
    yield admission, r"Cases\separate_arguments", ("int: result 3", "int: effects 0")
    yield admission, r"Cases\indexed_first", ("int: result 11", "int: effects 0")
    yield admission, r"Cases\indexed_second", ("int: result 22", "int: effects 0")
    caller = "sys-check-caller-binding"
    yield caller, r"Caller\check", ("int: diagnostics 0", "int: effects 0")
    yield caller, r"Caller\run", ("int: diagnostics 99", "int: effects 1")
    yield "sys-translate", r"Trial\run", ("int: effects 2", "int: observed_result 42")


def write_mode_fixture(source, entry, output, fixtures, modes):
    row = source.stem + "-" + entry.replace("\\", "-")
    log = (output / f"{row}-run.log").read_text(encoding="utf-8")
    (fixtures / f"{row}.lm3").write_bytes(source.read_bytes())
    (fixtures / f"{row}.expected").write_text(SCOPE.AFTER.search(log)[1], encoding="utf-8", newline="\n")
    modes.writerow([row, "graph", f"tests/graph/{row}.lm3", "0 1 0", entry])


def translation_results(graph, output, fixtures, modes, results):
    source = HERE / "sys-translate.lm3"
    texts = {}
    failures = {"rejected": (2, "duplicate"), "unbound": (3, "from_caller")}
    for case in ("direct", "stored", "first", "second", "repeated", "bound", "rejected", "unbound"):
        scope = "Caller" if case == "bound" else "Trial"
        entry = f"{scope}\\{case}"
        phase, diagnostics, lines, _ = SCOPE.observe(graph, output, source, entry, "run")
        dump = "\n".join(lines)
        field = re.search(r"\bl1 \[([0-9 \-]*)\]", dump)
        text = bytes(int(code) & 255 for code in field[1].split()) if field else None
        passed = (
            phase == "ok" and not diagnostics and text is not None
            and "int: effects 0" in lines and f"int: text_size {len(text)}" in lines
        )
        if case in failures:
            code, name = failures[case]
            expected = "empty L1, one named diagnostic, no effects"
            passed = (passed and not text and "int: issue_count 1" in lines
                      and f"int: issue_code {code}" in lines and f"({code} {name})" in dump)
        else:
            expected = "L1 for the selected body, no diagnostics or effects"
            passed = passed and bool(text) and "int: issue_count 0" in lines and b"fn: lm_graph_method0" in text
            if case == "repeated":
                passed = passed and "int: later_check 0" in lines
            if text:
                texts[case] = text
                (output / f"translate-{case}.lm1").write_bytes(text)
        observed = " | ".join(
            line for line in lines if line.startswith(("int: effects ", "int: text_size ", "int: issue_"))
        )
        results.writerow([source.stem, entry, phase, expected, observed, "PASS" if passed else "DIFF"])
        if passed:
            write_mode_fixture(source, entry, output, fixtures, modes)
        yield bool(passed)

    for case, other, same in (("direct", "stored", True), ("direct", "repeated", True), ("first", "second", False)):
        have_texts = case in texts and other in texts
        passed = have_texts and ((texts[case] == texts[other]) == same)
        observed = " | ".join(hashlib.sha256(texts[name]).hexdigest() for name in (case, other) if name in texts)
        results.writerow([source.stem, f"{case} / {other}", "L1 bytes", "equal" if same else "distinct",
                          observed, "PASS" if passed else "DIFF"])
        yield passed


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
                write_mode_fixture(source, entry, output, fixtures, modes)
            total += 1
            failures += not passed
        admission = HERE / "sys-check-admission.lm3"
        refusals = (("unknown_head", 3), ("wrong_type", 4), ("ambiguous", 3),
                    ("int_variant", 3), ("address_variant", 3), ("computed_variant", 3), ("group_to_pair", 5))
        for entry, code in refusals:
            for operation in ("native", "forced"):
                selected = f"Cases\\{entry}"
                phase, _, _, has_l1 = SCOPE.observe(graph, output, admission, selected, operation)
                passed = phase == f"emit-{code}" and not has_l1
                results.writerow([admission.stem, selected, f"{operation}/{phase}", f"emit-{code}",
                                  f"L1 written {int(has_l1)}", "PASS" if passed else "DIFF"])
                total += 1
                failures += not passed
            if entry in ("int_variant", "address_variant", "computed_variant", "group_to_pair"):
                phase, _, lines, _ = SCOPE.observe(graph, output, admission, selected, "run")
                passed = phase == f"run-{code}" and "int: effects 0" in lines and "int: result 0" in lines
                results.writerow([admission.stem, selected, f"run/{phase}", f"run-{code}, no effects",
                                  " | ".join(line for line in lines if line.startswith(("int: effects ", "int: result "))),
                                  "PASS" if passed else "DIFF"])
                total += 1
                failures += not passed
        for passed in translation_results(graph, output, fixtures, modes, results):
            total += 1
            failures += not passed
    print(f"{total - failures}/{total} passed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
