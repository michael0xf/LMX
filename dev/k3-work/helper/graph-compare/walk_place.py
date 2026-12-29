# walk_place.py (helper, 29 December 2026; fifth's request for the so2 build: the walk of walk_all.py plus the PLACE of each record).
# The place of a record is given in two chains of the arena: the sealed chain (eternal_first) and the ordinary chain (first). In each chain a record lies in one
# chunk; the chunk number counts from the head of that chain (0 = its first chunk), and the offset is address - bytes of that chunk. compare_place.py makes the
# chunk numbers relative to the first chunk in which the graph lies in that chain.
# The walk itself is as in walk_all.py: breadth first from the root, children of 'structure' records only, first path = the path, name text from the characters
# record that the length field (L) or the storage field (S) points to (family names, see walk_all.py). WALK_ROOT_SKIP (env): 'system' skips the root's first
# system_end children (the translation's system cells); a number skips that many.
# Output: WALK_OUT, one line per record: path, family, length, via, text, sealed chunk, sealed offset, ordinary chunk, ordinary offset ('-' where the record
# is not in that chain); the last line is a comment with the counts.
import bisect
import gdb
import os
import struct

TEXT_FAMILIES = ("name", "integer", "written_decimal", "absent_size", "quoted", "size", "pointer")


def u64(addr):
    return struct.unpack("<Q", gdb.selected_inferior().read_memory(addr, 8).tobytes())[0]


def chain_index(arena, head):
    spans = []
    c = arena[head]
    i = 0
    while int(c) != 0:
        lo = int(c["bytes"])
        spans.append((lo, lo + int(c["used"]), i))
        c = c["next"]
        i += 1
    spans.sort()
    return spans, [s[0] for s in spans]


def locate(addr, index):
    spans, los = index
    k = bisect.bisect_right(los, addr) - 1
    if k >= 0 and addr < spans[k][1]:
        return spans[k][2], addr - spans[k][0]
    return None


def in_any(addr, sealed, ordinary):
    return locate(addr, sealed) is not None or locate(addr, ordinary) is not None


def family_names(arena):
    root = arena.dereference()["root"]
    rf_type = gdb.lookup_type("KernelRootFields")
    rf = root.dereference()["storage"].cast(rf_type.pointer()).dereference()
    names = {}
    for field in rf_type.fields():
        value = int(rf[field.name])
        if value:
            names[value] = field.name
    return names


def family_of(rec):
    description = u64(rec - 8)
    fields = u64(description + 16)
    return u64(fields)


def escape(text):
    return text.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def characters_text(ptr, sealed, ordinary, names):
    if ptr == 0 or not in_any(ptr, sealed, ordinary):
        return None
    try:
        if names.get(family_of(ptr), "?") != "characters":
            return None
        count = u64(ptr + 8)
        storage = u64(ptr + 16)
        if count > (1 << 20) or storage == 0:
            return None
        data = gdb.selected_inferior().read_memory(storage, count).tobytes()
    except gdb.MemoryError:
        return None
    return data.decode("latin-1")


def text_of(addr, sealed, ordinary, names):
    for label, off in (("L", 8), ("S", 16)):
        try:
            ptr = u64(addr + off)
        except gdb.MemoryError:
            continue
        t = characters_text(ptr, sealed, ordinary, names)
        if t is not None:
            return label, escape(t)
    return "none", "-"


def own_text(addr):
    try:
        count = u64(addr + 8)
        storage = u64(addr + 16)
        if count > (1 << 20) or storage == 0:
            return None
        return gdb.selected_inferior().read_memory(storage, count).tobytes().decode("latin-1")
    except gdb.MemoryError:
        return None


def field(v):
    return "-" if v is None else str(v)


def run(arena_expr, root_expr):
    out_path = os.environ["WALK_OUT"]
    arena = gdb.parse_and_eval(arena_expr)
    root = int(gdb.parse_and_eval(root_expr))
    sealed = chain_index(arena, "eternal_first")
    ordinary = chain_index(arena, "first")
    names = family_names(arena)
    skip_env = os.environ.get("WALK_ROOT_SKIP", "0")
    skip = int(arena["system_end"]) if skip_env == "system" else int(skip_env)
    seen = set([root])
    queue = [(root, "R")]
    head = 0
    outside = 0
    root_skipped = 0
    resolved = {}
    placed_sealed = 0
    placed_ordinary = 0
    not_placed = 0
    with open(out_path, "w") as out:
        while head < len(queue):
            addr, path = queue[head]
            head += 1
            name = names.get(family_of(addr), "?")
            length = u64(addr + 8)
            via, text = "-", "-"
            if name == "characters":
                own = own_text(addr)
                via, text = ("self", escape(own)) if own is not None else ("none", "-")
                key = "characters/%s" % via
                resolved[key] = resolved.get(key, 0) + 1
            elif name in TEXT_FAMILIES:
                via, text = text_of(addr, sealed, ordinary, names)
                key = "%s/%s" % (name, via)
                resolved[key] = resolved.get(key, 0) + 1
            ps = locate(addr, sealed)
            po = locate(addr, ordinary)
            if ps is not None:
                placed_sealed += 1
            if po is not None:
                placed_ordinary += 1
            if ps is None and po is None:
                not_placed += 1
            out.write("%s\t%s\t%d\t%s\t%s\t%s\t%s\t%s\t%s\n" % (
                path, name, length, via, text,
                field(None if ps is None else ps[0]), field(None if ps is None else ps[1]),
                field(None if po is None else po[0]), field(None if po is None else po[1])))
            if name != "structure":
                continue
            storage = u64(addr + 16)
            for i in range(length):
                if addr == root and i < skip:
                    root_skipped += 1
                    continue
                try:
                    child = u64(storage + 8 * i)
                except gdb.MemoryError:
                    continue
                if child == 0 or child in seen:
                    continue
                seen.add(child)
                if not in_any(child, sealed, ordinary):
                    outside += 1
                    continue
                queue.append((child, "%s.%d" % (path, i)))
        out.write("# records %d, children outside the arena's chunks %d, root children skipped %d, sealed chunks %d, ordinary chunks %d, "
                  "placed sealed %d, placed ordinary %d, not placed %d, root family %s, families named %d, system_end %d, kernel_end %d, text %s\n" % (
                      len(queue), outside, root_skipped, len(sealed[0]), len(ordinary[0]), placed_sealed, placed_ordinary, not_placed,
                      names.get(family_of(root), "?"), len(names), int(arena["system_end"]), int(arena["kernel_end"]),
                      " ".join("%s=%d" % (k, resolved[k]) for k in sorted(resolved))))
    print("WALK written %s: %d records, placed sealed %d, placed ordinary %d, not placed %d, root children skipped %d"
          % (out_path, len(queue), placed_sealed, placed_ordinary, not_placed, root_skipped))
