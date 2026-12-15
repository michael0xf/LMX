# The ledger of the bounded forms (`p0 FILE boundaries`) of two Graph producers over every case of the parser corpus:
# case by case, row by row. A row is the same when its kind, its route and its five offsets are equal; the label of
# `how` may pass from PRE_SCAN to RETURNED and never back, and only for a round form read in a context of the loop.
# A case whose rows differ otherwise, or whose number of rows differs, is printed. Working tool of coder (2026-11-28).
#   python -I bounds_diff.py GRAPH_BEFORE GRAPH_AFTER CORPUS_DIR EXPECTATIONS_JSON
import json
import os
import re
import subprocess
import sys

ROW = re.compile(r"^(ROUND|SQUARE|MIX) (LOOP|DOCUMENT|ATOM|DESIGNATOR|STRING|NONE) (PRE_SCAN|RETURNED) (\d+) (\d+) (\d+) (\d+) (\d+)$")
TOTAL = re.compile(r"^BOUNDARIES rows (\d+)$")


def ledger(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, "boundaries"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    rows = []
    total = None
    for line in done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n"):
        found = ROW.match(line)
        if found:
            rows.append(found.groups())
            continue
        found = TOTAL.match(line)
        if found:
            total = int(found.group(1))
    return done.returncode, rows, total


def main():
    before, after, corpus, expectations = sys.argv[1:5]
    wanted = {entry["path"].split("/")[-1] for entry in json.load(open(expectations, encoding="utf-8"))}
    cases = same_cases = 0
    rows = labelled = changed_cases = 0
    totals = unparsed = 0
    bad = 0
    kinds = {}
    for name in sorted(n for n in os.listdir(corpus) if n.endswith(".lmx") and n in wanted):
        path = os.path.join(corpus, name)
        cases += 1
        ra, rb = ledger(before, path), ledger(after, path)
        if ra[0] != rb[0] or ra[2] != rb[2] or len(ra[1]) != len(rb[1]):
            bad += 1
            print("ROWS DIFFER", name, "exit", ra[0], rb[0], "rows", ra[2], rb[2])
            continue
        if ra[2] is not None:
            totals += ra[2]
            if len(ra[1]) != ra[2]:
                unparsed += 1
                if unparsed <= 5:
                    print("ROWS NOT READ", name, "the summary says", ra[2], "and", len(ra[1]), "rows were read")
        moved = 0
        for x, y in zip(ra[1], rb[1]):
            rows += 1
            if x == y:
                continue
            if x[0:2] == y[0:2] and x[3:8] == y[3:8] and x[2] == "PRE_SCAN" and y[2] == "RETURNED" and y[0] == "ROUND" and y[1] == "LOOP":
                labelled += 1
                moved += 1
                kinds[y[0] + " " + y[1]] = kinds.get(y[0] + " " + y[1], 0) + 1
                continue
            bad += 1
            print("ROW DIFFERS", name, " ".join(x), "|", " ".join(y))
        if moved:
            changed_cases += 1
        else:
            same_cases += 1
    print("BOUNDSDIFF cases %d | rows read %d | sum of the summaries %d (cases with rows not read %d) | rows with the label PRE_SCAN -> RETURNED %d in %d cases | cases with every row equal %d | bad %d"
          % (cases, rows, totals, unparsed, labelled, changed_cases, same_cases, bad))


if __name__ == "__main__":
    main()
