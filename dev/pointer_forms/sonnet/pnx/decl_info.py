"""gdb -batch -nx -x decl_info.py --args g.exe 0 entry 0 -- run row.lm3 1 : at each hit of lmx_graph_declared_value print the declaration that the path read executes:
the head word, its field count, and for its last operand (the written value) the kind, the name_of, the count and the word of its first field. Windows x64: rcx = g, rdx = owner, r8 = declaration."""
import gdb

gdb.execute("set pagination off")
gdb.Breakpoint("lmx_graph_declared_value")


def call(name, rettype, argtypes, *args):
    fn = "((%s (*)(%s))%s)" % (rettype, ",".join(argtypes), name)
    return gdb.parse_and_eval("%s(%s)" % (fn, ",".join(str(a) for a in args)))


def text(ptr):
    value = int(ptr) & 0xFFFFFFFFFFFFFFFF
    if value == 0:
        return ""
    try:
        return gdb.selected_inferior().read_memory(value, 40).tobytes().split(b"\0")[0].decode("latin-1")
    except gdb.error:
        return "?"


def reg(name):
    return int(gdb.parse_and_eval("(unsigned long long)$" + name)) & 0xFFFFFFFFFFFFFFFF


def describe(g, raw):
    kind = int(call("lmx_graph_kind", "int", ["long long", "long long"], g, raw))
    name = text(call("lmx_graph_name_of", "long long", ["long long", "long long"], g, raw))
    count = int(call("lmx_graph_count", "long long", ["long long"], raw)) if kind == 4 else 0
    word = ""
    if kind == 2:
        word = text(call("lmx_graph_word_text", "long long", ["long long", "long long"], g, raw))
    return kind, name, count, word


seen = 0
while seen < 200:
    seen += 1
    try:
        gdb.execute("run" if seen == 1 else "continue", to_string=True)
    except gdb.error:
        break
    try:
        pc = reg("pc")
    except gdb.error:
        break
    g, decl = reg("rcx"), reg("r8")
    try:
        n = int(call("lmx_graph_count", "long long", ["long long"], decl))
        head = describe(g, decl)
        last = call("lmx_graph_get_in", "long long", ["long long", "long long", "long long"], g, decl, n - 1)
        lk, ln, lc, lw = describe(g, int(last) & 0xFFFFFFFFFFFFFFFF)
        first = ""
        if lk == 4 and lc >= 1:
            f0 = call("lmx_graph_get_in", "long long", ["long long", "long long", "long long"], g, int(last) & 0xFFFFFFFFFFFFFFFF, 0)
            fk, fn, fc, fw = describe(g, int(f0) & 0xFFFFFFFFFFFFFFFF)
            first = "first(kind=%d name=%s count=%d word=%s)" % (fk, fn, fc, fw)
        print("HIT head=%s fields=%d last(kind=%d name=%s count=%d word=%s) %s" % (head[1], n, lk, ln, lc, lw, first))
    except gdb.error as error:
        print("HIT ? %s" % error)
