#!/usr/bin/env python3
# closure_clash.py (helper, 26 December 2026): traces the closure of every row of the acceptance table with today's rule.
# The rule is the tree's own case_closure.py, imported as it is; no file is written beside it (sys.dont_write_bytecode).
#
# usage: python -B closure_clash.py <kernel-3 folder> <acceptance_cases.tsv> <case_closure.py> <output folder>
#
# A row is `case<TAB>test file<TAB>entry<TAB>expected exit<TAB>note`. The test file is read from <kernel-3>/tests/ (the path
# ../programs/x.lm2 resolves to <kernel-3>/programs/x.lm2). The folder of a row is the file's own folder, its first file the
# file's name; a library's test (a folder libraries/<name>/tests) also takes the library folder, as prepare_case.sh does, and
# a package named in the note (`packages: NAME;`) is left out of the library, as prepare_case.sh does.
#
# Every decision of the closure is written when it concerns a name that some file of the folder (or of the library) declares
# at its root. The labels:
#   TAKEN              the closure takes the owner: the first file by name that declares the name at its root
#   declared-by-first  the case's first file declares the name at its root (so no other file is needed for it)
#   inner-of-first     the first file declares the name under other heads (not a module of the root)
#   inner-of-user      the file that uses the name declares it under other heads
#   declared-by-taken  a file already taken declares the name at its root
#   owner-taken        the owner is already taken
# A clash is a TAKEN decision whose name has two or more declarers at the root of the folder (or the library): the case gets
# the owner by name order, silently. kernel_has = the name is declared at the root by a file of <kernel-3>/kernel.
import csv
import importlib.util
import os
import sys
from collections import Counter, defaultdict

sys.dont_write_bytecode = True

kernel3, table, rule_path, out = sys.argv[1:5]
spec = importlib.util.spec_from_file_location("case_closure_rule", rule_path)
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)

os.makedirs(out, exist_ok=True)
kern = os.path.normpath(os.path.join(kernel3, "kernel"))
_, _, kown, _ = rule.tables(kern)
kernel_roots = set()
for names_of_file in kown.values():
    kernel_roots |= names_of_file

cache = {}


def tables_of(folder, library):
    key = (folder, library)
    if key not in cache:
        cache[key] = rule.tables(folder, library)
    return cache[key]


def trace(folder, first, library):
    names, defines, own, inner = tables_of(folder, library)
    seen, stack = {first}, [first]
    decisions = []
    while stack:
        current = stack.pop()
        for module in (word for word in defines if word in names.get(current, ())):
            owner = defines[module]
            declarers = sorted(f for f in own if module in own[f])
            taken_now = (owner not in seen
                         and module not in inner.get(current, ())
                         and not any(module in own.get(t, ()) for t in seen))
            if taken_now:
                reason = "TAKEN"
                seen.add(owner)
                stack.append(owner)
            elif module in inner.get(current, ()):
                reason = "inner-of-first" if current == first else "inner-of-user"
            elif module in own.get(first, ()):
                reason = "declared-by-first"
            elif any(module in own.get(t, ()) for t in seen):
                reason = "declared-by-taken"
            else:
                reason = "owner-taken"
            decisions.append((current, module, declarers, owner, reason))
    return seen, decisions, names, defines, own, inner


rows = []
with open(table, encoding="utf-8", errors="replace") as handle:
    for number, line in enumerate(handle, 1):
        line = line.rstrip("\r\n")
        if not line or line.startswith("#"):
            continue
        cols = line.split("\t") + ["", "", "", ""]
        rows.append((number, cols[0], cols[1], cols[2], cols[4]))

row_out, dec_out = [], []
reasons = Counter()
clash_rows, clash_firsts, clash_names, clash_pairs = set(), set(), set(), set()
taken_rows, taken_kernel_rows = set(), set()
taken_total = taken_kernel = taken_on_own = mismatch = 0
per_folder = Counter()
named = []

for number, case, test_file, entry, note in rows:
    test = os.path.normpath(os.path.join(kernel3, "tests", test_file))
    if not test_file or not os.path.isfile(test):
        row_out.append([number, case, test_file, "missing", "", "", "", ""])
        continue
    folder = os.path.dirname(test)
    first = os.path.basename(test)
    if folder == kern:
        row_out.append([number, case, test_file, "kernel-folder (no closure)", "", "", "", ""])
        continue
    library = None
    if os.path.basename(os.path.dirname(os.path.dirname(folder))) == "libraries" and os.path.basename(folder) == "tests":
        library = os.path.dirname(folder)
    if note.startswith("packages:"):
        packages = note.split(":", 1)[1].split(";")[0].split()
        if library and os.path.basename(library) in packages:
            library = None
    rel = os.path.relpath(folder, kernel3).replace("\\", "/")
    seen, decisions, names, defines, own, inner = trace(folder, first, library)
    ref = rule.closure(folder, first, library, read=(names, defines, own, inner))
    if sorted(seen) != sorted(ref):
        mismatch += 1
    per_folder[rel.split("/")[-1] if rel.endswith(("tests", "programs")) else rel] += 1
    taken_here = [d for d in decisions if d[4] == "TAKEN"]
    clash_here = [d for d in taken_here if len(d[2]) >= 2]
    for current, module, declarers, owner, reason in decisions:
        reasons[reason] += 1
        kernel_has = module in kernel_roots
        dec_out.append([number, case, test_file, rel, first, library or "-", current, module,
                        ";".join(declarers), len(declarers), owner, reason, "yes" if kernel_has else "no"])
        if reason == "TAKEN":
            taken_total += 1
            taken_rows.add(number)
            if kernel_has:
                taken_kernel += 1
                taken_kernel_rows.add(number)
            if module in own.get(first, ()) or module in inner.get(first, ()):
                taken_on_own += 1
            if len(declarers) >= 2:
                clash_rows.add(number)
                clash_firsts.add(test)
                clash_names.add(module)
                clash_pairs.add((test, owner))
    if case in ("array_changed_by_address", "printer") or first in ("array_changed_by_address.lm2", "printer.lm2"):
        named.append((case, test_file, [(c, m, d, o, r) for c, m, d, o, r in decisions]))
    row_out.append([number, case, test_file, rel, first, library or "-",
                    " ".join(sorted(seen)), "%d taken, %d clash" % (len(taken_here), len(clash_here))])

with open(os.path.join(out, "rows.tsv"), "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["row", "case", "test file", "folder", "first", "library", "closure", "taken and clashes"])
    writer.writerows(row_out)
with open(os.path.join(out, "decisions.tsv"), "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(["row", "case", "test file", "folder", "first", "library", "current file", "name",
                     "declarers", "n", "owner", "reason", "kernel_has"])
    writer.writerows(dec_out)

with open(os.path.join(out, "summary.txt"), "w", encoding="utf-8") as handle:
    def say(text=""):
        print(text)
        handle.write(text + "\n")
    say("closure_clash: rows %d, traced %d, missing %d, sanity mismatches with the rule's closure %d"
        % (len(rows), len(row_out) - sum(1 for r in row_out if r[3] == "missing"),
           sum(1 for r in row_out if r[3] == "missing"), mismatch))
    say("folders (rows per folder): " + ", ".join("%s %d" % kv for kv in sorted(per_folder.items())))
    say("decisions by reason: " + ", ".join("%s %d" % kv for kv in sorted(reasons.items())))
    say("rows with a TAKEN decision: %d; TAKEN decisions: %d" % (len(taken_rows), taken_total))
    say("CLASH rows (a TAKEN name with 2+ declarers): %d; distinct first files of clash rows: %d; distinct clash names: %d"
        % (len(clash_rows), len(clash_firsts), len(clash_names)))
    say("(first file, owner) pairs over clashes, i.e. the `with:` entries the first-line form needs: %d"
        % len(clash_pairs))
    say("TAKEN for a name the first file declares or holds under other heads (must be 0): %d" % taken_on_own)
    say("TAKEN for a name the kernel declares at its root: %d decisions in %d rows" % (taken_kernel, len(taken_kernel_rows)))
    say("")
    say("the named cases (array_changed_by_address, printer):")
    for case, test_file, decs in named:
        say("  %s (%s): %d decisions" % (case, test_file, len(decs)))
        for current, module, declarers, owner, reason in decs:
            say("    %-28s %-22s declarers=%-45s owner=%-26s %s"
                % (current, module, ";".join(declarers), owner, reason))
print("written to", out)
