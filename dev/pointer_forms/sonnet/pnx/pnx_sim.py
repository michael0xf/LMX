"""Simulate PNX (the path returns the record, executes nothing) in the a4b interpreter: at each entry of lmx_graph_declared_value, if the written value of the declaration is NOT a reference atom
(a bare name, `@name`/`@(...)`, or a `\\` path), return at once with the record unchanged; a reference atom is resolved as now.
    gdb -batch -nx -x pnx_sim.py --args g.exe 0 entry 0 -- run row.lm3 1
Prints SKIP/KEEP per hit with the shape of the value."""
import gdb

gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.Breakpoint("*lmx_graph_declared_value")


def call(name, rettype, argtypes, *args):
    fn = "((%s (*)(%s))%s)" % (rettype, ",".join(argtypes), name)
    return gdb.parse_and_eval("%s(%s)" % (fn, ",".join(str(a) for a in args)))


def text(ptr):
    value = int(ptr) & 0xFFFFFFFFFFFFFFFF
    if value == 0:
        return ""
    return gdb.selected_inferior().read_memory(value, 40).tobytes().split(b"\0")[0].decode("latin-1")


def reg(name):
    return int(gdb.parse_and_eval("(unsigned long long)$" + name)) & 0xFFFFFFFFFFFFFFFF


def u(value):
    return int(value) & 0xFFFFFFFFFFFFFFFF


def kind(g, raw):
    return int(call("lmx_graph_kind", "int", ["long long", "long long"], g, raw))


def name_of(g, raw):
    return text(call("lmx_graph_name_of", "long long", ["long long", "long long"], g, raw))


def count(raw):
    return int(call("lmx_graph_count", "long long", ["long long"], raw))


def field(g, raw, i):
    return u(call("lmx_graph_get_in", "long long", ["long long", "long long", "long long"], g, raw, i))


def word(g, raw):
    return text(call("lmx_graph_word_text", "long long", ["long long", "long long"], g, raw))


def reference_atom(g, last):
    k = kind(g, last)
    if k == 2:
        return "name"
    if k == 4 and name_of(g, last) == "":
        c = count(last)
        if c == 1:
            return reference_atom(g, field(g, last, 0))
        if c == 2 and word(g, field(g, last, 0)) == "@":
            return "@atom"
        if c == 3 and word(g, field(g, last, 1)) == "\\":
            return "path"
    return ""


hits = 0
gdb.execute("run", to_string=True)
while hits < 400:
    try:
        pc = reg("pc")
    except gdb.error:
        break
    g, decl = reg("rcx"), reg("r8")
    n = count(decl)
    last = field(g, decl, n - 1)
    shape = reference_atom(g, last)
    hits += 1
    if shape:
        print("KEEP %s head=%s" % (shape, name_of(g, decl)))
    else:
        lk = kind(g, last)
        print("SKIP head=%s last(kind=%d name=%s count=%d)" % (name_of(g, decl), lk, name_of(g, last), count(last) if lk == 4 else 0))
        gdb.execute("set $rax = 0")
        gdb.execute("set $rip = *(unsigned long long*)$rsp")
        gdb.execute("set $rsp = $rsp + 8")
    try:
        gdb.execute("continue", to_string=True)
    except gdb.error:
        break
