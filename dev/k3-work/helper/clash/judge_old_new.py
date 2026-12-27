#!/usr/bin/env python3
# judge_old_new.py (helper, 27 December 2026): the closure of every row of the acceptance table, by the old way (the 225 base's case_closure.py: names only,
# no field, dot, kernel or clash rules) and by the new way (the preparation program of the table, fed the same inputs prepare_case.sh feeds it). WSL, one
# process; the program runs one at a time (light). Writes rows.tsv (one line per row) and summary.txt into the output folder.
#
# usage: python3 -B judge_old_new.py <native folder> <case_closure.py of the base> <program> <output folder> [<rows-limit>]
import csv
import importlib.util
import os
import subprocess
import sys

sys.dont_write_bytecode = True
native, rule_path, program, out = sys.argv[1:5]
limit = int(sys.argv[5]) if len(sys.argv) > 5 else None
K3 = os.path.join(native, "lmx-dev", "kernel-3")
KERNEL = os.path.join(K3, "kernel")
VENDOR = os.path.join(native, "third_party", "lmx_c99_compact", "vendor")
LIBS = os.path.join(native, "lmx-dev", "libraries")
ROWSDIR = os.path.join(out, "rows-files")
os.makedirs(ROWSDIR, exist_ok=True)

spec = importlib.util.spec_from_file_location("case_closure_base", rule_path)
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)

cache = {}


def old_closure(folder, first, library):
    key = (folder, library)
    if key not in cache:
        cache[key] = rule.tables(folder, library)
    names, defines, own, inner = cache[key]
    return sorted(rule.closure(folder, first, library, read=(names, defines, own, inner)))


def new_closure(folder, first, library, packages, rows_path):
    lines = [folder, first, library or "-", rows_path if packages else "-", "linux", VENDOR, KERNEL, str(len(packages))]
    for pkg in packages:
        lines.append(os.path.join(LIBS, pkg))
        lines.append(pkg)
    data = "\n".join(lines) + "\n"
    try:
        proc = subprocess.run([program], input=data, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    words = (proc.stderr.strip().splitlines() or [""])[0][:300]
    names = sorted(x for x in proc.stdout.splitlines() if x)
    return (names if proc.returncode == 0 else None), (proc.returncode, words)


rows = []
with open(os.path.join(native, "tools", "lmx_dev", "acceptance_cases.tsv"), encoding="utf-8", errors="replace") as handle:
    for number, line in enumerate(handle, 1):
        line = line.rstrip("\r\n")
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t") + ["", "", "", ""]
        rows.append((number, cols[0], cols[1], cols[2], cols[4]))
if limit is not None:
    rows = rows[:limit]

results = []
for number, case, test_file, entry, note in rows:
    test = os.path.normpath(os.path.join(K3, "tests", test_file))
    if not test_file or not os.path.isfile(test):
        results.append([number, case, test_file, "missing", "", "", "", ""])
        continue
    folder = os.path.dirname(test)
    first = os.path.basename(test)
    library = None
    if os.path.basename(os.path.dirname(os.path.dirname(folder))) == "libraries" and os.path.basename(folder) == "tests":
        library = os.path.dirname(folder)
    packages = []
    if note.startswith("packages:"):
        packages = note.split(":", 1)[1].split(";")[0].split()
        if library and os.path.basename(library) in packages:
            library = None
    old = old_closure(folder, first, library)
    rows_path = os.path.join(ROWSDIR, "%04d.packages" % number)
    new, info = new_closure(folder, first, library, packages, rows_path)
    rel = os.path.relpath(folder, K3).replace("\\", "/")
    if new is None:
        status = "refused"
        results.append([number, case, test_file, status, " ".join(old), "", rel, "rc %s: %s" % info])
    elif new == old:
        results.append([number, case, test_file, "same", " ".join(old), " ".join(new), rel, ""])
    else:
        added = sorted(set(new) - set(old))
        dropped = sorted(set(old) - set(new))
        status = "different"
        results.append([number, case, test_file, status, " ".join(old), " ".join(new), rel,
                        "added: %s; dropped: %s" % (" ".join(added), " ".join(dropped))])

with open(os.path.join(out, "rows.tsv"), "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["row", "case", "test file", "status", "old (base's python rule)", "new (LMX program)", "folder", "difference or words"])
    writer.writerows(results)

counts = {}
for r in results:
    counts[r[3]] = counts.get(r[3], 0) + 1
with open(os.path.join(out, "summary.txt"), "w", encoding="utf-8") as handle:
    handle.write("rows %d: %s\n" % (len(results), ", ".join("%s %d" % (k, v) for k, v in sorted(counts.items()))))
    handle.write("different rows (case, added, dropped):\n")
    for r in results:
        if r[3] == "different":
            handle.write("  %s (%s): %s\n" % (r[1], r[2], r[7]))
    handle.write("refused rows (case, words):\n")
    for r in results:
        if r[3] == "refused":
            handle.write("  %s (%s): %s\n" % (r[1], r[2], r[7]))
print(open(os.path.join(out, "summary.txt"), encoding="utf-8").read())
