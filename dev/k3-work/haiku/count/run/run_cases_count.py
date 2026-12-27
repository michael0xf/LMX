#!/usr/bin/env python3
"""The acceptance cases whose expected exit is 0, through the interpreter wrapper (acceptance_run.lm2), one process per part of the list (mac-haiku).

    python3 -B dev/k3-work/mac-haiku/acceptance/run_cases.py WRAPPER RUNS TABLE [--part FROM TO] [--limit N] [--timeout S]
    python3 -B dev/k3-work/mac-haiku/acceptance/run_cases.py WRAPPER RUNS TABLE --replay

Run from the root of the checkout. WRAPPER is the acceptance-run product of build_wrapper.sh; RUNS is the folder that receives the output of each
process (the caller deletes it after reading); TABLE is written at the end. The cases are the rows of tools/lmx_dev/acceptance_cases.tsv whose expected
exit is 0 (--part FROM TO takes the rows FROM up to TO, counted from 0). Each case has a folder of its own (cases/<case>): its recipe (components kernel
and test), its program file (the entry as one root line), and its sources: the kernel of generation 3, linked, and the case's file as the component test. Its folder is removed as soon as its outcome is written (mac-haiku, 23 December 2026: a whole table left about 2 GB).
The process gets quintuples (case, recipe, sources, program, entry) and prints `begin <case>` before each case and one outcome line after it. A case that
is open when the process ends is a crash; a case that passes its time (--timeout, 20 s) is a hang: the process is killed, and the next process starts from
the next case. Outcomes: same, note, different, crash, hang, not-run.
--replay classifies the output saved in RUNS again, with the rules of this file, over all the parts that RUNS holds; the wrapper is not run.
"""
import argparse
import os
import re
import resource
import select
import shutil
import signal
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import sys as _sys
_sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/mac-haiku/acceptance")  # call_names.py lives with the acceptance driver (haiku copy, 24 December)
from call_names import name_calls

TSV = Path("tools/lmx_dev/acceptance_cases.tsv")
TESTS = Path("lmx-dev/kernel-3/tests")
HEADER = "# case\ttest file\tentry\texpected exit\tnote"
WORDS = ["same", "note", "different", "crash", "hang", "not-run"]
ORDER = {word: number for number, word in enumerate(["different", "crash", "hang", "note", "not-run", "same"])}
# The flows of a step: the table `flows:` at the head of Interpreter (lmx-dev/kernel-3/kernel/interpreter.lm2 on main, 27 December).
# 8 `ended` is the turn that ended (sys.endturn or a stopped Thread): a row with sys.endturn is judged only after its next turn begins (Opus).
FLOWS = {0: "next", 1: "returned", 2: "refused with no words", 3: "memory", 4: "broken", 5: "continued", 6: "thrown", 7: "leaving",
         8: "ended: the turn ended; judged only after its next turn begins", 9: "uncaught", 10: "supplied", 11: "redone", 12: "retried",
         13: "broken_to", 14: "continued_to", 15: "redone_to", 16: "retried_to", 17: "yielded"}
# Static\states in lmx-dev/kernel-3/kernel/static.lm2: none 0, known 1, undefined 2. A returned value is a known value only in state known.
KNOWN = 1
STATES = {0: "none", 2: "undefined"}


def rows_with_exit_zero(tsv, everything=False):
    lines = tsv.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != HEADER:
        sys.exit(f"the header of {tsv} is not the one expected: {lines[:1]}")
    rows = []
    for line in lines:
        fields = line.split("\t")
        if line.startswith("#") or len(fields) < 4 or (fields[3] != "0" and not everything):
            continue
        rows.append({"case": fields[0], "file": fields[1], "entry": fields[2]})
    repeated = sorted(name for name, count in Counter(row["case"] for row in rows).items() if count > 1)
    if repeated:
        sys.exit(f"case names repeat in {tsv}: {repeated}")
    return rows


def prepare_case(root, gen_sources, preparer, cases, row):
    """The folder of one case, prepared the way the acceptance prepares a case: the preparer of the commit (tools/lmx_dev/prepare_case.sh) writes the
    recipe (components kernel with program test, or kernel and test), the program file (the entry as one root line), and the sources: the kernel of
    generation 3 and the case's file with the files of its folder that it names. Sets the paths in the row; a refused preparation is kept there."""
    folder = cases / row["case"]
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    sources = folder / "sources"
    done = subprocess.run(["sh", str(preparer), str(gen_sources), str(sources), str(root / TESTS / row["file"]), row["entry"]],
                          cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    (folder / "prepare.out").write_text(done.stdout, encoding="utf-8")
    first = (done.stdout.strip().splitlines() or ["(no words)"])[0][:200]
    recipe = sources / "recipe.lm2"
    if done.returncode == 0 and recipe.is_file():
        # the wrapper reads the test folder as a component: `components: kernel test`. The preparer's `components: kernel` with
        # `program: test` leaves the case's group out of the graph ("no group ... in the graph" for every row, 23 December 2026)
        text = recipe.read_text(encoding="utf-8")
        if "    program: test\n" in text or "    packages: " in text:
            # haiku copy (24 December, mac-opus's six rows): the libraries a case names are components of the build too; the interpreter
            # reads the components, and a library left out of them is not among the build (the walk finds no BigInt or Decimal). The test
            # folder is a component when the case has `program: test` or names `test` among its packages (the driver's old rule, kept).
            names = []
            for line in text.splitlines():
                if line.startswith("    packages: "):
                    names = line[len("    packages: "):].split()
            libraries = [name for name in names if name != "test"]
            wants_test = "    program: test\n" in text or "test" in names
            components = " ".join(["kernel"] + libraries + (["test"] if wants_test else []))
            # the packages line takes the test folder too, as the wrapper's own recipe does (`packages: test`): without it the library is refused
            if "    packages: " in text:
                packages_line = " ".join(libraries + (["test"] if wants_test else []))
                text = "\n".join(("    packages: " + packages_line) if line.startswith("    packages: ") else line for line in text.split("\n"))
            text = text.replace("    components: kernel\n", "    components: " + components + "\n").replace("    program: test\n", "")
            recipe.write_text(text, encoding="utf-8")
    row.update(recipe=recipe, sources=sources, program=sources / "program.lm2", prepared=done.returncode, refused=first, folder=folder)


def drop_case_folder(row):
    """Removes the folder that prepare_case made for one case, and no other: a folder named by the case, of the rows of this run."""
    folder = row.get("folder")
    if folder is not None and folder.name == row["case"] and row["case"] not in ("", ".", "..") and folder.is_dir():
        shutil.rmtree(folder, ignore_errors=True)


def limit_memory():
    try:
        resource.setrlimit(resource.RLIMIT_AS, (1212 * 1024 * 1024, resource.RLIM_INFINITY))
    except (ValueError, OSError):
        pass


def describe_exit(code):
    if code < 0:
        try:
            name = signal.Signals(-code).name
        except ValueError:
            name = "unknown"
        return f"signal {-code} ({name})"
    return f"exit {code}"


def classify(kind, rest):
    """The outcome and its words (or value) of one outcome line, after its case name."""
    if kind == "NOT-RUN":
        return ("not-run", rest)
    value = re.fullmatch(r"value state=(-?\d+) negative=(-?\d+) magnitude=(\d+)", rest)
    if value:
        state, negative, magnitude = (int(part) for part in value.groups())
        if state != KNOWN:
            return ("note", f"returned with no known value: state {STATES.get(state, state)}, negative={negative}, magnitude={magnitude}")
        number = -magnitude if negative else magnitude
        return ("same", "0") if number == 0 else ("different", str(number))
    refused = re.fullmatch(r"refused(?: (.*))?", rest)
    if refused:
        return ("note", refused.group(1) or "")
    flow = re.fullmatch(r"flow (-?\d+)", rest)
    if flow:
        number = int(flow.group(1))
        return ("note", f"flow {number} ({FLOWS.get(number, 'unnamed')})")
    return ("crash", f"outcome line not understood: {rest}")


def take(text, state):
    """One line of a process's output. A begin line opens its case, the outcome line of the open case closes it, any other line is an anomaly.
    Returns `begin`, `outcome`, or None."""
    begin = re.fullmatch(r"begin (\S+)", text)
    outcome = re.fullmatch(r"(RESULT|NOT-RUN) (\S+)(?: (.*))?", text)
    if begin:
        if state["open"] is not None:
            state["outcomes"][state["open"]] = ("crash", "a begin line came before the outcome line of this case")
            state.setdefault("closed", []).append(state["open"])
        state["open"] = begin.group(1)
        state["began"].append(state["open"])
        return "begin"
    if outcome and outcome.group(2) == state["open"]:
        state["outcomes"][state["open"]] = classify(outcome.group(1), outcome.group(3) or "")
        state.setdefault("closed", []).append(state["open"])
        state["open"] = None
        return "outcome"
    if outcome or text:
        state["anomalies"].append(text[:200])
    return None


def stretch(wrapper, pending, runs, label, timeout):
    """One process over the pending rows. Returns the outcomes of the cases it began, those cases, how it ended, and anomalies."""
    argv = [str(wrapper)]
    for row in pending:
        argv += [row["case"], str(row["recipe"]), str(row["sources"]), str(row["program"]), row["entry"]]
    state = {"open": None, "outcomes": {}, "began": [], "anomalies": []}
    by_case = {row["case"]: row for row in pending}
    deadline, hung, raw, buf = None, False, bytearray(), b""
    stderr_path = runs / f"process-{label}.err"
    with open(stderr_path, "wb") as stderr:
        proc = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=stderr, cwd=str(Path.cwd()), preexec_fn=limit_memory)
        fd = proc.stdout.fileno()
        while True:
            wait = None if deadline is None else max(0.0, deadline - time.monotonic())
            ready, _, _ = select.select([fd], [], [], wait)
            if not ready:
                hung = True
                proc.kill()
                break
            chunk = os.read(fd, 65536)
            if not chunk:
                break
            raw += chunk
            buf += chunk
            while b"\n" in buf:
                line, buf = buf.split(b"\n", 1)
                event = take(line.decode("utf-8", "replace").rstrip("\r"), state)
                for name in state.pop("closed", []):
                    if name in by_case:
                        drop_case_folder(by_case[name])
                if event == "begin":
                    deadline = time.monotonic() + timeout
                elif event == "outcome":
                    deadline = None
        proc.stdout.close()
        code = proc.wait()
        if hung:
            how = f"killed after {timeout:g} s with the case open"
            if state["open"] is not None:
                state["outcomes"][state["open"]] = ("hang", f"no outcome line within {timeout:g} s")
        else:
            how = describe_exit(code)
            if state["open"] is not None:
                last = [line for line in stderr_path.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]
                tail = f"; stderr: {last[-1][:200]}" if last else ""
                state["outcomes"][state["open"]] = ("crash", f"the process ended with the case open: {how}{tail}")
            elif code != 0:
                state["anomalies"].append(f"ended with {how} after its last outcome line; no case was open")
    for row in pending:
        if row["case"] in state["outcomes"]:
            drop_case_folder(row)
    (runs / f"process-{label}.out").write_bytes(bytes(raw))
    (runs / f"process-{label}.exit").write_text(how + "\n", encoding="utf-8")
    return state["outcomes"], state["began"], how, [f"process {label}: {text}" for text in state["anomalies"]]


def run_list(wrapper, rows, runs, timeout, base):
    results, anomalies, ended, number = {}, [], [], 0
    while True:
        pending = [row for row in rows if row["case"] not in results]
        if not pending:
            break
        number += 1
        label = f"{base}-{number:02d}"
        outcomes, began, how, notes = stretch(wrapper, pending, runs, label, timeout)
        results.update(outcomes)
        anomalies += notes
        if not began:
            results[pending[0]["case"]] = ("crash", f"no begin line for the case: the process ended with {how}")
        ended.append((label, len(began), how))
    return results, anomalies, ended


def replay(runs, rows):
    """The outcomes of the processes saved in RUNS, classified again; no process is started."""
    results, anomalies, ended = {}, [], []
    for path in sorted(runs.glob("process-*.out")):
        label = path.stem[len("process-"):]
        state = {"open": None, "outcomes": {}, "began": [], "anomalies": []}
        for line in path.read_bytes().split(b"\n"):
            take(line.decode("utf-8", "replace").rstrip("\r"), state)
        if state["open"] is not None:
            state["outcomes"][state["open"]] = ("crash", "the saved output ends with the case open")
        exit_path = runs / f"process-{label}.exit"
        how = exit_path.read_text(encoding="utf-8").strip() if exit_path.exists() else "exit not recorded in the saved output"
        results.update(state["outcomes"])
        anomalies += [f"process {label}: {text}" for text in state["anomalies"]]
        ended.append((label, len(state["began"]), how))
    missing = [row["case"] for row in rows if row["case"] not in results]
    if missing:
        sys.exit(f"no outcome in the saved output for {len(missing)} cases, the first: {missing[:5]}")
    return results, anomalies, ended


def code(text):
    text = " ".join(text.split("\n")) or "(empty)"
    if "`" in text:
        return "`` " + text.replace("|", "\\|") + " ``"
    return "`" + text.replace("|", "\\|") + "`"


def write_table(table, rows, results, anomalies, ended, meta):
    counts = Counter(results[row["case"]][0] for row in rows)
    notes = Counter(results[row["case"]][1] for row in rows if results[row["case"]][0] == "note")
    reasons = Counter(results[row["case"]][1] for row in rows if results[row["case"]][0] == "not-run")
    out = ["# Acceptance cases with expected exit 0, through the interpreter", ""]
    out += meta + ["", "## Counts", ""]
    out += [f"- {word}: {counts.get(word, 0)}" for word in WORDS]
    out += [f"- total: {len(rows)}", "", "## Note words, by count", ""]
    out += [f"- {count} x {code(words)}" for words, count in sorted(notes.items(), key=lambda item: (-item[1], item[0]))] or ["- none"]
    out += ["", "## Not-run reasons, by count", ""]
    out += [f"- {count} x {code(words)}" for words, count in sorted(reasons.items(), key=lambda item: (-item[1], item[0]))] or ["- none"]
    out += ["", "## Processes", ""]
    out += [f"- process {label}: {began} cases begun, ended by {how}" for label, began, how in ended]
    if anomalies:
        out += ["", "## Anomalies", ""] + [f"- {text}" for text in anomalies]
    out += ["", "## Rows", "", "| case | entry | outcome | words or value |", "| --- | --- | --- | --- |"]

    def key(row):
        outcome, words = results[row["case"]]
        return (ORDER[outcome], words if outcome in ("note", "not-run") else "", row["case"])
    for row in sorted(rows, key=key):
        outcome, words = results[row["case"]]
        out.append(f"| {row['case']} | {code(row['entry'])} | {outcome} | {code(words)} |")
    table.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("wrapper", type=Path)
    parser.add_argument("runs", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("--part", type=int, nargs=2, metavar=("FROM", "TO"), help="only the rows FROM up to TO, counted from 0")
    parser.add_argument("--limit", type=int, default=0, help="only the first N cases (a check of the wrapper)")
    parser.add_argument("--timeout", type=float, default=20.0, help="seconds a case may stay open before it is a hang")
    parser.add_argument("--replay", action="store_true", help="classify the output saved in RUNS again; the wrapper is not run")
    parser.add_argument("--tsv", type=Path, default=None, help="the table of cases to read (default: the one of the working tree)")
    parser.add_argument("--gen-sources", type=Path, default=Path("build/mac-haiku/acceptance/gen/sources"),
                        help="the sources of generation 3; its kernel is the kernel of every case")
    parser.add_argument("--cases", type=Path, default=Path("build/mac-haiku/acceptance/cases"), help="where the folder of each case is made")
    parser.add_argument("--kernel", default="", help="the commit of the kernel the generations were built from; it goes to the header")
    parser.add_argument("--preparer", type=Path, default=Path("tools/lmx_dev/prepare_case.sh"),
                        help="the preparer of the commit (prepare_case.sh; case_closure.py must be beside it)")
    parser.add_argument("--all", action="store_true",
                        help="every row of the table whatever its expected exit; the outcome written is the interpreter's")
    args = parser.parse_args()
    root = Path.cwd()
    source = args.tsv.resolve() if args.tsv else root / TSV
    rows = rows_with_exit_zero(source, args.all)
    if args.limit:
        rows = rows[: args.limit]
    base = "000"
    if args.part:
        start, end = args.part
        rows = rows[start:end]
        base = f"{start:03d}"
    started = time.monotonic()
    if args.replay:
        results, anomalies, ended = replay(args.runs.resolve(), rows)
        basis = "The outcomes are those of the processes saved in RUNS, one per part of the list; no case was run again for this table."
        timing = ""
    else:
        wrapper = args.wrapper.resolve()
        if not os.access(wrapper, os.X_OK):
            sys.exit(f"no executable wrapper: {wrapper}")
        args.runs.mkdir(parents=True, exist_ok=True)
        cases = args.cases.resolve()
        cases.mkdir(parents=True, exist_ok=True)
        preparer = args.preparer.resolve()
        if not preparer.is_file():
            sys.exit(f"no preparer: {preparer}")
        for row in rows:
            prepare_case(root, args.gen_sources.resolve(), preparer, cases, row)
        ready = [row for row in rows if row["prepared"] == 0]
        results, anomalies, ended = run_list(wrapper, ready, args.runs.resolve(), args.timeout, base)
        for row in rows:
            if row["prepared"] != 0:
                results[row["case"]] = ("not-run", "the preparer refused: " + row["refused"])
        basis = (f"Each process gets quintuples: case, recipe, sources, program, entry; each case in its own arena. A case open when its process ends is a "
                 f"crash; one that passes {args.timeout:g} s is a hang, the process is killed, and the next process starts from the next case.")
        timing = f" Run time: {time.monotonic() - started:.0f} s."
    meta = [
        (f"The cases: the {len(rows)} rows of `{source}` whose expected exit is 0" if not args.all else
         f"The cases: all the {len(rows)} rows of `{source}`; the expected exits there are the translator's, the outcome written is the interpreter's")
        + (f" (rows {args.part[0]} to {args.part[1] - 1})." if args.part else ".")
        + f" The rows are those of the acceptance table at main {args.kernel or '(the working tree)'}.",
        (f"The kernel: main at `{args.kernel}`; generation 3 is built by `dev/k3-work/mac-sonnet/interpreter_generations.sh` from that commit's "
         "lmx-dev/kernel-3 with the files of mac-sonnet's folder laid over it, and the wrapper `acceptance_run.lm2` by `build_wrapper.sh` with that "
         "generation. Each case is prepared by that commit's `tools/lmx_dev/prepare_case.sh`."
         if args.kernel else
         "The wrapper: `dev/k3-work/mac-haiku/acceptance/acceptance_run.lm2`, built by `build_wrapper.sh` with generation 3 of "
         "`dev/k3-work/mac-sonnet/interpreter_generations.sh` (texts `f1d382f05` and mac-sonnet's files)."),
        basis,
        "A value is known where the state of the returned StaticValue is `Static\\states\\known` (1; none is 0, undefined is 2). The number is the value "
        "the method returns; the acceptance compares the native's exit status, so a value that is a multiple of 256 would be the same there and "
        "`different` here.",
        "The graph of a case is the kernel of generation 3 and the case's sources as ONE graph (the recipe the preparer writes: components kernel with "
        "program test, or kernel and test); "
        "the entry is found in it by its names.",
        "A refusal of a call names the call that the case shows (call_names.py): the first call of the entry's text that names nothing in the program, "
        "then the other such calls in brackets; a C function (c.name) names nothing. The text is read, not the run's trace.",
        f"Processes: {len(ended)}.{timing}",
    ]
    name_calls(rows, results, root, args.gen_sources.resolve() / "kernel")
    write_table(args.table, rows, results, anomalies, ended, meta)
    for row in rows:
        drop_case_folder(row)
    counts = Counter(outcome for outcome, _ in results.values())
    print("=== " + ", ".join(f"{word} {counts.get(word, 0)}" for word in WORDS))
    print(f"=== {len(rows)} cases, {len(ended)} processes, table {args.table}")


if __name__ == "__main__":
    main()
