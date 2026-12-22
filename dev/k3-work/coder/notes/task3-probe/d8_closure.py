"""The cells a class must build for the cells read: themselves, their ancestors (by the parent of each record), and the direct
cells of the Structures read (by the slot in the Structure's storage). From one report's S lines and the union's positions."""
import bisect, json, sys
cells = []
for line in open(sys.argv[1], errors="replace"):
    if line.startswith("S "):
        p = line.rstrip("\n").split(" ", 7)
        cells.append((int(p[1], 16), int(p[2], 16), int(p[3], 16), int(p[4], 16), int(p[6])))  # record parent storage slot kind
read = set(json.load(open(sys.argv[2])))
by_record = {c[0]: i for i, c in enumerate(cells)}
up = set()
for i in read:
    at, steps = i, 0
    while steps < 200:
        at = by_record.get(cells[at][1])
        steps += 1
        if at is None or at in up:
            break
        up.add(at)
own = read | up
structures = sorted((cells[i][2], i) for i in own if cells[i][4] == 0 and cells[i][2])
slots = sorted((c[3], i) for i, c in enumerate(cells))
starts = [s[0] for s in slots]
below = set()
all_storages = sorted(c[2] for c in cells if c[4] == 0 and c[2])
for storage, i in structures:
    if i not in read:
        continue
    end = storage + 8 * 4096
    k = bisect.bisect_right(all_storages, storage)
    if k < len(all_storages):
        end = min(end, all_storages[k])
    a = bisect.bisect_left(starts, storage)
    while a < len(starts) and starts[a] < end:
        below.add(slots[a][1])
        a += 1
print("cells read %d; with their ancestors %d; with the direct cells of the Structures read %d (of %d walked)" % (len(read), len(own), len(own | below), len(cells)))
