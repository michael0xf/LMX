#!/usr/bin/env python3
"""edges_report.py (helper, 23 December 2026): the callers of the functions named, by count and per cell, from the edge counts
that the counting build of instrument_edges.py writes.

usage: edges_report.py EDGES CELLS TARGET [TARGET ...]

EDGES: lines `caller callee count`. CELLS: the distinct cells that the same run read (the run's count of cells).
For each target: its calls and the calls per cell; its five biggest callers by count, with their share and per cell; and for
each of those callers, its own five biggest callers (the second level), by count and per cell.
"""
import collections
import os
import sys


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    edges_path, cells = sys.argv[1], int(sys.argv[2])
    targets = sys.argv[3:]
    if cells <= 0:
        raise SystemExit("no cells counted by the run: no per-cell figures")
    by_callee = collections.defaultdict(list)
    with open(edges_path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) != 3:
                continue
            caller, callee, count = parts[0], parts[1], int(parts[2])
            by_callee[callee].append((count, caller))
    print("cells read by the run: %d" % cells)
    for t in targets:
        rows = sorted(by_callee.get(t, []), reverse=True)
        total = sum(count for count, _ in rows)
        print("%s: calls %d, per cell %.2f" % (t, total, total / cells))
        top = int(os.environ.get("TOP", "5"))
        for count, caller in rows[:top]:
            print("    from %s: %d (%.1f %%), per cell %.2f" % (caller, count, 100.0 * count / total, count / cells))
            for count2, caller2 in sorted(by_callee.get(caller, []), reverse=True)[:5]:
                print("        from %s: %d, per cell %.2f" % (caller2, count2, count2 / cells))
        print()


if __name__ == "__main__":
    main()
