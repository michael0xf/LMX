#!/usr/bin/env python3
"""pairs_by_caller.py (helper, 24 December 2026): the repeats of the ask_pairs dump, summed for the pairs where a named function is
the previous caller or the repeat caller. Names come from the binary's symbols, as in ask_pairs_report.py.

usage: pairs_by_caller.py BINARY DUMP NAME [NAME ...]
"""
import sys

import ask_pairs_report as report


def main():
    if len(sys.argv) < 4:
        sys.exit("usage: pairs_by_caller.py BINARY DUMP NAME [NAME ...]")
    binary, dump = sys.argv[1], sys.argv[2]
    wanted = sys.argv[3:]
    addrs, names = report.load_symbols(binary)

    def name_of(address):
        import bisect
        i = bisect.bisect_right(addrs, address) - 1
        return report.short(names[i]) if i >= 0 else "?"

    rows = []
    for line in open(dump, encoding="utf-8"):
        f = line.split()
        if f and f[0] == "pair":
            rows.append((int(f[1], 16), int(f[2]), int(f[3], 16), int(f[4]), int(f[5]), int(f[6])))
    total = sum(r[5] for r in rows)
    for want in wanted:
        as_prev = sum(r[5] for r in rows if name_of(r[0]) == want)
        as_repeat = sum(r[5] for r in rows if name_of(r[2]) == want)
        as_repeat_vtype = sum(r[5] for r in rows if name_of(r[2]) == want and r[3] == 2)
        as_repeat_fill = sum(r[5] for r in rows if name_of(r[2]) == want and r[3] == 1)
        print("%s: as the previous caller %d; as the repeat caller %d (by value_type_of %d, by fill %d); of all repeats %d (%.4f %%)"
              % (want, as_prev, as_repeat, as_repeat_vtype, as_repeat_fill, total, 100.0 * as_repeat / max(total, 1)))


if __name__ == "__main__":
    main()
