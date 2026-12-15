# The late files of step 7 of A4: the sources that Codex's commit b86eee687 (10:33) added under the five roots after
# the corpus of the graph step was fixed (the tree of the second pass, 09:32, `graph2-part2.out`). Codex stopped their
# reading (LMX-A4-STEP7-LATE-TOPUP-BOUND-20261129-03). This receipt counts exactly what of them was read, by class, and
# names the unread ones by folder with their lines; it compares nothing anew.
#   python -I a4_graph2_late.py GRAPH2_TSV FIXED_COUNT ROOT [ROOT ...]
# FIXED_COUNT is the number of sources of the fixed corpus (the `files` of graph2-part2.out): the first FIXED_COUNT
# distinct paths of the TSV, in the order they were written, are that corpus; every later path is a late one.
import collections
import io
import os
import sys

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
LINES_FULL = 2000


def main():
    tsv, fixed_count = sys.argv[1], int(sys.argv[2])
    roots = sys.argv[3:]
    with io.open(tsv, encoding="utf-8") as handle:
        rows = [item.rstrip("\n").split("\t") for item in handle.readlines()[1:] if item.strip()]
    order = []
    by_path = collections.OrderedDict()
    for cells in rows:
        if cells[8] not in by_path:
            by_path[cells[8]] = []
            order.append(cells[8])
        by_path[cells[8]].append(cells)
    fixed = set(order[:fixed_count])
    late = order[fixed_count:]
    tree = []
    for root in roots:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    tree.append(os.path.join(folder, name).replace(os.sep, "/"))
    unread = [path for path in sorted(tree) if path not in by_path]
    classes = collections.Counter()
    complete = 0
    for path in late:
        cells_of = by_path[path]
        nlines = int(cells_of[0][0])
        modes = {cells[2] for cells in cells_of}
        want = {"lines", "chunk"} if nlines <= LINES_FULL else {"chunk", "offsets"}
        whole = want <= modes
        complete += 1 if whole else 0
        for cells in cells_of:
            classes[(cells[2], cells[6])] += 1
        print("LATE %s | lines %d | %s | %s" % (path[-90:], nlines, " ".join("%s:%s:%s" % (c[2], c[3], c[6]) for c in cells_of),
                                              "complete" if whole else "partial (stopped)"))
    print("A4-GRAPH2-LATE fixed corpus %d | late sources in the TSV %d (complete %d) | sources of the tree now %d | unread %d"
          % (len(fixed), len(late), complete, len(tree), len(unread)))
    for (mode, verdict), count in sorted(classes.items()):
        print("A4-GRAPH2-LATE runs %s %s: %d" % (mode, verdict, count))
    folders = collections.Counter()
    lines = collections.Counter()
    for path in unread:
        key = "/".join(path.split("/")[3:6])
        folders[key] += 1
        with open(path, "rb") as handle:
            lines[key] += handle.read().count(b"\n")
    for key, count in folders.most_common():
        print("A4-GRAPH2-UNREAD %s: sources %d, lines %d" % (key, count, lines[key]))
    print("A4-GRAPH2-LATE-END")
    return 0


if __name__ == "__main__":
    sys.exit(main())
