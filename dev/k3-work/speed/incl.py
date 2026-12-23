#!/usr/bin/env python3
"""incl.py (speed, 23 December 2026): from the records of deep.c. A measurement only.

usage: incl.py BINARY SAMPLES REGEX [REGEX ...]

For each REGEX: the share of the samples whose stack has a function of that name (inclusive, once per sample), and the share
by the nearest function above it that the REGEX does not match (who asks).
"""
import collections
import re
import sys

from report import load


def main():
    samples = load(sys.argv[1], sys.argv[2])
    n = len(samples)
    for pattern in sys.argv[3:]:
        rx = re.compile(pattern)
        total, askers = 0, collections.Counter()
        for inner, outer in samples:
            chain = [x for x in inner if x]
            hits = [i for i, x in enumerate(chain) if rx.search(x)]
            if not hits:
                if any(x and rx.search(x) for x in outer):
                    total += 1
                    askers["(deeper than the inner frames)"] += 1
                continue
            total += 1
            up = next((x for x in chain[hits[-1] + 1:] if not rx.search(x)), "-")
            askers[up] += 1
        print("== %s: %.1f %% inclusive" % (pattern, 100.0 * total / n))
        for name, k in askers.most_common(8):
            print("   %5.1f %s" % (100.0 * k / n, name[:120]))


if __name__ == "__main__":
    main()
