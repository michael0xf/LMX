# Addresses of a reference, driven from gdb's Python instead of `run`. A path write of a reference
# (lmx_graph_store_path_reference: owner, slot and the reference value it is given) and a read through a reference
# (lmx_graph_reference_value: the reference cell and the copy cell it returns): for a pointer cell the payload is the
# first word of the cell. Windows x64: the first four arguments are rcx, rdx, r8, r9.
import gdb

PENDING = []
LIMIT = 400


def say(text):
    gdb.write(text + "\n")


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def kind(graph, cell):
    try:
        return int(gdb.parse_and_eval("lmx_graph_kind((LmxGraph *) %d, (void *) %d)" % (graph, cell)))
    except gdb.error:
        return -1


def word(cell):
    try:
        # LLP64: long is 32 bits wide here, a pointer word is unsigned long long
        return number("*(unsigned long long *) %d" % cell)
    except gdb.error:
        return 0


def integer(address):
    try:
        return int(gdb.parse_and_eval("*(int *) %d" % address))
    except gdb.error:
        return -1


class Ret(gdb.Breakpoint):
    def __init__(self, address, caller_sp, graph, cell):
        super().__init__("*%d" % address, internal=True)
        self.silent = True
        self.address = address
        self.caller_sp = caller_sp
        self.graph = graph
        self.cell = cell

    def stop(self):
        return int(gdb.parse_and_eval("$sp")) == self.caller_sp


for name in ("lmx_graph_store_path_reference", "lmx_graph_reference_value"):
    marker = gdb.Breakpoint(name, internal=True)
    marker.silent = True

gdb.execute("run")
count = 0
while gdb.selected_inferior().pid != 0 and count < LIMIT:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    pc = int(frame.pc())
    hit = [item for item in PENDING if item.is_valid() and item.address == pc and item.caller_sp == int(frame.read_register("sp"))]
    if hit:
        count += 1
        item = hit[0]
        returned = number("$rax")
        its_kind = kind(item.graph, returned)
        if its_kind >= 5 and its_kind <= 7:
            payload = word(returned)
            say("READ  cell 0x%x  kind %d  payload 0x%x  int there %d" % (item.cell, its_kind, payload, integer(payload)))
        item.delete()
        PENDING.remove(item)
    else:
        name = frame.name()
        if name == "lmx_graph_store_path_reference":
            count += 1
            graph, given = number("$rcx"), number("$r9")
            given_kind = kind(graph, given)
            payload = word(given) if given_kind >= 5 and given_kind <= 9 else 0
            say("STORE owner 0x%x slot %d  value cell 0x%x kind %d payload 0x%x int there %d" % (number("$rdx"), number("$r8"), given, given_kind, payload, integer(payload)))
        elif name == "lmx_graph_reference_value":
            older = frame.older()
            item = Ret(int(older.pc()), int(older.read_register("sp")), number("$rcx"), number("$rdx"))
            PENDING.append(item)
        else:
            say("STOP at %s" % name)
            break
    try:
        gdb.execute("continue", to_string=True)
    except gdb.error as error:
        say("END: %s" % str(error)[:100])
        break
say("TRACE END events %d" % count)
