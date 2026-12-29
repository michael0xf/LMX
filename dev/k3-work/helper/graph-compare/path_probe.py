# path_probe.py (helper, 29 December 2026; fifth's request for the so2 build): read only. At one stop (PROBE_MODE: 'compile' = the translation's graph at the
# entry of Tool\arena_root_made\compile, arena and root by name; 'product' = the product start, arena and lm0_graph) it follows each path of the file PROBE_PATHS
# (lines like R.460.0.25.9.37.1.0.0.0) from the root. For each node on the way it prints the family, the length, and the text it holds (characters text,
# or the characters record a length or storage field points to); for a structure it prints the first 12 children with their families and texts, so that the
# names along a path can be read. The leaf is printed the same way. Nothing is written except this output.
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
paths_file = os.environ.get("PROBE_PATHS", "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/paths-so2.txt")
paths = [line.strip() for line in open(paths_file) if line.strip()]


def fam(rec):
    if rec < 0x10000:
        return "small(%d)" % rec
    try:
        return names.get(walk_place.family_of(rec), "?")
    except (gdb.MemoryError, OverflowError):
        return "bad"


def held(rec):
    via, text = walk_place.text_of(rec, sealed, ordinary, names)
    return "" if via == "none" else " holds %s %r" % (via, text)


def node_line(rec):
    f = fam(rec)
    try:
        length = u(rec + 8)
        storage = u(rec + 16)
    except gdb.MemoryError:
        return "%s unreadable" % f
    if f == "characters":
        own = walk_place.own_text(rec)
        return "characters(len %d) %r" % (length, own)
    return "%s(len %d, storage %x)%s" % (f, length, storage, held(rec))


def children_line(rec, cap=12):
    try:
        length = u(rec + 8)
        storage = u(rec + 16)
    except gdb.MemoryError:
        return "unreadable"
    out = []
    for i in range(min(length, cap)):
        try:
            c = u(storage + 8 * i)
        except gdb.MemoryError:
            out.append("%d:unreadable" % i)
            continue
        if c == 0:
            out.append("%d:0" % i)
        elif fam(c) == "characters":
            out.append("%d:characters%r" % (i, walk_place.own_text(c)))
        else:
            out.append("%d:%s%s" % (i, fam(c), held(c)))
    return "; ".join(out) + (" ..." if length > cap else "")


def follow(path):
    parts = path.split(".")
    idxs = [int(x) for x in parts[1:]]
    print("PATH %s (%s)" % (path, mode))
    node = root_val
    for depth, i in enumerate(idxs):
        print("  %d %s" % (depth, node_line(node)))
        if fam(node) == "structure":
            print("     children: %s" % children_line(node))
        try:
            length = u(node + 8)
            storage = u(node + 16)
        except gdb.MemoryError:
            print("     unreadable at depth %d: stop" % depth)
            return
        if i >= length:
            print("     index %d beyond length %d: stop" % (i, length))
            return
        try:
            node = u(storage + 8 * i)
        except gdb.MemoryError:
            print("     child %d unreadable: stop" % i)
            return
        if node == 0:
            print("     child %d is empty: stop" % i)
            return
    print("  leaf %s" % node_line(node))
    if fam(node) == "structure":
        print("     children: %s" % children_line(node))


for p in paths:
    follow(p)
print("PATH PROBE done: %d paths (%s)" % (len(paths), mode))
