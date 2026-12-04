"""Verify reached declarations before Graph emits L1; execute to check effects separately."""
import argparse
import csv
import hashlib
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent.parent / "dev/pointer_forms/codex/p2911"
sys.path.insert(0, str(AUDIT))
from check_scope import observe


REJECTED = ("bad_comma", "bad_semicolon", "bad_one", "bad_named", "bad_stored", "bad_chain")
ACCEPTED = {
    "good_comma": (7, 91),
    "replaced": (1, 91),
    "effectful_args": (1, 91),
    "effectful_later": (1, 91),
    "unused": (0, 42),
}
SOURCE = HERE / "selected-explicit-call.lm3"


def wide_scope(folder):
    source = folder / "wide_pointer_scope.lm3"
    declarations = [f"        @: ptr{i} @Good\\Run" for i in range(28)]
    program = [
        "Observed:", "    int: entered 0", "", "Good:", "    int: n 1",
        "    Run:", "        Observed\\entered := n", "",
        "Use:", "    run:", *declarations, "        call(code := ptr27)", "",
    ]
    source.write_text("\n".join(program), encoding="utf-8", newline="\n")
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    folder = args.output.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    fingerprint = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    rows = []
    initial = ("int: entered 0", "int: after 0")
    phase, names, lines, has_l1 = observe(graph, folder, SOURCE, "", "check")
    passed = phase == "ok" and not names and not has_l1
    passed &= all(value in lines for value in (*initial, "int: v 1", "int: v 2"))
    rows.append(("", "check", "ok", phase, ",".join(names), int(has_l1), "PASS" if passed else "DIFF", fingerprint))
    for name in (*REJECTED, *ACCEPTED, "address_cell"):
        entry = f"Use\\{name}"
        for op in ("run", "native", "forced"):
            expected = "ok"
            expected_names = []
            if name in REJECTED:
                expected = "run-2" if op == "run" else "emit-2"
                expected_names = ["v"]
            if name == "address_cell" and op == "run":
                expected = "run-5"
            phase, names, lines, has_l1 = observe(graph, folder, SOURCE, entry, op)
            passed = phase == expected and names == expected_names
            passed &= has_l1 == (expected == "ok" and op != "run")
            if op == "run":
                entered, after = ACCEPTED.get(name, (0, 0))
                passed &= all(value in lines for value in (f"int: entered {entered}", f"int: after {after}"))
            rows.append((entry, op, expected, phase, ",".join(names), int(has_l1), "PASS" if passed else "DIFF", fingerprint))
    source = wide_scope(folder)
    fingerprint = hashlib.sha256(source.read_bytes()).hexdigest()
    for op in ("run", "native", "forced"):
        phase, names, lines, has_l1 = observe(graph, folder, source, r"Use\run", op)
        passed = phase == "ok" and not names and has_l1 == (op != "run")
        if op == "run":
            passed &= "int: entered 1" in lines
        rows.append((r"Use\run", op, "ok", phase, ",".join(names), int(has_l1), "PASS" if passed else "DIFF", fingerprint))
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(("entry", "operation", "expected", "observed", "duplicate", "has_L1", "verdict", "source_sha256"))
        writer.writerows(rows)
    failures = sum(row[-2] == "DIFF" for row in rows)
    print(f"{len(rows) - failures}/{len(rows)} passed")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
