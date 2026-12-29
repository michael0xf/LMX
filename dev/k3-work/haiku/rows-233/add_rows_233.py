#!/usr/bin/env python3
# add_rows_233.py TREE  (haiku, 29 December 2026; opus's order: the acceptance rows of 233 in one table and one script; no program is run here)
#
# Reads the table of the tree TREE/tools/lmx_dev/acceptance_cases.tsv (the 232 table) and the manifest ROWS-233.tsv next to this file,
# copies each row's program file into TREE/lmx-dev/kernel-3/<dest>/ and writes the table with the new rows appended.
#
# Manifest columns (tab-separated, header first): part, case, source, dest, test_file, entry, expected, note
#   source  path of the program file in the repository (relative to the repository root)
#   dest    programs or tests (the folder under TREE/lmx-dev/kernel-3)
#   test_file  the file name the table names; it is copied under that name
#
# Refuses, and then writes nothing (all or nothing):
#   a case name that the table already has;
#   a case name that the manifest gives twice (a doubled row);
#   a test file that already exists in the destination with another text;
#   a row whose source file is missing.
# Prints: rows before, the rows added by each part, rows after.

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
MANIFEST = os.path.join(HERE, "ROWS-233.tsv")
COLUMNS = ["part", "case", "source", "dest", "test_file", "entry", "expected", "note"]


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def read_table(path):
    rows, names, before = [], set(), 0
    with open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    for line in lines:
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.split("\t")
        names.add(cols[0])
        before += 1
    return raw, nl, names, before


def read_manifest(path):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        header = None
        for line in f:
            line = line.rstrip("\r\n")
            if not line.strip() or line.startswith("#"):
                continue
            cols = line.split("\t")
            if header is None:
                header = cols
                if header != COLUMNS:
                    raise SystemExit("manifest header is not %s" % "\t".join(COLUMNS))
                continue
            if len(cols) != len(COLUMNS):
                raise SystemExit("manifest row with %d fields: %s" % (len(cols), line[:120]))
            rows.append(dict(zip(COLUMNS, cols)))
    return rows


def main(argv):
    if len(argv) != 2:
        print("usage: python add_rows_233.py TREE")
        return 2
    tree = os.path.abspath(argv[1])
    table_path = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
    if not os.path.isfile(table_path):
        print("no table in the tree:", table_path)
        return 3
    raw, nl, names, before = read_table(table_path)
    manifest = read_manifest(MANIFEST)
    refusals = []
    seen = {}
    plan = []
    per_part = {}
    for row in manifest:
        case = row["case"]
        part = row["part"]
        if case in seen:
            refusals.append("doubled row: %s (parts %s and %s)" % (case, seen[case], part))
            continue
        seen[case] = part
        if case in names:
            refusals.append("the table already has the case %s" % case)
            continue
        if row["dest"] not in ("programs", "tests"):
            refusals.append("bad dest for %s: %s" % (case, row["dest"]))
            continue
        src = os.path.join(REPO, row["source"].replace("/", os.sep))
        if not os.path.isfile(src):
            refusals.append("source missing for %s: %s" % (case, row["source"]))
            continue
        dst_dir = os.path.join(tree, "lmx-dev", "kernel-3", row["dest"])
        dst = os.path.join(dst_dir, row["test_file"])
        if os.path.isfile(dst):
            if digest(dst) != digest(src):
                refusals.append("name %s is in %s with another text (from %s)" % (row["test_file"], row["dest"], case))
                continue
            copy = False
        else:
            copy = True
        plan.append((row, src, dst, copy))
        per_part[part] = per_part.get(part, 0) + 1
    print("rows before: %d" % before)
    if refusals:
        print("REFUSED, nothing written (%d):" % len(refusals))
        for r in refusals:
            print("  " + r)
        return 1
    for row, src, dst, copy in plan:
        if copy:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
    body = raw.rstrip("\r\n")
    add = ["# 233 rows added by add_rows_233.py from ROWS-233.tsv (haiku, 29 December 2026)"]
    for row, src, dst, copy in plan:
        add.append("\t".join([row["case"], row["test_file"], row["entry"], row["expected"], row["note"]]))
    out = body + nl + nl.join(add) + nl
    with open(table_path, "w", encoding="utf-8", newline="") as f:
        f.write(out)
    for part in sorted(per_part):
        print("added by %s: %d" % (part, per_part[part]))
    print("rows after: %d" % (before + len(plan)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
