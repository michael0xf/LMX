# gdb (Python): how a call head and a call operand written as a path are read in the S0 programs.
# The command file sets TRACE_OUT. x64: rcx g, rdx scope, r8 third argument, r9 fourth.
#   lmx_graph_application_head(g, scope, head_name, head_expr, out)
#   lmx_graph_launch_operand(g, scope, raw, out)
#   lmx_graph_read_received_value(g, scope, raw, contract, out)
#   lmx_graph_eval_record(g, scope, raw, out) and lmx_graph_eval_value(g, scope, raw, out)
# Only reads whose node names the word add are written (and every application head).
import gdb

OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")  # noqa: F821


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def text(address):
    if address == 0:
        return "-"
    memory, found = gdb.selected_inferior(), b""
    while len(found) < 60:
        byte = bytes(memory.read_memory(address + len(found), 1))
        if byte == b"\0":
            break
        found += byte
    return found.decode("utf-8", errors="backslashreplace")


def kind(g, node):
    return number("((int(*)(void*,void*))lmx_graph_kind)((void*)%d,(void*)%d)" % (g, node)) & 0xFFFFFFFF


def word(g, node):
    return text(number("((char*(*)(void*,void*))lmx_graph_word_text)((void*)%d,(void*)%d)" % (g, node)))


def describe(g, node, depth=0):
    if node == 0:
        return "0"
    said = word(g, node)
    if said != "-":
        return "word " + said
    what = kind(g, node)
    if what != 4:
        return "kind %d" % what
    count = number("((unsigned long long(*)(void*))lmx_graph_count)((void*)%d)" % node)
    head = text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, node)))
    if depth >= 2:
        return "Lmx of %d fields" % count
    inner = [describe(g, number("((void*(*)(void*,void*))lmx_graph_get)((void*)%d,(void*)%d)" % (node, i)), depth + 1)
             for i in range(0)]
    for i in range(count):
        item = number("((void*(*)(void*,void*,unsigned long long))lmx_graph_get_in)((void*)%d,(void*)%d,%d)"
                      % (g, node, i))
        inner.append(describe(g, item, depth + 1))
    return "node %#x head %s, %d fields [%s]" % (node, head, count, "; ".join(inner))


gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
entries = {}
for name in ("lmx_graph_application_head", "lmx_graph_launch_operand", "lmx_graph_read_received_value",
             "lmx_graph_eval_record", "lmx_graph_eval_value"):
    address = number("(long long)&" + name)
    entries[address] = name
    gdb.Breakpoint("*0x%x" % address)
count = 0
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    name = entries.get(number("$pc"))
    if name is None:
        continue
    g, third, fourth = number("$rcx"), number("$r8"), number("$r9")
    try:
        if name == "lmx_graph_application_head":
            said = "head_name %s | head_expr %s" % (text(third), describe(g, fourth) if third == 0 else "-")
        elif name == "lmx_graph_read_received_value":
            said = "contract %d raw %s" % (fourth & 0xFFFFFFFF, describe(g, third))
        else:
            said = "raw %s" % describe(g, third)
    except gdb.error as error:
        said = "unreadable: %s" % error
    if name != "lmx_graph_application_head" and "word add" not in said:
        continue
    caller = gdb.execute("backtrace 2", to_string=True).split("\n")[1].split(" in ")[-1].split(" ")[0]
    count += 1
    OUT.write("%d %s from %s: %s\n" % (count, name, caller, said))
    OUT.flush()
OUT.write("reads: %d | exit %s\n" % (count, gdb.parse_and_eval("$_exitcode")))
