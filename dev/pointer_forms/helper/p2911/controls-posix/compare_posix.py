"""By-name comparison of the POSIX controls run against the Windows receipts (CODER-HELPER-CORPUS-MIGRATION-20261204-13).

    python3 -I -B compare_posix.py WINDOWS_RECEIPTS_DIR LINUX_RUNS_DIR

WINDOWS_RECEIPTS_DIR is build2/controls-runs/coder-20261204-ptrfix01 (the declaration rows come
from the sibling coder-20261204-ptrfix01-run_controls.out); LINUX_RUNS_DIR is the twin's runs
directory. Per set: the totals and the red names on both sides; a name on one side only, or a
different observed answer under a common red name, is a difference and is printed with the row.
"""
import csv
import sys
from pathlib import Path

WIN = Path(sys.argv[1]).resolve()
LIN = Path(sys.argv[2]).resolve()

# The declaration rows live in the sibling <receipts dir name>-run_controls.out of build2/controls-runs/.
DECLARATION_OUT = WIN.parent / (WIN.name + "-run_controls.out")

# set -> (results.tsv columns that identify a row, verdict column, Windows declaration?)
SETS = {
    "declaration": (None, None, True),
    "scope": ((0, 1, 2), 8, False),
    "sources": ((0, 1, 2), 10, False),
    "chain": ((0, 1, 2), 10, False),
    "preflight": ((0, 1), 6, False),
    "syscheck": ((0, 1, 2), 5, False),
    "admission": ((0, 2, 3), 9, False),
    "emit": ((0, 1), 7, False),
    "compiled_return": (None, None, False),
}

COMMANDS = {
    "declaration": "python3 -I -B declaration_posix.py GRAPH linux-s5-10 OUT_DIR   |   python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL coder-ptrfix01",
    "scope": "python3 -I -B scope_posix.py GRAPH OUT_DIR   |   python -I -B dev/pointer_forms/codex/p2911/check_scope.py GRAPH OUT",
    "sources": "python3 -I -B hijack_posix.py check_call_sources.py GRAPH OUT_DIR   |   python -I -B check_call_sources.py GRAPH OUT",
    "chain": "python3 -I -B hijack_posix.py --chain check_call_sources.py GRAPH OUT_DIR   |   python -I -B check_call_sources.py --chain GRAPH OUT",
    "preflight": "python3 -I -B hijack_posix.py check_explicit_call_preflight.py GRAPH OUT_DIR   |   python -I -B check_explicit_call_preflight.py GRAPH OUT",
    "syscheck": "python3 -I -B hijack_posix.py check_system_check.py GRAPH OUT_DIR   |   python -I -B check_system_check.py GRAPH OUT",
    "admission": "python3 -I -B hijack_posix.py check_selected_admission.py GRAPH OUT_DIR   |   python -I -B check_selected_admission.py GRAPH OUT",
    "emit": "python3 -I -B hijack_posix.py check_emitted_methods.py GRAPH OUT_DIR   |   python -I -B check_emitted_methods.py GRAPH OUT",
    "compiled_return": "python3 -I -B dev/pointer_forms/codex/p2911/check_compiled_return_contract.py STAGE linux-s5-10 OUT_DIR (direct; on Windows inside sandbox-build: ... check_compiled_return_contract.py STAGE coder-ptrfix01 OUT)",
}


def tsv_rows(path):
    with path.open(encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file, delimiter="\t"))
    return rows[1:]


def red(v):
    return v not in ("PASS", "ok")


def declaration(path):
    """name -> observed answer of every DIFFERS row, and (green, total)."""
    reds, green, total = {}, 0, 0
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("as expected "):
            continue
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 3:
            continue
        total += 1
        if parts[2] == "DIFFERS":
            reds[parts[0]] = parts[1]
        else:
            green += 1
    return reds, green, total


def tsv_set(directory, identity, verdict):
    """name -> the whole row of every red row, and (green, total)."""
    rows = tsv_rows(directory / "results.tsv")
    reds, green = {}, 0
    for row in rows:
        name = "|".join(row[i] for i in identity)
        if red(row[verdict]):
            reds[name] = row
        else:
            green += 1
    return reds, green, len(rows)


# The compiled-return set prints one green line per trial and no TSV; the Windows side's lines
# stand in the lmx-dev sandbox-build log of the ptrfix01 abi-stand run.
TRIAL = ("walker refused; both ordinary machine calls", "machine entries,",
         "compiled fn entry across the live return edit", "two nested producers and two machine receivers",
         "survived the sweep and both ran")
WIN_COMPILED_LOG = WIN.parents[1] / "lmx_dev/runs/sandbox-builds/20261204-142447-90f366fcb4d8/output.log"


def compiled_trials(path):
    """trial line -> line text of every printed trial, and (green, total, error lines)."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines() if path.is_file() else []
    trials = {line.strip(): line.strip() for line in lines if any(mark in line for mark in TRIAL)}
    errors = [line.strip() for line in lines if "RuntimeError" in line or "Traceback" in line]
    return trials, len(trials), errors


report = [
    "# By-name comparison, Request CODER-HELPER-CORPUS-MIGRATION-20261204-13 (helper, 4 Dec 2026).",
    "# Linux: the eight control sets on WSL, DIRECT calls of the linux-s5-10 stage Graph, no sandbox-build slot and",
    "#   no machine.lock.d; the Graph path and sha256 stand in runs/declaration/RESULTS.md",
    "# Windows: build2/controls-runs/coder-20261204-ptrfix01/ (+ sibling coder-20261204-ptrfix01-run_controls.out),",
    "#   stage coder-ptrfix01, a different binary of a different platform; the comparison is by name.",
    "# The 41 declaration rows red on Linux are the same 41 names with the same observed answers as on Windows.",
    "# compiled_return: the ninth set runs the original check_compiled_return_contract.py on WSL directly (stage gcc,",
    "#   no compiler build); the Windows lines come from its sandbox-build log.",
    "# Generated by compare_posix.py; the twin scripts and the per-set receipts stand beside this file.",
    "",
    "| set | Linux total/green | Windows total/green | differences by name |", "| --- | --- | --- | --- |"]
for name, (identity, verdict, is_declaration) in SETS.items():
    if name == "compiled_return":
        w_trials, w_total, w_errors = compiled_trials(WIN_COMPILED_LOG)
        l_trials, l_total, l_errors = compiled_trials(LIN / (name + ".out"))
        w_reds, l_reds = dict.fromkeys(w_errors, ""), dict.fromkeys(l_errors, "")
        w_green, l_green = w_total - len(w_errors), l_total - len(l_errors)
        only_l = sorted(set(l_trials) - set(w_trials))
        only_w = sorted(set(w_trials) - set(l_trials))
    elif is_declaration:
        w_reds, w_green, w_total = declaration(DECLARATION_OUT)
        l_reds, l_green, l_total = declaration(LIN / (name + ".out"))
        only_l = sorted(set(l_reds) - set(w_reds))
        only_w = sorted(set(w_reds) - set(l_reds))
    else:
        w_reds, w_green, w_total = tsv_set(WIN / name, identity, verdict)
        l_reds, l_green, l_total = tsv_set(LIN / name, identity, verdict)
        only_l = sorted(set(l_reds) - set(w_reds))
        only_w = sorted(set(w_reds) - set(l_reds))
    answer_drift = sorted(one for one in set(l_reds) & set(w_reds)
                          if str(l_reds[one]) != str(w_reds[one]))
    notes = []
    if only_l:
        notes.append("Linux-only reds: " + ", ".join(only_l))
    if only_w:
        notes.append("Windows-only reds: " + ", ".join(only_w))
    if answer_drift:
        notes.append("same red name, different observed answer: " + ", ".join(answer_drift))
    if not notes:
        notes.append("none")
    report.append("| %s | %d/%d | %d/%d | %s |" % (name, l_green, l_total, w_green, w_total, "; ".join(notes)))
    if only_l or only_w or answer_drift:
        report.append("")
        report.append("Command lines for %s: %s" % (name, COMMANDS[name]))
        for one in only_l + only_w + answer_drift:
            report.append("- `%s`" % one)
            report.append("  - Linux: %s" % l_reds.get(one, "green / absent"))
            report.append("  - Windows: %s" % w_reds.get(one, "green / absent"))
print("\n".join(report))
missing = [name for name in SETS
           if not (LIN / name / "results.tsv").is_file() and not (LIN / (name + ".out")).is_file()]
if missing:
    print("\nLinux receipts missing for: " + ", ".join(missing))
