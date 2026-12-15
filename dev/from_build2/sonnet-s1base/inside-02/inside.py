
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


class Enter(gdb.Breakpoint):
    def __init__(self, address, name):
        super().__init__("*0x%x" % address, internal=True)
        self.name = name

    def stop(self):
        return True


class Return(gdb.Breakpoint):
    def __init__(self, address, stack, name):
        super().__init__("*0x%x" % address, internal=True)
        self.stack, self.name = stack, name

    def stop(self):
        return number("$rsp") == self.stack + 8


gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
listing = gdb.execute("info functions ^lmx_", to_string=True) + gdb.execute("info functions ^l2_", to_string=True)
symbols = {}
for line in listing.split("\n"):
    match = re.match(r"^0x([0-9a-f]+)\s+((?:lmx_|l2_)\w+)\s*$", line)
    if match:
        symbols[int(match.group(1), 16)] = match.group(2)
OUT.write("symbols %d\n" % len(symbols))
invoke = number("(long long)&lmx_graph_invoke_data_value")
gate = gdb.Breakpoint("*0x%x" % invoke)
entries, returns, active, said = [], [], False, 0
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    pc, rsp = number("$pc"), number("$rsp")
    if not active:
        if pc != invoke:
            continue
        g, code = number("$rcx"), number("$rdx")
        name = text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, code)))
        OUT.write("invoke_data_value code %s\n" % name)
        if name != "wrong":
            continue
        active = True
        gate.enabled = False
        returns.append(Return(word64(rsp), rsp, "lmx_graph_invoke_data_value"))
        entries = [Enter(address, symbol) for address, symbol in symbols.items()]
        continue
    value = number("$rax") & 0xFFFFFFFF
    done = False
    while returns and returns[-1].is_valid() and returns[-1].location == "*0x%x" % pc and rsp == returns[-1].stack + 8:
        last = returns.pop()
        OUT.write("%s<- %s = %d\n" % ("  " * len(returns), last.name, value))
        # A tail call returns for both frames at one stop.
        while returns and returns[-1].stack == last.stack:
            twin = returns.pop()
            OUT.write("%s<- %s = %d (same return)\n" % ("  " * len(returns), twin.name, value))
            twin.delete()
        last.delete()
        done = True
    OUT.flush()
    if not returns:
        active = False
        for each in entries:
            each.delete()
        continue
    if done:
        continue
    symbol = symbols.get(pc)
    if symbol is None:
        continue
    said += 1
    if said > 20000:
        OUT.write("stopped after 20000 entries\n")
        break
    OUT.write("%s%s (from %s)\n" % ("  " * len(returns), symbol,
                                      gdb.execute("info symbol 0x%x" % word64(rsp), to_string=True).split(" in ")[0].strip()))
    returns.append(Return(word64(rsp), rsp, symbol))
OUT.write("exit %s\n" % gdb.parse_and_eval("$_exitcode"))
