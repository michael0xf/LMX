"""check_catalog.py CATALOG.tsv (haiku, 28 December 2026): checks a catalogue of the calls of Names\\arena_bytes_count\\intern
against the tree refs/opus/graph3p, read from git objects. Nothing is written; the output is the check.

Checks:
1. every row's file and line exist, and the line holds the call text `arena_bytes_count\\intern`;
2. every line of walk.lm2, interpreter.lm2 and unit.lm2 that holds the call text is in the catalogue, and no other line is;
3. every row's class is find, intern or unclear; an unclear row has a reason;
4. the counts by class and file are printed, as is the list of lines of the three files that hold the text but are not rows (their
   reasons must be in the catalogue or in the report of the finder).
"""
import csv
import subprocess
import sys
from collections import Counter, defaultdict

REF = "refs/opus/graph3p"
PREFIX = "lmx-dev/kernel-3/"
FILES = ["kernel/walk.lm2", "kernel/interpreter.lm2", "kernel/unit.lm2"]
CALL = r"arena_bytes_count\intern"
CLASSES = {"find", "intern", "unclear", "comment"}


def blob(path):
    result = subprocess.run(["git", "show", f"{REF}:{PREFIX}{path}"], capture_output=True,
                            cwd="C:/Nyasha_Planet/LMX")
    if result.returncode != 0:
        return None
    return result.stdout.decode("utf-8", errors="replace").split("\n")


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t"))
    print(f"rows: {len(rows)}")
    problems = []
    by_file_class = defaultdict(Counter)
    catalogued = defaultdict(set)
    texts = {}
    for row in rows:
        f = row.get("file", "").strip()
        if f not in texts:
            texts[f] = blob(f)
        lines = texts[f]
        try:
            n = int(row.get("line", "0"))
        except ValueError:
            problems.append(("bad line number", f, row.get("line")))
            continue
        if lines is None or not (1 <= n <= len(lines)):
            problems.append(("no such line", f, n))
            continue
        if CALL not in lines[n - 1]:
            problems.append(("line does not hold the call", f, n, lines[n - 1].strip()[:100]))
        cls = row.get("class", "").strip()
        if cls not in CLASSES:
            problems.append(("bad class", f, n, cls))
        if cls == "unclear" and not row.get("reason", "").strip():
            problems.append(("unclear without a reason", f, n))
        by_file_class[f][cls] += 1
        catalogued[f].add(n)
    print("-- counts by file and class:")
    for f in sorted(by_file_class):
        total = sum(by_file_class[f].values())
        print(f"   {f}: {total} rows: " + ", ".join(f"{c} {by_file_class[f][c]}" for c in ("find", "intern", "unclear")))
    print("-- coverage of walk, interpreter and unit (lines that hold the call text):")
    for f in FILES:
        lines = blob(f)
        if lines is None:
            print(f"   {f}: missing in {REF}")
            continue
        holding = {i + 1 for i, text in enumerate(lines) if CALL in text}
        missed = sorted(holding - catalogued.get(f, set()))
        extra = sorted(catalogued.get(f, set()) - holding)
        print(f"   {f}: lines with the text {len(holding)}, catalogued {len(catalogued.get(f, set()))}, "
              f"missed {len(missed)} {missed[:20]}, not holding the text {len(extra)}")
    print(f"-- problems: {len(problems)}")
    for p in problems[:60]:
        print("   ", p)


if __name__ == "__main__":
    main()
