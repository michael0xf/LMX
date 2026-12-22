#!/usr/bin/env python3
# coder (21 December 2026): the readers of the touches of a report of the probe by the name of their function.
# The binary TinyCC links keeps no symbol table; the object it was linked from does. The functions of the object keep their order and
# their distances in the binary of one object, so one shift (the address at run less the address in the object) holds for all of them:
# it is taken from the functions the report names (F lines) and must be one number for them all.
# usage: python3 probe_readers.py <the report> <the symbols of the object (nm -n)> <the shift to check; printed where alone>
import bisect
import sys


def load(report, symbols):
    """the F lines, the M lines and the A lines of the report; the symbols of the object"""
    named = {}
    modules = []
    touches = []
    with open(report, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if line.startswith("F "):
                parts = line.split()
                named[parts[2]] = int(parts[1], 16)
            elif line.startswith("M "):
                # M <from>-<to> <perm> <offset> <dev> <inode> <path>
                span = line[2:].split()
                first, last = span[0].split("-")
                modules.append((int(first, 16), int(last, 16), span[-1] if len(span) >= 6 else "?"))
            elif line.startswith("A "):
                parts = line.split()
                touches.append((int(parts[1], 16), int(parts[2], 16), int(parts[3]), int(parts[4]), int(parts[5]), int(parts[6])))
    starts = []
    labels = []
    with open(symbols, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            parts = line.split()
            if len(parts) == 3 and parts[1] in "tT" and parts[2] != "__func__.":
                starts.append(int(parts[0], 16))
                labels.append(parts[2])
    order = sorted(range(len(starts)), key=lambda i: starts[i])
    starts = [starts[i] for i in order]
    labels = [labels[i] for i in order]
    return named, modules, touches, starts, labels


def shift(named, starts, labels):
    """the one shift of the binary, or None where the functions named do not agree"""
    index = {name: i for i, name in enumerate(labels)}
    shifts = {}
    for name, address in named.items():
        if name in index:
            shifts[address - starts[index[name]]] = shifts.get(address - starts[index[name]], 0) + 1
    if len(shifts) != 1:
        return None, shifts
    return next(iter(shifts)), shifts


def reader_name(reader, delta, modules, starts, labels):
    """the function or the module of a reader"""
    for first, last, path in modules:
        if first <= reader < last:
            place = reader - first
            if path.endswith("/lmx") or "/product/" in path or "k3-coder-gate" in path:
                at = bisect.bisect_right(starts, reader - delta) - 1
                if at >= 0:
                    name = labels[at]
                    cut = name.rfind("_")
                    if cut > 0 and len(name) - cut - 1 == 16 and all(c in "0123456789abcdef" for c in name[cut + 1:]):
                        name = name[:cut]
                    return "%s+0x%x" % (name, reader - (starts[at] + delta))
            return "%s+0x%x" % (path.rsplit("/", 1)[-1], place)
    return "?"


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    named, modules, touches, starts, labels = load(sys.argv[1], sys.argv[2])
    delta, shifts = shift(named, starts, labels)
    if delta is None:
        print("probe_readers: the functions named do not agree on one shift: %s" % {hex(k): v for k, v in shifts.items()})
        if len(sys.argv) < 4:
            raise SystemExit(2)
        delta = int(sys.argv[3], 0)
    print("probe_readers: the shift of the binary is 0x%x by %d function(s) named; %d symbols of the object; %d touches" % (delta, sum(shifts.values()) if len(shifts) == 1 else 0, len(labels), len(touches)))
    readers = {}
    for address, reader, count, write, arena, thread in touches:
        name = reader_name(reader, delta, modules, starts, labels)
        entry = readers.setdefault(name, [0, 0, 0, 0, set()])
        entry[0] += 1
        entry[1] += count
        entry[2] += write
        entry[3] += 1 if arena == 2 else 0
        entry[4].add(thread)
    print("--- by reader (touches, accesses, of them writes, of them in the canonical arena, threads): the first 60")
    for name, entry in sorted(readers.items(), key=lambda item: -item[1][1])[:60]:
        print("%7d %9d %7d %7d %s %s" % (entry[0], entry[1], entry[2], entry[3], ",".join(str(t) for t in sorted(entry[4])), name))


if __name__ == "__main__":
    main()
