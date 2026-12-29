# walk_all.py (helper, 29 December 2026; fifth's request: the whole graph at translation and at the product start, compared by path and by name text).
# The whole graph of one arena, breadth first from a root, read from the memory of the stopped process (gdb Python; nothing is called in the program).
# A record (KernelLmx) is {parent, length, storage} at rec, rec + 8, rec + 16 (lmx.c: struct KernelLmx). Its TYPE word is *(void **)(rec - 8) (records.lm2:117):
# a description record; its storage is KernelTypeFields, whose first field is family (lmx.c:333; read as description->storage, lmx.c:15312).
# The family is compared by NAME: the family objects are the 60 fields of KernelRootFields (lmx.c, read from arena->root->storage).
# A child is walked only when its family is 'structure', its address lies in a chunk of the arena (the chunks of the chains first and eternal_first) and it was
# not reached before (the first path that reaches it is its path). Children outside those chunks are counted and not walked.
# WALK_ROOT_SKIP (env): how many of the root's first children are not walked; 'system' means the arena's system_end. The translation's root holds the system
# cells first and then the program; skipping them makes its program part reachable exactly as the product's graph (the product's root holds the program only).
# Without the skip a record shared with a system cell is put under the system path and is lost from the program part.
# Name text: for the families in TEXT_FAMILIES the text is read from a characters record (family 'characters': length = count of bytes, storage = the bytes),
# found through the record's length field (via L) or its storage field (via S); 'none' when neither is a characters record. Tab, newline and CR are escaped.
# Output: the file named by WALK_OUT, one line per record: path, family, length, via, text; the last line is a comment with the counts.
import bisect
import gdb
import os
import struct

TEXT_FAMILIES = ("name", "integer", "written_decimal", "absent_size", "quoted", "size", "pointer")


def u64(addr):
    return struct.unpack("<Q", gdb.selected_inferior().read_memory(addr, 8).tobytes())[0]


def chunk_index(arena):
    spans = []
    for head in ("first", "eternal_first"):
        c = arena[head]
        while int(c) != 0:
            lo = int(c["bytes"])
            spans.append((lo, lo + int(c["used"])))
            c = c["next"]
    spans.sort()
    return spans, [lo for lo, hi in spans]


def in_chunks(addr, index):
    spans, los = index
    i = bisect.bisect_right(los, addr) - 1
    return i >= 0 and addr < spans[i][1]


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


def characters_text(ptr, index, names):
    if ptr == 0 or not in_chunks(ptr, index):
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


def text_of(addr, index, names):
    for label, off in (("L", 8), ("S", 16)):
        try:
            ptr = u64(addr + off)
        except gdb.MemoryError:
            continue
        t = characters_text(ptr, index, names)
        if t is not None:
            return label, escape(t)
    return "none", "-"


def run(arena_expr, root_expr):
    out_path = os.environ["WALK_OUT"]
    arena = gdb.parse_and_eval(arena_expr)
    root = int(gdb.parse_and_eval(root_expr))
    index = chunk_index(arena)
    names = family_names(arena)
    skip_env = os.environ.get("WALK_ROOT_SKIP", "0")
    skip = int(arena["system_end"]) if skip_env == "system" else int(skip_env)
    seen = set([root])
    queue = [(root, "R")]
    head = 0
    outside = 0
    root_skipped = 0
    resolved = {}
    with open(out_path, "w") as out:
        while head < len(queue):
            addr, path = queue[head]
            head += 1
            name = names.get(family_of(addr), "?")
            length = u64(addr + 8)
            via, text = "-", "-"
            if name in TEXT_FAMILIES:
                via, text = text_of(addr, index, names)
                key = "%s/%s" % (name, via)
                resolved[key] = resolved.get(key, 0) + 1
            out.write("%s\t%s\t%d\t%s\t%s\n" % (path, name, length, via, text))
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
                if not in_chunks(child, index):
                    outside += 1
                    continue
                queue.append((child, "%s.%d" % (path, i)))
        out.write("# records %d, children outside the arena's chunks %d, root children skipped %d, chunks %d, root family %s, families named %d, "
                  "system_end %d, kernel_end %d, text %s\n" % (
                      len(queue), outside, root_skipped, len(index[0]), names.get(family_of(root), "?"), len(names),
                      int(arena["system_end"]), int(arena["kernel_end"]),
                      " ".join("%s=%d" % (k, resolved[k]) for k in sorted(resolved))))
    print("WALK written %s: %d records, %d children outside the chunks, root children skipped %d" % (out_path, len(queue), outside, root_skipped))
