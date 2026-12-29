# names_below_verify.py (haiku, 29 December 2026): for each moved copy in names-below/moved/, compares it with the repository file it came from:
# the multiset of lines must be equal (a move only changes order: no line added, lost or changed), and it prints the number of lines whose position changed
# and the report's rows (moved yes/no). Reads the repository files and the copies; writes nothing.
import collections
import os
import sys

REPO = r"C:\Nyasha_Planet\LMX"
MOVED = r"C:\Nyasha_Planet\LMX\dev\k3-work\haiku\names-below\moved"


def read_lines(p):
    with open(p, encoding="utf-8", errors="surrogateescape", newline="") as f:
        return f.read().split("\n")


def main():
    bad = 0
    total = 0
    for root, _, files in os.walk(MOVED):
        for name in files:
            if name.endswith(".report.tsv"):
                continue
            copy = os.path.join(root, name)
            rel = os.path.relpath(copy, MOVED).replace("\\", "/")
            orig = os.path.join(REPO, rel.replace("/", os.sep))
            total += 1
            if not os.path.isfile(orig):
                print("NO ORIGINAL", rel)
                bad += 1
                continue
            a = read_lines(orig)
            b = read_lines(copy)
            ca, cb = collections.Counter(a), collections.Counter(b)
            same_set = ca == cb
            moved_pos = sum(1 for x, y in zip(a, b) if x != y)
            rp = copy + ".report.tsv"
            counts = collections.Counter()
            if os.path.isfile(rp):
                with open(rp, encoding="utf-8", errors="replace") as f:
                    for line in f:
                        p = line.rstrip("\n").split("\t")
                        if len(p) >= 3:
                            counts[p[2].strip()] += 1
            status = "OK" if same_set else "LINES DIFFER"
            if not same_set:
                bad += 1
            print("%-12s %-70s lines %d/%d positions changed %d report %s" % (status, rel, len(a), len(b), moved_pos, dict(counts) if counts else "none"))
    print("files:", total, "not equal in lines:", bad)


if __name__ == "__main__":
    sys.exit(main())
