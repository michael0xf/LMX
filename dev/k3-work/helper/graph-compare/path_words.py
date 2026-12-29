# path_words.py (helper, 29 December 2026; fifth's request): read only. For each path in PROBE_PATHS, at each level (structure) it prints the children of that level:
# a name child (family name) with its word (the spelling its length field leads to: a structure of characters, or a characters record), a characters child with
# its text, and any other child with its family, length, storage and the text it holds. The child the path takes is marked. So the words of the cells along a path
# and the values of the neighbouring leaves of the same parent can be read against the source text. Stop modes as in path_probe.py (PROBE_MODE compile|product).
import os
import struct
import gdb
import walk_place


def u(addr):
    return struct.unpack("<Q", gdb.selected_inferior().read_memory(addr, 8).tobytes())[0]


mode = os.environ.get("PROBE_MODE", "product")
frame = gdb.selected_frame()
if mode == "compile":
    arena_val = int(frame.read_var("arena"))
    root_val = int(frame.read_var("root"))
else:
    arena_val = int(gdb.parse_and_eval("arena"))
    root_val = int(gdb.parse_and_eval("lm0_graph"))
arena = gdb.parse_and_eval("(struct KernelArena *) %s" % hex(arena_val))
names = walk_place.family_names(arena)
sealed = walk_place.chain_index(arena, "eternal_first")
ordinary = walk_place.chain_index(arena, "first")
paths_file = os.environ.get("PROBE_PATHS", "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/paths-words.txt")
paths = [line.strip() for line in open(paths_file) if line.strip()]


def fam(rec):
    if rec < 0x10000:
        return "small(%d)" % rec
    try:
        return names.get(walk_place.family_of(rec), "?")
    except (gdb.MemoryError, OverflowError):
        return "bad"


def word_of_name(rec):
    # a name record: its length field leads to the spelling: a structure whose children are characters (each a piece), or a characters record itself
    try:
        p = u(rec + 8)
    except gdb.MemoryError:
        return "unreadable"
    if fam(p) == "characters":
        return repr(walk_place.own_text(p))
    if fam(p) == "structure":
        try:
            ln = u(p + 8)
            st = u(p + 16)
        except gdb.MemoryError:
            return "unreadable structure"
        pieces = []
        for k in range(min(ln, 16)):
            try:
                c = u(st + 8 * k)
            except gdb.MemoryError:
                pieces.append("?unreadable")
                continue
            if c and fam(c) == "characters":
                pieces.append(repr(walk_place.own_text(c)))
            elif c:
                pieces.append(fam(c))
        return "[" + ", ".join(pieces) + "]" + (" ..." if ln > 16 else "")
    return "length leads to %s" % fam(p)


def cell(rec):
    if rec == 0:
        return "0"
    f = fam(rec)
    if f == "name":
        return "NAME %s" % word_of_name(rec)
    if f == "characters":
        return "characters %r" % walk_place.own_text(rec)
    try:
        length = u(rec + 8)
        storage = u(rec + 16)
    except gdb.MemoryError:
        return "%s unreadable" % f
    via, text = walk_place.text_of(rec, sealed, ordinary, names)
    held = "" if via == "none" else " holds %s %r" % (via, text)
    return "%s(len %d, storage %x)%s" % (f, length, storage, held)


def level(node, taken, depth, cap):
    try:
        ln = u(node + 8)
        st = u(node + 16)
    except gdb.MemoryError:
        print("  level %d: unreadable" % depth)
        return
    print("  level %d: structure with %d children; the path takes %d" % (depth, ln, taken))
    for k in range(min(ln, cap)):
        try:
            c = u(st + 8 * k)
        except gdb.MemoryError:
            print("     %d: unreadable" % k)
            continue
        mark = "   <-- path" if k == taken else ""
        print("     %d: %s%s" % (k, cell(c), mark))
    if ln > cap and taken >= cap:
        print("     ... taken child %d is beyond the first %d" % (taken, cap))


def follow(path):
    idxs = [int(x) for x in path.split(".")[1:]]
    print("PATH %s (%s)" % (path, mode))
    node = root_val
    for depth, i in enumerate(idxs):
        if fam(node) != "structure":
            print("  level %d: %s, not a structure: stop" % (depth, fam(node)))
            return
        level(node, i, depth, 64 if depth > 0 else 1)
        try:
            ln = u(node + 8)
            st = u(node + 16)
        except gdb.MemoryError:
            return
        if i >= ln:
            print("  index %d beyond %d: stop" % (i, ln))
            return
        node = u(st + 8 * i)
        if node == 0:
            print("  child %d is empty: stop" % i)
            return
    print("  leaf: %s" % cell(node))


for p in paths:
    follow(p)
print("PATH WORDS done: %d paths (%s)" % (len(paths), mode))
