# name_probe.py (helper, 29 December 2026): read only. At the product start (lm0_graph is set), it walks breadth first from lm0_graph, as walk_place.py does,
# until it has printed a few name records (family 'name'). For each such record it prints the three fields: parent (at +0), length (+8) and storage (+16); for each
# field that is a pointer, the family of the record it points to, and, when that is a characters record, its text (count = its length field, bytes = its storage).
# The purpose: to learn in which field a name record keeps its spelling; nothing is written except this output.
import struct
import gdb
import walk_place


def u(addr):
    return struct.unpack("<Q", gdb.selected_inferior().read_memory(addr, 8).tobytes())[0]


arena = gdb.parse_and_eval("arena")
names = walk_place.family_names(arena)
root = int(gdb.parse_and_eval("lm0_graph"))


def family(rec):
    if rec < 0x10000:
        return "small"
    try:
        return names.get(walk_place.family_of(rec), "?")
    except (gdb.MemoryError, OverflowError):
        return "bad"


def describe(v):
    f = family(v)
    if f == "characters":
        try:
            count = u(v + 8)
            storage = u(v + 16)
            text = gdb.selected_inferior().read_memory(storage, count).tobytes().decode("latin-1") if count <= 200 else "(long)"
        except gdb.MemoryError:
            text = "(unreadable)"
        return "%x(characters, text %r)" % (v, text)
    return "%x(%s)" % (v, f)


queue = [root]
seen = set([root])
head = 0
visited = 0
printed = 0
while head < len(queue) and printed < 6 and visited < 400000:
    addr = queue[head]
    head += 1
    visited += 1
    f = family(addr)
    if f == "name":
        printed += 1
        parts = []
        for off, label in ((0, "parent"), (8, "length"), (16, "storage")):
            try:
                v = u(addr + off)
            except gdb.MemoryError:
                parts.append("%s=unreadable" % label)
                continue
            if v == 0:
                parts.append("%s=0" % label)
            else:
                parts.append("%s=%s" % (label, describe(v)))
        print("NAME record %x: %s" % (addr, "; ".join(parts)))
    if f == "structure":
        try:
            length = u(addr + 8)
            storage = u(addr + 16)
        except gdb.MemoryError:
            continue
        for i in range(min(length, 100000)):
            try:
                child = u(storage + 8 * i)
            except gdb.MemoryError:
                continue
            if child and child not in seen:
                seen.add(child)
                queue.append(child)
print("NAME probe: visited %d records, name records printed %d" % (visited, printed))
