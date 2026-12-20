"""A probe, not a gate: the error output of a program built on the guarded heap (guard_heap.py, guard_run.sh) read: the function that
holds the instruction which wrote into a guarded page, and those of the places on the stack at the fault — by the lines WHERE the
program said for every function of its text, since the binary of TinyCC carries no table of symbols.

Usage: python guard_read.py <run.err>
"""
from __future__ import annotations

import sys


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__.split("\n")[0])
        return 2
    where, fault, stack = [], None, []
    for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
        parts = line.split()
        if len(parts) == 3 and parts[0] == "WHERE":
            where.append((int(parts[1], 16), parts[2]))
        elif parts[:1] == ["GUARD:"] and len(parts) > 12 and parts[10] == "from" and parts[11] == "instruction":
            fault = int(parts[12].rstrip(","), 16)
        elif parts[:2] == ["GUARD:", "stack"]:
            try:
                stack.append(int(parts[3], 16))
            except ValueError:
                pass
        elif parts[:1] == ["GUARD:"]:
            print(line.strip()[:200])
    where.sort()
    print("functions said: %d" % len(where))
    if fault is None:
        return 1

    def owner(address: int) -> str:
        below = [row for row in where if row[0] <= address]
        return "%s + %d" % (below[-1][1], address - below[-1][0]) if below else "(no function below)"

    print("THE INSTRUCTION 0x%x wrote into a guarded page; it is in the function: %s" % (fault, owner(fault)))
    place = [row[0] for row in where if row[0] <= fault][-1]
    print("the functions around it in the text:")
    for start, name in [row for row in where if place - 1 <= row[0] <= fault + 300]:
        print("    0x%x  %s" % (start, name))
    print("THE STACK at the fault, each place by the function that holds it:")
    for address in stack:
        print("    0x%x  %s" % (address, owner(address) if where and where[0][0] <= address <= where[-1][0] + 4096 else "(not code)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
