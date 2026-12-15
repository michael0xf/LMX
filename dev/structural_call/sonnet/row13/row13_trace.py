# gdb (Python): entries and returns of the selection functions of the record of call. The command file sets TRACE_OUT.
# No DWARF: x64 ABI, rcx rdx r8 r9, the fifth argument at [rsp+0x28] and the sixth at [rsp+0x30] on entry. A return is
# read at the return address taken at [rsp] on entry.
import gdb

OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")  # noqa: F821


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def word64(address):
    return number("*(unsigned long long*)%d" % address)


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


def describe(g, node, depth=0):
    if node == 0:
        return "0"
    word = text(number("((char*(*)(void*,void*))lmx_graph_word_text)((void*)%d,(void*)%d)" % (g, node)))
    if word != "-":
        return word
    kind = number("((int(*)(void*,void*))lmx_graph_kind)((void*)%d,(void*)%d)" % (g, node)) & 0xFFFFFFFF
    if kind != 4:
        return "kind%d" % kind
    count = number("((unsigned long long(*)(void*))lmx_graph_count)((void*)%d)" % node)
    head = text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, node)))
    if depth >= 2:
        return "%s{%d}" % ("" if head == "-" else head, count)
    inner = [describe(g, number("((void*(*)(void*,void*,unsigned long long))lmx_graph_get_in)((void*)%d,(void*)%d,%d)"
                                % (g, node, i)), depth + 1) for i in range(count)]
    return "%s{%s}" % ("" if head == "-" else head, "; ".join(inner))


class Return(gdb.Breakpoint):
    def __init__(self, address, stack, said, status):
        super().__init__("*0x%x" % address, internal=True)
        self.stack, self.said, self.status = stack, said, status

    def stop(self):
        if number("$rsp") != self.stack + 8:
            return False
        pending.append(self)
        return True


def entry(name, g):
    rcx, rdx, r8, r9, rsp = (number(r) for r in ("$rcx", "$rdx", "$r8", "$r9", "$rsp"))
    status = 0
    if name == "lmx_graph_call_record_reading":
        said = "head %s expression %s" % (text(r8), describe(rcx, r9))
    elif name == "lmx_graph_receiver_opened":
        said = "head %s value %s" % (text(r8), describe(rcx, r9))
    elif name == "lmx_graph_receiver_form_of":
        said = "expression %s" % describe(rcx, r8)
        status = word64(rsp + 0x30)
    elif name == "lmx_graph_field_structure":
        said = "field %s" % describe(rcx, r8)
    elif name == "lmx_graph_operand_read":
        said = "name %s" % text(r8)
    elif name == "lmx_graph_application_head":
        said = "head_name %s head_expr %s" % (text(r8), describe(rcx, r9) if r8 == 0 else "-")
    elif name == "lmx_graph_call_explicit":
        said = "chosen %s" % describe(rcx, r8)
    else:
        said = ""
    return said, status


NAMES = ("lmx_graph_call_record_reading", "lmx_graph_receiver_opened", "lmx_graph_receiver_form_of",
         "lmx_graph_field_structure", "lmx_graph_operand_read", "lmx_graph_application_head",
         "lmx_graph_call_explicit", "lmx_graph_eval_explicit_call_value")
pending = []
gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
entries = {}
for name in NAMES:
    address = number("(long long)&" + name)
    entries[address] = name
    gdb.Breakpoint("*0x%x" % address)
depth_lines = 0
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    if pending:
        done = pending.pop()
        value = number("$rax") & 0xFFFFFFFF
        extra = ""
        if done.status:
            extra = " status %d" % (number("*(int*)%d" % done.status) & 0xFFFFFFFF)
        name = done.said.split(" ")[0]
        shown = "%#x" % number("$rax") if name == "lmx_graph_receiver_form_of" else "%d" % value
        OUT.write("    <- %s returns %s%s\n" % (name, shown, extra))
        OUT.flush()
        done.delete()
        continue
    name = entries.get(number("$pc"))
    if name is None:
        continue
    try:
        said, status = entry(name, number("$rcx"))
    except gdb.error as error:
        said, status = "unreadable: %s" % error, 0
    OUT.write("%s %s\n" % (name, said))
    OUT.flush()
    stack = number("$rsp")
    Return(word64(stack), stack, "%s %s" % (name, said), status)
OUT.write("exit %s\n" % gdb.parse_and_eval("$_exitcode"))
