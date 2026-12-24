#!/usr/bin/env python3
"""make_deep.py (helper, 24 December 2026): the depth case that Opus asked for with part 2 (a source with seventy nested Structures
and the full name asked of the last): `deep.lm2`, a Structure `Deep1` holding `Deep2` ... holding `Deep70`, and in `Deep70` a method
`of` that the root calls. The catalogue of the program gives the method's path in one row `Q` (kernel/catalogue.lm2, arena_node_text);
the full name is the seventy structures and `of`, joined by backslashes. Writes the expected name beside it.

usage: make_deep.py N OUT
"""
import sys
from pathlib import Path


def main():
    n, out = int(sys.argv[1]), Path(sys.argv[2])
    lines = ["# The depth case (helper, 24 December 2026): %d Structures nested one in another; the method `of` of the last is called by the root." % n]
    for k in range(1, n + 1):
        lines.append("    " * (k - 1) + f"Deep{k}:")
    body = "    " * n
    lines.append(body + "return: int")
    lines.append(body + "of:")
    lines.append(body + "    return: 7")
    lines.append("Deep1" + "".join(f"\\Deep{k}" for k in range(2, n + 1)) + "\\of()")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    expected = "\\".join([f"Deep{k}" for k in range(1, n + 1)] + ["of"])
    (out.parent / (out.stem + ".expected.txt")).write_text(expected + "\n", encoding="utf-8")
    print(f"wrote {out}: {n} structures; the full name of `of`: {expected.count(chr(92)) + 1} names")


if __name__ == "__main__":
    main()
