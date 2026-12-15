
import gdb
import re

OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")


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


def symbol_at(address):
    return gdb.execute("info symbol 0x%x" % address, to_string=True).split(" in ")[0].strip()


class Point(gdb.Breakpoint):
    def __init__(self, address):
        super().__init__("*0x%x" % address, internal=True)

    def stop(self):
        return True


gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
invoke = number("(long long)&lmx_graph_invoke_data_value")
after, indirect, targets = {}, {}, {}
for name in EXPAND:
    listing = gdb.execute("disassemble %s" % name, to_string=True)
    rows = []
    for line in listing.split("\n"):
        match = re.match(r"^\s*0x([0-9a-f]+) <\+(\d+)>:\s+(\S+)\s*(.*)$", line)
        if match:
            rows.append((int(match.group(1), 16), int(match.group(2)), match.group(3), match.group(4)))
    calls = 0
    for index, (address, offset, mnemonic, operand) in enumerate(rows[:-1]):
        if not mnemonic.startswith("call"):
            continue
        calls += 1
        back = rows[index + 1][0]
        label = re.search(r"<([^>+]+)(?:\+\d+)?>", operand)
        after[back] = (name, offset, label.group(1) if label else None, address)
        if not label:
            indirect[address] = (name, offset, operand)
    OUT.write("expanded %s: %d instructions, %d calls\n" % (name, len(rows), calls))
gate = gdb.Breakpoint("*0x%x" % invoke)
points, outer, active = [], None, False
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    pc, rsp = number("$pc"), number("$rsp")
    if not active:
        if pc != invoke:
            continue
        g, code = number("$rcx"), number("$rdx")
        gate.enabled = False
        name = text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, code)))
        gate.enabled = True
        OUT.write("invoke_data_value code %s\n" % name)
        if name != "wrong":
            continue
        active, gate.enabled = True, False
        back = word64(rsp)
        outer = (back, rsp)
        points = [Point(address) for address in set(after) | set(indirect) | {back}]
        continue
    value = number("$rax") & 0xFFFFFFFF
    if pc == outer[0] and rsp == outer[1] + 8:
        OUT.write("lmx_graph_invoke_data_value answers %d\n" % value)
        active = False
        for each in points:
            each.delete()
        continue
    if pc in indirect:
        name, offset, operand = indirect[pc]
        register = re.search(r"\*%(\w+)", operand)
        targets[pc] = symbol_at(number("$%s" % register.group(1))) if register else operand
    if pc in after:
        name, offset, target, address = after[pc]
        said = target or targets.get(address, "indirect")
        OUT.write("%s+%d call %s = %d\n" % (name, offset, said, value))
        OUT.flush()
OUT.write("exit %s\n" % gdb.parse_and_eval("$_exitcode"))
