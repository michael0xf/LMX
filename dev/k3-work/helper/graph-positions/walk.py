# walk.py (helper, 29 December 2026; fifth's probe «один ли порядок построения», through fable_pc): a breadth-first walk of the kernel's graph, read from the
# memory of a stopped process. Facts (fifth, 29 December): a record KernelLmx is {parent, length, storage}, eight bytes each; the TYPE word of a record lies
# just before it, *(void**)(rec - 8) (records.lm2:117, type_of); the children of a Structure are ((void**)storage)[i] for i < length. A child is walked only if
# its TYPE word equals the root's (a Structure), its address lies in a chunk of the arena and it was not seen. The chunks are arena->first and then
# KernelChunk.next; a chunk holds the addresses [bytes, bytes + used). Nothing from the C API is used (lmx_count and lmx_at are not touched).
# One line per record, in breadth-first order: path (R for the root, R.i.j for children by index), chunk number along the chain (1-based, 0 outside any),
# offset = address - chunk->bytes. The last line is a comment with the counts. Run only through probe_tool.gdb or probe_product.gdb.
import struct
import gdb

LIMIT = 2000


def _u64(addr):
    return struct.unpack("<Q", gdb.selected_inferior().read_memory(addr, 8).tobytes())[0]


def _chunks(arena):
    out = []
    c = arena["first"]
    n = 0
    while int(c) != 0:
        n += 1
        lo = int(c["bytes"])
        out.append((n, lo, lo + int(c["used"])))
        c = c["next"]
    return out


def _locate(addr, chunks):
    for n, lo, hi in chunks:
        if lo <= addr < hi:
            return n, addr - lo
    return 0, 0


def run(arena_expr, root_expr):
    arena = gdb.parse_and_eval(arena_expr)
    root = int(gdb.parse_and_eval(root_expr))
    chunks = _chunks(arena)
    root_type = _u64(root - 8)
    seen = set([root])
    queue = [(root, "R")]
    head = 0
    lines = []
    while head < len(queue) and len(lines) < LIMIT:
        addr, path = queue[head]
        head += 1
        n, off = _locate(addr, chunks)
        lines.append("%s\t%d\t%d" % (path, n, off))
        length = _u64(addr + 8)
        storage = _u64(addr + 16)
        for i in range(length):
            try:
                child = _u64(storage + 8 * i)
                if child == 0 or child in seen:
                    continue
                seen.add(child)
                if _u64(child - 8) != root_type:
                    continue
                if _locate(child, chunks)[0] == 0:
                    continue
            except gdb.MemoryError:
                continue
            queue.append((child, "%s.%d" % (path, i)))
    for line in lines:
        print(line)
    print("# records %d, chunks %d, root type word %x" % (len(lines), len(chunks), root_type))
