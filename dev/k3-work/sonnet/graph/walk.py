# walk.py (run inside gdb): every allocation of the kernel while a text is read, with the address it returned, and a walk of the graph the reader gave
import gdb, re
active = [False]
allocs = []
inf = lambda: gdb.selected_inferior()
def u64(a):
    return int.from_bytes(inf().read_memory(a, 8).tobytes(), "little")
def reg(n):
    return int(gdb.parse_and_eval("$" + n)) & 0xffffffffffffffff
def stack():
    out, f = [], gdb.newest_frame().older()
    while f is not None and len(out) < 7:
        n = f.name() or "?"
        n = re.sub(r"_[0-9a-f]{16}$", "", n)
        out.append(n[2:] if n.startswith("l_") else n)
        f = f.older()
    return out
class Ret(gdb.FinishBreakpoint):
    def __init__(self, rec):
        super().__init__(gdb.newest_frame(), internal=True)
        self.rec, self.silent = rec, True
    def stop(self):
        self.rec["ret"] = reg("rax")
        return False
class Alloc(gdb.Breakpoint):
    def __init__(self, sym, kind):
        super().__init__("*" + sym, internal=False)
        self.kind, self.silent = kind, True
    def stop(self):
        if active[0]:
            size = reg("rsi") if self.kind == "A" else (reg("rdi") * reg("rsi") if self.kind == "H" else reg("rdi"))
            rec = {"kind": self.kind, "size": size, "stack": stack(), "ret": 0}
            allocs.append(rec)
            Ret(rec)
        return False
def describe(v, fam_struct, seen, out, depth):
    if v == 0 or v in seen:
        return
    seen[v] = True
    t = u64(v - 8)
    try:
        fields = u64(t + 16)
        fam = u64(fields)
    except gdb.MemoryError:
        out.append((v, depth, "no TypeRef before it", 0, 0))
        return
    if fam == fam_struct:
        length, storage = u64(v + 8), u64(v + 16)
        out.append((v, depth, "Structure", length, storage))
        for i in range(length):
            describe(u64(storage + 8 * i), fam_struct, seen, out, depth + 1)
    else:
        size = 0
        try:
            size = u64(u64(fields + 8))
        except gdb.MemoryError:
            pass
        kind = "scalar" if fam == t else "family %#x" % fam
        out.append((v, depth, kind, size, t))
class Begin(gdb.Breakpoint):
    def stop(self):
        allocs.clear()
        active[0] = True
        return False
class End(gdb.Breakpoint):
    def stop(self):
        active[0] = False
        number, root = reg("rdi"), reg("rsi")
        root_type = u64(root - 8)
        fam_struct = u64(u64(root_type + 16))
        seen, out = {}, []
        describe(root, fam_struct, seen, out, 0)
        print("=== TEXT %d root %#x" % (number, root))
        for v, depth, kind, a, b in out:
            if kind == "Structure":
                print("G %s%#x Structure length %d storage %#x" % ("  " * depth, v, a, b))
            else:
                print("G %s%#x %s bytes %d type %#x" % ("  " * depth, v, kind, a, b))
        values, storages = set(), set()
        for v, depth, kind, a, b in out:
            values.add(v)
            if kind == "Structure":
                storages.add(b)
        for r in allocs:
            stays = "stays" if r["ret"] + 8 in values or r["ret"] in storages else "-"
            extra = ""
            if r["size"] == 88:
                words = [u64(r["ret"] + 8 * i) for i in range(11)]
                marks = []
                for i, w in enumerate(words):
                    if w in values:
                        marks.append("w%d=graph %#x" % (i, w))
                    elif w in storages:
                        marks.append("w%d=storage %#x" % (i, w))
                    else:
                        s = text_of(w)
                        if s is not None:
                            marks.append("w%d=%r" % (i, s))
                extra = " names[" + "; ".join(marks) + "]"
            print("R %s %d %#x %s | %s%s" % (r["kind"], r["size"], r["ret"], stays, " < ".join(r["stack"][:6]), extra))
        return False
def text_of(p):
    try:
        length, st = u64(p + 8), u64(p + 16)
        if 0 < length < 40:
            b = inf().read_memory(st, length).tobytes()
            if all(32 <= c < 127 for c in b):
                return b.decode()
    except gdb.MemoryError:
        pass
    return None
Begin("*l_GraphByBook_mark_begin_SYM").silent = True
End("*l_GraphByBook_mark_end_SYM").silent = True
Alloc("l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1", "A")
Alloc("l_Memory_count_size_allocate_c1ab9e6532ce80ce", "H")
Alloc("l_Memory_bytes_allocate_4873c9a2f923c268", "B")
