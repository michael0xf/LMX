"""Check graph construction, invocation and translation for the declaration-scope controls.

    python -I -B dev/pointer_forms/codex/p2911/check_scope.py GRAPH NEW_OUTPUT_DIR

The TSV records actual Graph diagnostics. A program's own process exit is a separate
outcome. Each rejected translation must identify the duplicate and create no L1 file.
"""
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
CONTROLS = ROOT / "dev/pointer_forms/sonnet/controls"
FABLE = ROOT / "dev/structural_call/opus/binding-controls"
DIAGNOSTIC = re.compile(r"^graph: (build|run|emit) answered (\d+)$", re.MULTILINE)
DUPLICATE = re.compile(r"^graph: a second declaration of the variable '([^']+)' on one level$", re.MULTILINE)
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.MULTILINE | re.DOTALL)


HEADER_OVERLAP = ROOT / "selfbuild/tests/graph/declaration_site_overlap.lm3"


def cases(header_overlap=False):
    yield HEADER_OVERLAP, "", "x", ["check", "run", "native", "forced"], (), ""
    if header_overlap:
        return

    pure = ROOT / "tests/lmx_link_revision/src/005_duplicate_variable_rejected.lm3"
    yield pure, "", "", ["check"], ("int: x 1", "int: x 2"), ""
    duplicate = {"R2": "x", "R3": "y", "R4": "z"}
    with (CONTROLS / "EXPECTED.tsv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            name = row["program"]
            if not re.match(r"^(R[1-9]_|A8_nil_)", name):
                continue
            operations = ["check", "run", "native", "forced"]
            if name == "A8_nil_called":
                operations = ["check", "run"]
            fields = ("int: x 1", "int: x 2") if name == "R8_author_005_owner" else ()
            yield (CONTROLS / "programs" / (name + ".lm3"), r"Case\run",
                   duplicate.get(name.split("_")[0], ""), operations, fields,
                   row["expected printed line after the run"])
    for name in ("two_places", "two_places_named"):
        yield FABLE / (name + ".lm2"), "", "v", ["check", "run", "native", "forced"], (), ""

    sibling = Path(__file__).with_name("selected_sibling.lm3")
    yield sibling, "", "", ["check"], ("int: v 1", "int: v 2"), ""
    for entry in (r"Use\plain", r"Use\named"):
        yield sibling, entry, "v", ["run", "native", "forced"], (), ""
    yield sibling, r"Use\keep", "", ["run", "native", "forced"], (), "int: seen 42"


def observe(graph, folder, source, entry, operation):
    parts = entry.split("\\") if entry and operation != "check" else []
    name = "-".join([source.stem, *parts, operation])
    emitted = folder / (name + ".lm1")
    args = [operation, source]
    if operation in ("native", "forced"):
        args = ["emit", source, emitted, operation, "1"]
    if operation == "run":
        args.append("1")
    if entry and operation != "check":
        args.append(entry)
    command = [DRIVER, "--root", ROOT, "sandbox-build", "--cwd", folder, "--",
               graph, "0", "entry", "0", "--", *args]
    result = subprocess.run([a.as_posix() if isinstance(a, Path) else a for a in command],
                            capture_output=True, encoding="utf-8", errors="replace", timeout=120)
    output = result.stdout + result.stderr
    path = re.search(r"^sandbox-build log:\s*(.+)$", output, re.MULTILINE)
    if not path:
        raise RuntimeError(f"{source.name} {operation}: {output.strip()}")
    log = Path(path[1].strip()).read_text(encoding="utf-8-sig")
    (folder / (name + ".log")).write_text(log, encoding="utf-8")
    diagnosis = DIAGNOSTIC.search(log)
    if diagnosis and result.returncode:
        phase = "-".join(diagnosis.groups())
    elif result.returncode == 0 and not diagnosis and "42 checks, 0 roots" in log:
        phase = "ok"
    elif not diagnosis and result.returncode:
        phase = f"exit-{result.returncode}"
    else:
        raise RuntimeError(f"{source.name} {operation}: inconsistent Graph exit or missing driver verdict")
    after = AFTER.search(log)
    lines = [line.strip() for line in after[1].splitlines()] if after else []
    return phase, DUPLICATE.findall(log), lines, emitted.is_file()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--header-overlap", action="store_true",
                        help="verify the original wide-suite duplicate across one fn header")
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    folder = args.output.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    failures = total = 0
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(["program", "entry", "operation", "expected", "phase", "duplicate", "seen", "has_L1", "verdict", "source_sha256"])
        for source, entry, duplicate, operations, fields, seen in cases(args.header_overlap):
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            for operation in operations:
                phase, names, lines, has_l1 = observe(graph, folder, source, entry, operation)
                expected = "ok"
                if operation == "check":
                    passed = phase == "ok" and all(field in lines for field in fields)
                elif duplicate:
                    expected = ("run-2 " if operation == "run" else "emit-2 ") + duplicate
                    passed = expected == phase + " " + ",".join(names) and not has_l1
                    if operation == "run" and source != HEADER_OVERLAP:
                        unchanged = "int: seen 0" if entry else "int: a 0"
                        passed = passed and unchanged in lines
                elif operation == "run" and source.stem == "A8_nil_called":
                    expected = "run refusal"
                    passed = phase.startswith("run-") and "int: seen 0" in lines
                elif operation == "run":
                    expected = seen
                    passed = phase == "ok" and seen in lines
                else:
                    passed = phase == "ok" and has_l1
                visible = next((line for line in lines if line.startswith("int: seen ")), "")
                if source == HEADER_OVERLAP and operation in ("check", "run"):
                    log = (folder / f"{source.stem}-{operation}.log").read_text(encoding="utf-8")
                    after = AFTER.search(log)
                    original_graph = source.with_suffix(".expected").read_text(encoding="utf-8")
                    passed = passed and after is not None and after[1] == original_graph
                rows.writerow([source.stem, entry if operation != "check" else "", operation, expected, phase, ",".join(names), visible,
                               int(has_l1), "PASS" if passed else "DIFF", digest])
                failures += int(not passed)
                total += 1
    print(f"{total-failures}/{total} passed; Graph SHA-256 {hashlib.sha256(graph.read_bytes()).hexdigest()}")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
