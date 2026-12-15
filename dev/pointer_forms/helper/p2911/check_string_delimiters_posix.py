"""POSIX twin of dev/pointer_forms/codex/p2911/check_string_delimiters.py (helper, 4 Dec 2026).

    python3 -I -B check_string_delimiters_posix.py GRAPH NEW_OUTPUT_DIR

The same four Case\\run programs (the codex script's cases, read from its directory), the same
operations (check / run / native / forced), the same seen parsing and the same TSV shape -- but
the Graph binary is called DIRECTLY, without the lmx-dev sandbox-build driver, so the battery
runs while the lmx-dev compiler window is closed. Recorded as a twin in the battery report; the
codex file is untouched.
"""
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path

DIAGNOSTIC = re.compile(r"^graph: (build|run|emit) answered (\d+)$", re.MULTILINE)
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.MULTILINE | re.DOTALL)
SEEN = re.compile(r"^int: seen (\d+)$", re.MULTILINE)

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases_posix"
CODEX = HERE.parents[1] / "codex" / "p2911"


def cases():
    # The twin's own copies of the codex programs: the removed three-argument pointer spelling
    # `const: @(char s) VALUE` is rewritten into the active typed-pointer form `@char: s VALUE`
    # (the run route of the removed spelling answers 3 -- the case never reaches its string work).
    yield CASES / "string_quotes_length_bytes.lm2", r"Case\run", "", ""
    yield CASES / "string_quotes_puts.lm2", r"Case\run", "a\"\"\"b", ""
    yield CASES / "string_read_print_read.lm2", r"Case\run", "x\"\"\"\"\"y", ""
    yield CASES / "string_raw_comment.lm2", r"Case\run", "", CASES / "string_raw_comment_twin.lm2"


def observe(graph, folder, source, entry, operation):
    parts = entry.split("\\") if entry and operation != "check" else []
    name = "-".join([source.stem, *parts, operation])
    emitted = folder / (name + ".lm1")
    args = [operation, source.as_posix()]
    if operation in ("native", "forced"):
        args = ["emit", source.as_posix(), emitted.as_posix(), operation, "1"]
    if operation == "run":
        args.append("1")
    if entry and operation != "check":
        args.append(entry)
    command = [graph, "0", "entry", "0", "--", *args]
    result = subprocess.run(command, capture_output=True, encoding="utf-8",
                            errors="replace", timeout=120, cwd=str(folder))
    output = result.stdout + result.stderr
    (folder / (name + ".log")).write_text(output, encoding="utf-8")
    diagnosis = DIAGNOSTIC.search(output)
    if diagnosis and result.returncode:
        phase = "-".join(diagnosis.groups())
    elif result.returncode == 0 and not diagnosis:
        phase = "ok"
    elif not diagnosis and result.returncode:
        phase = f"exit-{result.returncode}"
    else:
        raise RuntimeError(f"{source.name} {operation}: inconsistent Graph exit or missing verdict")
    after = AFTER.search(output)
    block = after[1] if after else output
    seen = SEEN.search(block)
    return phase, seen.group(1) if seen else "", output, emitted.is_file()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    graph = args.graph.resolve(strict=True)
    folder = args.output.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    failures = total = 0
    twins = {}
    with (folder / "results.tsv").open("w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file, delimiter="\t", lineterminator="\n")
        rows.writerow(["program", "entry", "operation", "expected", "phase", "seen", "printed",
                       "comment_graph", "has_L1", "verdict", "source_sha256"])
        for source, entry, payload, twin in cases():
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            for operation in ("check", "run", "native", "forced"):
                phase, seen, printed_in, has_l1 = observe(graph, folder, source, entry, operation)
                printed = payload if payload and payload in printed_in else ""
                if twin and operation in ("run", "native", "forced"):
                    twins.setdefault(twin, {})["log"] = observe(graph, folder, twin, entry, operation)
                if operation == "check":
                    expected = "ok"
                    passed = phase == "ok"
                elif operation == "run":
                    expected = "seen 0"
                    passed = phase == "ok" and seen == "0"
                else:
                    expected = "ok + L1"
                    passed = phase == "ok" and has_l1
                comment_graph = ""
                if twin:
                    after = AFTER.search(printed_in)
                    mark = " comment-in-graph" if after and "comment text" in after.group(1) else ""
                    twin_state = twins.get(twin, {}).get("log")
                    if twin_state and operation != "check":
                        comment_graph = ("twin-not-ok" if twin_state[0] != "ok"
                                         else "same-graph" if twin_state[1] == seen else "fields-differ")
                        comment_graph += mark
                rows.writerow([source.stem, entry if operation != "check" else "", operation, expected,
                               phase, seen, printed, comment_graph, int(has_l1),
                               "PASS" if passed else "DIFF", digest])
                failures += int(not passed)
                total += 1
    print(f"{total-failures}/{total} passed; Graph SHA-256 {hashlib.sha256(graph.read_bytes()).hexdigest()}")
    print("POSIX twin: the Graph binary called directly, no sandbox-build driver")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
