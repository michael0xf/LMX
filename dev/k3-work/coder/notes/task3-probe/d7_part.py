"""One part's report: the cells of the walk (by their order) whose record or storage was touched. Every allocation the part protects
starts a page of its own, so a touch belongs to the cell whose record or storage begins on the touched page (or, for an object of
several pages, on the nearest page below it that the part holds). The signature says the walk's kinds, TYPE sizes and names."""
import hashlib
import json
import sys

report, out = sys.argv[1], sys.argv[2]
cells, touches, lines, objects, types = [], [], [], [], {}
with open(report, encoding="utf-8", errors="replace") as handle:
    for line in handle:
        if line.startswith("S "):
            p = line.rstrip("\n").split(" ", 7)
            # S record parent storage slot bytes kind name
            cells.append((int(p[1], 16), int(p[3], 16), int(p[5], 16), int(p[6]), p[7] if len(p) > 7 else ""))
        elif line.startswith("A "):
            touches.append(int(line.split()[1], 16))
        elif line.startswith("O "):
            objects.append([int(x, 16) for x in line.split()[1:]])
        elif line.startswith("Y "):
            types[int(line.split()[2], 16)] = line.split()[1]
        elif line.startswith("P "):
            lines.append(line.rstrip("\n"))
starts = {}
for index, cell in enumerate(cells):
    record, storage = cell[0], cell[1]
    if record:
        starts.setdefault(record >> 12, set()).add(index)
    if storage:
        starts.setdefault(storage >> 12, set()).add(index)
touched, nowhere = set(), 0
for address in touches:
    found = starts.get(address >> 12)
    if found is None:
        nowhere += 1
    else:
        touched.update(found)
# every touched object of the part (its own pages): by what stands at its start. A record begins with the address of its TYPE (at the
# start of the page, or after the words an allocation puts before it); a storage or a table holds no TYPE there
kinds = {}
walked = set()
for index, cell in enumerate(cells):
    walked.add(cell[0] >> 12)
    if cell[1]:
        walked.add(cell[1] >> 12)
for page, *words in objects:
    if (page >> 12) in walked:
        kind = "a walked cell's record or storage"
    else:
        named = [types[w] for w in words[:3] if w in types]
        kind = ("a record of TYPE " + named[0]) if named else "no TYPE of the roots at its start"
    kinds[kind] = kinds.get(kind, 0) + 1
sign = hashlib.sha256("\n".join("%d %d %s" % (c[3], c[2], c[4]) for c in cells).encode()).hexdigest()
json.dump({"cells": len(cells), "sign": sign, "touches": len(touches), "nowhere": nowhere, "touched": sorted(touched), "said": lines,
           "kinds": kinds, "shape": [[c[3], c[2], c[4], c[0] and 1, c[1] and 1] for c in cells] if sys.argv[3:] == ["shape"] else None}, open(out, "w"))
print("touches %d, cells touched %d, signature %s; %s" % (len(touches), len(touched), sign[:12], kinds))
