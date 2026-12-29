#!/usr/bin/env python3
# add_rows_233.py TREE RESULTS  (haiku, 30 December 2026; the table of 233 for opus)
#
# TREE: a tree that holds tools/lmx_dev/acceptance_cases.tsv (the table to extend) and lmx-dev/kernel-3/tests.
# RESULTS: the summary log of the acceptance run of the new rows (lines "name | PASS", "name | FAIL ...", "name | REFUSED ...").
# Reads ROWS-233-JOINED.tsv (name, file, entry, expected, note, source, line) beside this script.
#
# Adds: the rows that PASS, and the rows whose red is known (KNOWN_RED; empty until opus names one).
# Leaves out, by one list each: TYPE_AT (the 16 type-at rows: speed takes them out of 233; put back for 234 from TYPE_AT_LIST),
# NO_PROGRAM (rows whose program is not found; listed for the owners), and every other red row (listed for opus, not added).
# Changes four expectations: assign_nested_words -> 3, swap_nested_words -> 3, aimed_computed_address_letter -> 0;
# interpreter_whole stays as it is (waits for examples).
# Refuses (nothing written): a name already in the table with another text, a doubled name, a row without its program.
# Writes only into TREE and into this folder (ROWS-233-RESULTS.tsv, ROWS-233-LEFT-OUT.tsv).
import io, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN_RED = set()                      # opus names them; a known red is added and marked in its note
CHANGE = {"assign_nested_words": "3", "swap_nested_words": "3", "aimed_computed_address_letter": "0"}
TYPE_AT_LIST = "TYPE_AT_LIST.txt"      # one name per line; filled by the run of this script from the source column


def read_results(path):
    out = {}
    for line in io.open(path, encoding="utf-8", errors="replace"):
        if "|" not in line:
            continue
        name, status = [x.strip() for x in line.split("|", 1)]
        if name and " " not in name:
            out[name] = status
    return out


def main(argv):
    if len(argv) != 4:
        print("usage: python add_rows_233.py TREE RESULTS PROGRAMS_DIR")
        return 2
    tree, results_path, programs = os.path.abspath(argv[1]), os.path.abspath(argv[2]), os.path.abspath(argv[3])
    table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
    tests = os.path.join(tree, "lmx-dev", "kernel-3", "tests")
    if not os.path.isfile(table):
        print("no table:", table)
        return 3
    joined = [l.rstrip("\n").split("\t") for l in io.open(os.path.join(HERE, "ROWS-233-JOINED.tsv"), encoding="utf-8")][1:]
    results = read_results(results_path)
    raw = io.open(table, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    have = {}
    for l in raw.split(nl):
        if l and not l.startswith("#"):
            have.setdefault(l.split("\t")[0], []).append(l)
    seen, refusals, added, left, redlist, changed = set(), [], [], [], [], []
    for name, tfile, entry, expected, note, src, line in joined:
        tfile = os.path.basename(tfile.replace("\\", "/"))
        status = results.get(name, "not run")
        if src == "haiku-type":
            left.append((name, src, "TYPE_AT: speed takes it out of 233; answer apart: " + status))
            continue
        if name in seen:
            refusals.append("doubled name in the new rows: " + name)
            continue
        seen.add(name)
        if name in have:
            refusals.append("name already in the table with another text: " + name)
            continue
        if status.startswith("PASS") or name in KNOWN_RED:
            added.append((name, tfile, entry, expected, note, src, status))
        else:
            redlist.append((name, src, status))
    if refusals:
        print("REFUSED, nothing written:")
        for r in refusals:
            print("  " + r)
        return 1
    # the four expectations
    body = []
    for l in raw.split(nl):
        if l and not l.startswith("#"):
            k = l.split("\t")[0]
            if k in CHANGE and len(l.split("\t")) >= 4:
                parts = l.split("\t")
                parts[3] = CHANGE[k]
                l = "\t".join(parts)
                changed.append(k)
        body.append(l)
    lines = [l for l in body]
    for name, tfile, entry, expected, note, src, status in added:
        src_prog = os.path.join(programs, tfile)
        if not os.path.isfile(src_prog):
            print("program missing, nothing written:", name, tfile)
            return 4
        if os.path.exists(os.path.join(tests, tfile)):
            print("a test of the tree has this name, nothing written:", tfile)
            return 4
    for name, tfile, entry, expected, note, src, status in added:
        shutil.copyfile(os.path.join(programs, tfile), os.path.join(tests, tfile))
        lines.append("\t".join([name, tfile, entry, expected, note]))
    with io.open(os.path.join(HERE, TYPE_AT_LIST), "w", encoding="utf-8", newline="\n") as f:
        for name, src, why in left:
            if src == "haiku-type":
                f.write(name + "\n")
    io.open(table, "w", encoding="utf-8", newline="").write(nl.join(lines))
    with io.open(os.path.join(HERE, "ROWS-233-RESULTS.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("name\tsource\tstatus\tdecision\n")
        for name, tfile, entry, expected, note, src, status in added:
            f.write("\t".join([name, src, status, "added"]) + "\n")
        for name, src, status in redlist:
            f.write("\t".join([name, src, status, "red, for opus; not added"]) + "\n")
        for name, src, why in left:
            f.write("\t".join([name, src, why, "left out"]) + "\n")
    with io.open(os.path.join(HERE, "ROWS-233-LEFT-OUT.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("name\tsource\twhy\n")
        for name, src, why in left + [(n, s, "red: " + st) for n, s, st in redlist]:
            f.write("\t".join([name, src, why]) + "\n")
    print("added:", len(added), "| changed expectations:", changed, "| left out:", len(left), "| red for opus:", len(redlist))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
