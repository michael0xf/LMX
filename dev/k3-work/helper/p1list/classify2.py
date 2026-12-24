#!/usr/bin/env python3
# helper, 24 December 2026: the final classes of the program-only start over the acceptance of join188.
# Reads summary.tsv (p1-all.sh) and the acceptance's cases.tsv and results.tsv; writes classes.tsv (one row per case).
# Mapping of the expected exit: a number is the exit; "abort" is 134 (SIGABRT); "refused:N" and "two:..." are not a plain exit;
# a "two:" case runs two programs, only the first is run by the copy. The rows whose cause is read from the program's source
# are marked with the reason in the note column (checked by hand from their outputs and sources, 24 December).
# An aborted run whose message names a method: the module is "program" when the case's own source defines it (a line `Module:` at
# the start of the line in sources/test/<file>), else "kernel-or-unknown". A message that names no method is "no-name".
import csv
import os
import re
import sys
from collections import Counter

RUN = sys.argv[1] if len(sys.argv) > 1 else "/tmp/k3-helper-p1list"
ACC = "/tmp/k3-coder-fast-j188/generations/acceptance"

cases = {}
with open(os.path.join(ACC, "cases.tsv"), encoding="utf-8", errors="replace") as f:
    for row in csv.reader(f, delimiter="\t"):
        if row:
            cases[row[0]] = row
results = {}
with open(os.path.join(ACC, "results.tsv"), encoding="utf-8", errors="replace") as f:
    for row in csv.reader(f, delimiter="\t"):
        if row:
            results[row[0]] = row[1] if len(row) > 1 else ""

NO_PLACE = re.compile(r"the graph holds no place for the input (\S*) of the method (\S*)")

HAND = {
    "collect_waits": ("exit-differs", "copy exits 2, the acceptance 0: cause not examined"),
    "memory": ("fails-as-acceptance", "the acceptance also FAILs: exit 137"),
    "graph_copy_bytes": ("two-build-first-only", "a two-build case: the copy runs the first program only"),
    "refused_rows_c": ("needs-sys-translate", "the rows are answered by sys.translate (the kernel's translator)"),
    "refused_rows_d": ("needs-sys-translate", "the rows are answered by sys.translate (the kernel's translator)"),
    "refused_rows_e": ("needs-sys-translate", "the rows are answered by sys.translate (the kernel's translator)"),
    "refused_rows_f": ("needs-sys-translate", "the rows are answered by sys.translate (the kernel's translator)"),
    "refused_rows_g": ("needs-sys-translate", "the rows are answered by sys.translate (the kernel's translator)"),
    "translate_asked": ("needs-sys-translate", "sys.translate asked by a running program; exit 1 against 0"),
    "refused_test_override": ("refusal-by-kernel-check", "the refusal (exit 16) is the kernel's check of a call, not in the copy"),
    "refused_test_two_calls": ("refusal-by-kernel-check", "the refusal (exit 16) is the kernel's check of a call, not in the copy"),
    "service_text": ("reads-tree-files", "the service of text reads the tree's sources by path; output differs"),
    "exchange_loop": ("timing-output", "the output holds microseconds: not comparable"),
}

rows = []
with open(os.path.join(RUN, "summary.tsv"), encoding="utf-8", errors="replace") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        case = r["case"]
        row = cases.get(case, [])
        exp_raw = row[3] if len(row) > 3 else ""
        if exp_raw == "abort":
            exp = "134"
        else:
            exp = exp_raw
        err = ""
        p = os.path.join(RUN, case, "run.err")
        if os.path.exists(p):
            with open(p, encoding="utf-8", errors="replace") as g:
                err = g.read()
        module, method, input_name, source_defines = "", "", "", ""
        m = NO_PLACE.search(err)
        if m:
            # the message is followed on the same line by the monitor's own "timeout:" text: that is not part of the name
            input_name = re.sub(r"timeout:$", "", m.group(1))
            method = re.sub(r"timeout:$", "", m.group(2))
            module = re.split(r"[\\/]", method)[0] if method else ""
        note = ""
        if r["status"] == "no-product":
            cls = "no-product"
        elif r["status"] == "compile 1":
            cls = "compile-refused-as-expected" if results.get(case, "").startswith("PASS") else "compile-refused"
        elif m and not method:
            cls = "omitted-input-no-name"
        elif m:
            src = os.path.join(ACC, case, "sources", "test", row[1]) if len(row) > 1 else ""
            defined = False
            if src and os.path.exists(src):
                with open(src, encoding="utf-8", errors="replace") as g:
                    defined = re.search(r"^" + re.escape(module) + r":", g.read(), re.M) is not None
            cls = "omitted-input-program-method" if defined else "omitted-input-kernel-method"
        elif case in HAND:
            cls, note = HAND[case]
        elif r["exit"] == exp and r["same_output"] == "yes":
            cls = "runs-as-acceptance"
        elif r["exit"] == exp:
            cls = "same-exit-other-output"
        else:
            cls = "exit-differs"
        rows.append({
            "case": case,
            "acceptance": results.get(case, ""),
            "expected": exp_raw,
            "copy_status": r["status"],
            "copy_exit": r["exit"],
            "same_output": r["same_output"],
            "class": cls,
            "method": method,
            "module": module,
            "input": input_name,
            "note": note,
            "first_error": (r["first_stderr"] or "")[:160],
        })

out = os.path.join(RUN, "classes.tsv")
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t")
    w.writeheader()
    w.writerows(rows)

print("classes (%d cases):" % len(rows))
for k, v in Counter(r["class"] for r in rows).most_common():
    print("  %4d  %s" % (v, k))
stops = [r for r in rows if r["class"].startswith("omitted-input")]
print("distinct methods named among the stops: %d" % len({r["method"] for r in stops if r["method"]}))
print("distinct inputs named among the stops: %d" % len({r["input"] for r in stops if r["input"]}))
print("top program methods:")
for k, v in Counter(r["method"] for r in stops if r["class"] == "omitted-input-program-method").most_common(12):
    print("  %4d  %s" % (v, k))
print("top kernel methods:")
for k, v in Counter(r["method"] for r in stops if r["class"] == "omitted-input-kernel-method").most_common(12):
    print("  %4d  %s" % (v, k))
