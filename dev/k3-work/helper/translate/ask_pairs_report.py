#!/usr/bin/env python3
"""ask_pairs_report.py (helper, 24 December 2026): the repeated questions about a cell, by caller pair, from the dump of ask_pairs.py.

usage: ask_pairs_report.py BINARY DUMP [TOP]

BINARY is the instrumented binary (with its symbols: built with -g). A caller is a return address; it is named by the nearest symbol
at or below it, the way analyze.py names a sample (nm -n). The dump has the counts of the calls (fill, vtype, step), the asks and the
repeats, and one line per pair: previous caller, previous route, repeat caller, repeat route, same walk step, count.
Route 1 is a question by Graph_cell_asked_fill (the place); route 2 is a question by Records_value_type_of (the value of the cell).
"""
import bisect
import re
import subprocess
import sys
from collections import defaultdict


def load_symbols(binary):
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True).stdout.splitlines()
    syms = []
    for line in out:
        parts = line.split()
        if len(parts) == 3 and parts[1] in ("t", "T", "w", "W"):
            try:
                syms.append((int(parts[0], 16), parts[2]))
            except ValueError:
                pass
    syms.sort()
    return [a for a, _ in syms], [n for _, n in syms]


def short(name):
    name = re.sub(r"^l_", "", name)
    return re.sub(r"_[0-9a-f]{16}$", "", name)


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: ask_pairs_report.py BINARY DUMP [TOP]")
    binary, dump = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    addrs, names = load_symbols(binary)
    if not addrs:
        sys.exit("no symbols in %s (build with -g)" % binary)

    def name_of(address):
        i = bisect.bisect_right(addrs, address) - 1
        return short(names[i]) if i >= 0 else "?"

    calls = asks = repeats = repeats_same = unmapped = stored = cells = pairs_used = full = None
    pair_rows = []
    for line in open(dump, encoding="utf-8"):
        f = line.split()
        if not f:
            continue
        if f[0] == "calls":
            calls = {"fill": int(f[2]), "vtype": int(f[4]), "step": int(f[6])}
        elif f[0] == "asks":
            asks, repeats, repeats_same = int(f[1]), int(f[3]), int(f[5])
            stored, unmapped, cells, pairs_used, full = int(f[7]), int(f[9]), int(f[11]), int(f[13]), int(f[15])
        elif f[0] == "pair":
            pair_rows.append((int(f[1], 16), int(f[2]), int(f[3], 16), int(f[4]), int(f[5]), int(f[6])))

    total = sum(r[5] for r in pair_rows)
    print("calls (instrumented run): fill %d, vtype %d, step %d" % (calls["fill"], calls["vtype"], calls["step"]))
    print("asks of cells: %d (fill and mapped vtype); repeats: %d; repeats in the same walk step: %d" % (asks, repeats, repeats_same))
    print("vtype calls on values never met as a fill: %d; values stored: %d; cells used: %d; pairs: %d; table full: %d"
          % (unmapped, stored, cells, pairs_used, full))
    print("pairs counted: %d (must equal the repeats: %s)" % (total, "yes" if total == repeats else "NO"))
    print()

    by_route = defaultdict(int)
    by_same = defaultdict(int)
    for pc, pr, cc, cr, same, n in pair_rows:
        by_route[(pr, cr)] += n
        by_same[same] += n
    print("repeats by route (previous -> repeat); route 1 = fill, route 2 = value_type_of:")
    for (pr, cr), n in sorted(by_route.items(), key=lambda kv: -kv[1]):
        print("  %d -> %d  %12d  %6.2f %%" % (pr, cr, n, 100.0 * n / max(total, 1)))
    print("repeats by walk step: same step %d (%.2f %%), other steps %d" % (by_same[1], 100.0 * by_same[1] / max(total, 1), by_same[0]))
    print()

    print("top %d pairs (previous caller and route -> repeat caller and route), all routes:" % top)
    print("  %12s  %-4s  %-45s  %-4s  %-45s  %-4s" % ("count", "step", "previous caller", "route", "repeat caller", "route"))
    for pc, pr, cc, cr, same, n in sorted(pair_rows, key=lambda r: -r[5])[:top]:
        print("  %12d  %-4s  %-45s  %-4d  %-45s  %-4d" % (n, "same" if same else "other", name_of(pc)[:45], pr, name_of(cc)[:45], cr))
    print()

    print("repeats asked by value_type_of (route 2 is the repeat): by the repeat caller, with the previous caller of the same cell:")
    v_rows = [r for r in pair_rows if r[3] == 2]
    v_total = sum(r[5] for r in v_rows)
    print("  repeats by value_type_of: %d (%.2f %% of all repeats)" % (v_total, 100.0 * v_total / max(total, 1)))
    by_repeater = defaultdict(int)
    for pc, pr, cc, cr, same, n in v_rows:
        by_repeater[name_of(cc)] += n
    for nm, n in sorted(by_repeater.items(), key=lambda kv: -kv[1])[:top]:
        print("  %12d  %6.2f %%  %s" % (n, 100.0 * n / max(v_total, 1), nm))
    print()
    print("the previous askers of those repeats (the caller and route of the question before the repeat):")
    by_prev = defaultdict(int)
    for pc, pr, cc, cr, same, n in v_rows:
        by_prev[(name_of(pc), pr)] += n
    for (nm, pr), n in sorted(by_prev.items(), key=lambda kv: -kv[1])[:top]:
        print("  %12d  %6.2f %%  route %d  %s" % (n, 100.0 * n / max(v_total, 1), pr, nm))
    print()
    print("the same repeats, with the walk step: same %d, other %d" % (
        sum(r[5] for r in v_rows if r[4] == 1), sum(r[5] for r in v_rows if r[4] == 0)))


if __name__ == "__main__":
    main()
