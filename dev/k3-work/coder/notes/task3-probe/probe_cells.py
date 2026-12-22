#!/usr/bin/env python3
# coder (21 December 2026): the touches of a report of the probe against the cells of the graph of its program (the S lines the walk
# wrote at the end), by class and by reader. A cell is touched where an access fell in its record or in its storage; its class is the
# cell of the root that holds it (the parent of a cell is the cell whose storage holds its slot). What falls in no cell of the walk is
# counted apart: the Thread and its launch record, the entries of the Arrays at the ends of the chunks, the free bytes of the tail.
# usage: python3 probe_cells.py <the report> <the symbols of the object (nm -n)> [<the file of the listing of the touched cells>]
import bisect
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probe_readers

RECORD = 24


def ranges(cells, which):
    """the sorted starts of the records or of the storages of the cells, and the index of the cell of each"""
    pairs = sorted((cell[which], index) for index, cell in enumerate(cells) if cell[which] != 0 and (which == 0 or cell[2] != 0))
    return [pair[0] for pair in pairs], [pair[1] for pair in pairs]


def inside(starts, owners, cells, which, address):
    """the cell whose record (which 0) or storage (which 1) holds address, or None. The ranges are apart from each other and rise,
    so the one that begins last before the address is the only one that can hold it"""
    at = bisect.bisect_right(starts, address) - 1
    if at < 0:
        return None
    index = owners[at]
    cell = cells[index]
    if address < cell[which] + (RECORD if which == 0 else cell[2]):
        return index
    return None


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    report, symbols = sys.argv[1], sys.argv[2]
    listing = open(sys.argv[3], "w", encoding="utf-8") if len(sys.argv) > 3 else None
    named, modules, touches, starts, labels = probe_readers.load(report, symbols)
    delta, shifts = probe_readers.shift(named, starts, labels)
    if delta is None:
        raise SystemExit("probe_cells: the functions named do not agree on one shift")
    cells = []
    with open(report, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if line.startswith("S "):
                p = line.split(None, 7)
                cells.append((int(p[1], 16), int(p[3], 16), int(p[4], 16), int(p[5], 16), int(p[6]), p[7].rstrip("\n") if len(p) > 7 else ""))
    record_starts, record_owners = ranges(cells, 0)
    storage_starts, storage_owners = ranges(cells, 1)

    def holder(address):
        """the cell whose bytes hold address: its storage, else its record"""
        found = inside(storage_starts, storage_owners, cells, 1, address)
        if found is None:
            found = inside(record_starts, record_owners, cells, 0, address)
        return found

    # the class and the path of every cell: up by the slot
    classes = {}
    paths = {}
    cycled = [0]

    def path(index):
        done = index in paths
        if done:
            return paths[index]
        chain = []
        seen = set()
        at = index
        while at is not None and at not in paths and at not in seen:
            seen.add(at)
            chain.append(at)
            at = holder(cells[at][3])
        if at is not None and at not in paths:
            cycled[0] += 1
            at = None
        top = None if at is None else classes[at]
        names = [] if at is None else [paths[at]]
        for at in reversed(chain):
            cell = cells[at]
            if cell[5] != "":
                names.append(cell[5])
            else:
                parent = holder(cell[3])
                names.append("[%d]" % ((cell[3] - cells[parent][1]) // 8) if parent is not None else "[?]")
            paths[at] = "\\".join(names)
            classes[at] = top if top is not None else at
        return paths[index]

    for index in range(len(cells)):
        path(index)
    print("probe_cells: chains of holders that close on themselves: %d" % cycled[0], flush=True)

    touched = {}
    outside = collections.Counter()
    outside_accesses = collections.Counter()
    canonical = collections.Counter()
    canonical_accesses = collections.Counter()
    canonical_addresses = set()
    threads = set()
    total = [0, 0, 0]
    for address, reader, count, write, arena, thread in touches:
        name = probe_readers.reader_name(reader, delta, modules, starts, labels)
        threads.add(thread)
        if arena != 1:
            canonical[name] += 1
            canonical_accesses[name] += count
            canonical_addresses.add(address)
            continue
        total[0] += 1
        total[1] += count
        total[2] += write
        index = holder(address)
        if index is None:
            outside[name] += 1
            outside_accesses[name] += count
            continue
        entry = touched.setdefault(index, [0, 0, 0, collections.Counter()])
        entry[0] += 1
        entry[1] += count
        entry[2] += write
        entry[3][name] += count

    print("probe_cells: %d cells in the walk of the graph of the program; touched %d (their records or their storages); in the arena of the program: %d touches, %d accesses, %d writes; threads %s" % (
        len(cells), len(touched), total[0], total[1], total[2], ",".join(str(t) for t in sorted(threads))))
    print("--- the touches of the arena of the program in no cell of the walk, by reader (touches, accesses): the first 40")
    for name, number in outside.most_common(40):
        print("%7d %9d %s" % (number, outside_accesses[name], name))
    print("--- the touches of the canonical arena, by reader (touches, accesses): the first 40; %d distinct addresses" % len(canonical_addresses))
    for name, number in canonical.most_common(40):
        print("%7d %9d %s" % (number, canonical_accesses[name], name))
    by_class_total = collections.Counter()
    for index, cell in enumerate(cells):
        by_class_total[cells[classes[index]][5] or "?"] += 1
    by_class = collections.defaultdict(lambda: [0, 0, 0, collections.Counter()])
    for index, entry in touched.items():
        name = cells[classes[index]][5] or "?"
        row = by_class[name]
        row[0] += 1
        row[1] += entry[1]
        row[2] += entry[2]
        row[3].update(entry[3])
    print("--- by class: cells touched of the cells of the class, accesses, writes; the readers (the first four by accesses)")
    for name, row in sorted(by_class.items(), key=lambda item: -item[1][1]):
        readers = ", ".join("%s %d" % (reader, number) for reader, number in row[3].most_common(4))
        print("%5d of %6d %9d %7d %s: %s" % (row[0], by_class_total[name], row[1], row[2], name, readers))
    kinds = collections.Counter()
    for index in touched:
        kinds["Structure" if cells[index][4] == 0 else "leaf"] += 1
    print("--- the touched cells by kind: %s" % ", ".join("%s %d" % (kind, kinds[kind]) for kind in sorted(kinds)))
    if listing is not None:
        listing.write("%d cells touched of %d\n" % (len(touched), len(cells)))
        for index, entry in sorted(touched.items(), key=lambda item: (cells[classes[item[0]]][5], item[1][1])):
            readers = "; ".join("%s %d" % (reader, number) for reader, number in entry[3].most_common())
            listing.write("%s\t%s\ttouches %d\taccesses %d\twrites %d\t%s\n" % (
                cells[classes[index]][5], paths[index], entry[0], entry[1], entry[2], readers))
        listing.close()


if __name__ == "__main__":
    main()
