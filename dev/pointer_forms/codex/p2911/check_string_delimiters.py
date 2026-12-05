"""Check the raw string delimiters end to end on a Graph build (scenario B of the triple-quotes task).

    python -I -B dev/pointer_forms/codex/p2911/check_string_delimiters.py GRAPH NEW_OUTPUT_DIR

The programs are Case\\run controls next to this script. Each one reads a raw string value
(a quoted string or a value behind a raw comment), checks its length and bytes against the
norm -- an inner run M > N keeps M - 1 delimiter signs in the value -- and prints the value
with c.puts where the print channel is the point of the case. The TSV records the actual
Graph phases and the printed output.

The c.puts channel is observational: no current suite runs a c.puts program, so the norm
verdict rides on the seen codes and the printed payload is recorded for the first
production build to promote. The raw-comment twin pair compares the printed graphs: the
comment must not change the executable fields; whether the printed graph carries the
comment itself is recorded, not judged.
"""
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
DIAGNOSTIC = re.compile(r"^graph: (build|run|emit) answered (\d+)$", re.MULTILINE)
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.MULTILINE | re.DOTALL)
SEEN = re.compile(r"^int: seen (\d+)$", re.MULTILINE)

HERE = Path(__file__).resolve().parent


def cases():
    yield HERE / "string_quotes_length_bytes.lm2", r"Case\run", "", ""
    yield HERE / "string_quotes_puts.lm2", r"Case\run", "a\"\"\"b", ""
    yield HERE / "string_read_print_read.lm2", r"Case\run", "x\"\"\"\"\"y", ""
    yield HERE / "string_raw_comment.lm2", r"Case\run", "", HERE / "string_raw_comment_twin.lm2"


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
    (folder / (name + ".stdout")).write_text(result.stdout, encoding="utf-8")
    diagnosis = DIAGNOSTIC.search(log)
    if diagnosis and result.returncode:
        phase = "-".join(diagnosis.groups())
    elif result.returncode == 0 and not diagnosis:
        phase = "ok"
    elif not diagnosis and result.returncode:
        phase = f"exit-{result.returncode}"
    else:
        raise RuntimeError(f"{source.name} {operation}: inconsistent Graph exit or missing driver verdict")
    after = AFTER.search(log)
    block = after[1] if after else log
    seen = SEEN.search(block)
    return phase, seen.group(1) if seen else "", output + log, emitted.is_file()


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
    print("c.puts payloads and comment_graph marks are observations; promote them after the first build")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
