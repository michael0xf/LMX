"""Locate the superlinear growth: four programs, three sizes, one run each (unbuffered).

    python -u k3n_bench2.py

  block-statement  candidate: the result described by a block, the call as a statement of a loop of Main;
  block-store      candidate: the same call stored in a reference place of the root, then a read through it;
  ref-statement    baseline : `return: @`, the call as a statement;
  ref-store        baseline : `return: @`, the call stored in a reference place of the root.
"""
import io
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k3n_bench  # noqa: E402

OUT = k3n_bench.OUT + "-growth"
D_BLOCK = r'''D:
    int: seen 0
    One:
        int: seen 0
    end: One
    return:
        int: seen
    end: return
    C:
        node\seen := node\seen + 1
        return: node\One
    end: C
end: D
'''
D_REF = r'''D:
    int: seen 0
    One:
        int: seen 0
    end: One
    return: @
    C:
        node\seen := node\seen + 1
        return: node\One
    end: C
end: D
'''
LOOP_STORE = r'''---
Main:
    node\acc := 0
    node\n := 0
    while: node\n < %d
        node\r := D\C()
        node\acc := node\acc + node\r\seen
        node\n := node\n + 1
'''
LOOP_STATEMENT = r'''---
Main:
    node\n := 0
    while: node\n < %d
        D\C()
        node\n := node\n + 1
'''
PROGRAMS = [
    ("block-statement", "candidate", "int: n 0\n" + D_BLOCK + LOOP_STATEMENT),
    ("block-store", "candidate", "int: acc 0\nint: n 0\n@: r 0\n" + D_BLOCK + LOOP_STORE),
    ("ref-statement", "baseline", "int: n 0\n" + D_REF + LOOP_STATEMENT),
    ("ref-store", "baseline", "int: acc 0\nint: n 0\n@: r 0\n" + D_REF + LOOP_STORE),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, label, text in PROGRAMS:
        previous = None
        for count in (4000, 8000, 16000):
            path = "%s/%s.lm3" % (OUT, name)
            with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text % count)
            spent, code = k3n_bench.run(k3n_bench.SETS[label], path)
            marginal = ""
            if previous:
                marginal = ", marginal %.0f us per iteration" % ((spent - previous[0]) * 1e6 / (count - previous[1]))
            print("%-16s %-10s N %5d: %.3f s, exit %d%s" % (name, label, count, spent, code, marginal), flush=True)
            previous = (spent, count)


if __name__ == "__main__":
    main()
