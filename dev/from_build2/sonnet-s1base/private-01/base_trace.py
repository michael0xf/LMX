# gdb (Python) trace of name resolution, launches and writes in a graph-program binary (or in the graph tool).
# The command file sets TRACE_OUT and WATCH (the names whose lookups are recorded). x64 ABI, no DWARF: rcx rdx r8 r9,
# the further arguments at [rsp+0x28], [rsp+0x30], ... on entry; a return is read at the return address of entry.
import gdb

OUT = open(TRACE_OUT, "w", encoding="utf-8", newline="\n")  # noqa: F821
NAMES = set(WATCH)  # noqa: F821


def number(expression):
    return int(gdb.parse_and_eval(expression)) & 0xFFFFFFFFFFFFFFFF


def word64(address):
    return number("*(unsigned long long*)%d" % address)


def low(value):
    return value & 0xFFFFFFFF


def text(address):
    if address == 0 or address == 0xFFFFFFFFFFFFFFFF:
        return "-"
    memory, found = gdb.selected_inferior(), b""
    while len(found) < 60:
        byte = bytes(memory.read_memory(address + len(found), 1))
        if byte == b"\0":
            break
        found += byte
    return found.decode("utf-8", errors="backslashreplace")


def kind(g, node):
    return low(number("((int(*)(void*,void*))lmx_graph_kind)((void*)%d,(void*)%d)" % (g, node)))


def name_of(g, node):
    return text(number("((char*(*)(void*,void*))lmx_graph_name_of)((void*)%d,(void*)%d)" % (g, node)))


def count(node):
    return number("((unsigned long long(*)(void*))lmx_graph_count)((void*)%d)" % node)


def get_in(g, node, index):
    return number("((void*(*)(void*,void*,unsigned long long))lmx_graph_get_in)((void*)%d,(void*)%d,%d)" % (g, node, index))


def node(g, address, parent=True):
    if address == 0:
        return "0"
    try:
        if kind(g, address) != 4:
            word = text(number("((char*(*)(void*,void*))lmx_graph_word_text)((void*)%d,(void*)%d)" % (g, address)))
            return "%#x kind %d%s" % (address, kind(g, address), "" if word == "-" else " " + word)
        said = "%#x(%s)" % (address, name_of(g, address))
        if parent:
            above = word64(address)
            said += " parent %s" % ("0" if above == 0 else "%#x(%s)" % (above, name_of(g, above) if kind(g, above) == 4 else "?"))
        return said
    except gdb.error:
        return "%#x unreadable" % address


def tree(g, root, depth=0, path="D"):
    lines = []
    for i in range(count(root)):
        child = get_in(g, root, i)
        if child and kind(g, child) == 4:
            label = path + "\\[%d]%s" % (i, name_of(g, child))
            above = word64(child)
            said = "0" if above == 0 else ("%#x" % above) + (" (its holder)" if above == root else " (NOT its holder)")
            lines.append("    built %s = %#x parent %s" % (label, child, said))
            if depth < 3:
                lines += tree(g, child, depth + 1, label)
    return lines


# name: (argument reader, return reader). An argument reader gives None to skip the event.
def named(position, extra=None):
    def read(a):
        name = text(a[position])
        if name not in NAMES:
            return None
        return "name %s%s" % (name, extra(a) if extra else ""), a
    return read


def pointer(a, value):
    return node(a[0], value)


def found_slot(slot_position):
    def read(a, value):
        at = word64(a[slot_position]) if a[slot_position] else 0
        return "count %d at %d" % (value, at)
    return read


def launch(code, data=None):
    def read(a):
        said = "code %s" % node(a[0], a[code])
        if data is not None:
            said += " | data %s" % node(a[0], a[data])
        return said, a
    return read


def status(a, value):
    return "status %d" % low(value)


def write(owner, slot):
    def read(a):
        return "owner %s slot %d" % (node(a[0], a[owner]), a[slot]), a
    return read


def binds(a):
    return "data %s" % node(a[0], a[1], False), a


def bound(a, value):
    said = "status %d" % low(value)
    if low(value) == 0 and count(a[2]) > 0:
        ordinal = word64(a[3])
        formal = text(number("((char*(*)(void*,void*,unsigned long long))lmx_graph_formal_name_at)((void*)%d,(void*)%d,%d)"
                             % (a[0], a[1], ordinal)))
        said += " | actual 0 -> formal %d named %s" % (ordinal, formal)
    return said


def opened(a):
    g, data, index, ordinal = a[0], a[2], a[4], a[6]
    field = get_in(g, data, index)
    return "data %s | field %d %s | ordinal %d" % (node(g, data, False), index, node(g, field, False), ordinal), a


def step(a):
    word = text(number("((char*(*)(void*,void*))lmx_graph_word_text)((void*)%d,(void*)%d)" % (a[0], a[2])))
    if word not in NAMES:
        return None
    return "owner %s step %s" % (node(a[0], a[1], False), word), a


def stepped(a, value):
    if value < count(a[1]):
        return "index %d -> %s" % (value, node(a[0], get_in(a[0], a[1], value)))
    return "no field"


def candidates(a, value):
    return "status %d candidates %d" % (low(value), word64(a[4]))


def prepared(a):
    return "data %s" % node(a[0], a[1], False), a


# LmxGraphInput (the arena header): ordinal 0, slot 8, holder 16, at 24, declared 32, name 40, formal 48.
def input_given(a, value):
    if low(value) != 1:
        return "no further input (%d)" % low(value)
    at = a[3]
    return "input ordinal %d formal %d slot %d name %s" % (word64(at), word64(at + 48), word64(at + 8), text(word64(at + 40)))


# The registry lookup of a launch's data and of a lexical level (s1 candidates): holder and at say where the answering
# declaration stands.
def visible(owner, limit, holder, at):
    def read(a, value):
        if value == 0:
            return "count 0"
        where = word64(a[holder])
        return "count %d holder %s at %d" % (value, node(a[0], where, False), word64(a[at]))
    return named(2 if owner == 1 else 3, lambda a: " | owner %s limit %d" % (node(a[0], a[owner], False), a[limit])), read


def opened_row(a):
    g, data, slot, ordinal = a[0], a[2], a[4], low(a[7])
    return "data %s | slot %d %s | ordinal %d" % (node(g, data, False), slot, node(g, get_in(g, data, slot), False),
                                                  ordinal), a


def parts(a):
    g, code, data, body = a[0], a[1], a[2], a[3]
    view = body == code and data != code
    return "code %s | data %s | body %s | branch %s" % (
        node(g, code), node(g, data), "code" if body == code else node(g, body, False),
        "view (inputs of data)" if view else "non-view (a row per field)"), a


TABLE = {
    "lmx_graph_work_open_parts": (parts, status),
    "lmx_graph_work_open_row": (opened_row, status),
    "lmx_graph_data_visible": visible(1, 3, 5, 6),
    "lmx_graph_work_data_visible": visible(2, 4, 6, 7),
    "lmx_graph_input_next": (prepared, input_given),
    "lmx_graph_select_binding": (named(2, lambda a: " | scope %s" % node(a[0], a[1], False)), pointer),
    "lmx_graph_input_row": (named(2), lambda a, v: "row %#x" % v),
    "lmx_graph_work_data_find_scope": (named(3, lambda a: " | owner %s" % node(a[0], a[2], False)), found_slot(4)),
    "lmx_graph_work_data_find": (named(3, lambda a: " | owner %s" % node(a[0], a[2], False)), found_slot(4)),
    "lmx_graph_data_find_scope": (named(2, lambda a: " | owner %s" % node(a[0], a[1], False)), found_slot(5)),
    "lmx_graph_space_binding": (named(2, lambda a: " | scope %s" % node(a[0], a[1], False)), pointer),
    "lmx_graph_work_method_scope": (named(2), pointer),
    "lmx_graph_space_find": (named(2, lambda a: " | scope %s" % node(a[0], a[1], False)), pointer),
    "lmx_graph_lexical_binding": (named(2, lambda a: " | scope %s" % node(a[0], a[1], False)), pointer),
    "lmx_graph_call_candidates": (named(2), candidates),
    "lmx_graph_operand_read": (named(2), status),
    "lmx_graph_step_index": (step, stepped),
    "lmx_graph_eval_structural": (launch(2), status),
    "lmx_graph_launch_structure_value": (launch(1), status),
    "lmx_graph_launch_prepared": (launch(1, 2), status),
    "lmx_graph_invoke_data_value": (launch(1, 2), status),
    "lmx_graph_bind_inputs": (binds, bound),
    "lmx_graph_work_open_marked": (opened, status),
    "lmx_graph_replace_leaf": (write(1, 2), status),
    "lmx_graph_assign_int": (write(1, 2), status),
    "lmx_graph_store_path_int": (write(1, 2), status),
}


S1 = False

# LmxGraphFrame: code 0, data 8, rows 16, count 24, capacity 32, activation 40, prior 48, body 56, lexical_scope 64.
def frame_of(g, frame):
    if frame == 0:
        return "frame 0"
    return "frame %#x(code %s; data %s; lexical_scope %s)" % (
        frame, node(g, word64(frame), False), node(g, word64(frame + 8), False), node(g, word64(frame + 64), False))


def record(g, value):
    return "0" if value == 0 else node(g, value)


def at_pointer(a, position):
    return word64(a[position]) if a[position] else 0


def work_row(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | %s" % (text(a[2]), frame_of(a[0], a[1])), a


def row_scope(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | scope %s | %s" % (text(a[2]), node(a[0], a[3], False), frame_of(a[0], a[1])), a


def row_found(a, value):
    return "row %#x" % value if value else "row 0"


def input_row(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | dynamic %d | activation %#x" % (text(a[2]), low(a[3]), a[1]), a


def space_binding(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | scope %s | dynamic %d" % (text(a[2]), node(a[0], a[1]), low(a[3])), a


def space_found(a, value):
    return "value %s | declared %s" % (record(a[0], value), record(a[0], at_pointer(a, 4)))


def chain(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | scope %s | prepare %d" % (text(a[2]), node(a[0], a[1]), low(a[6])), a


def chain_found(a, value):
    row = at_pointer(a, 3)
    return "value %#x | row %#x | declared %s | status %d" % (value, row, record(a[0], at_pointer(a, 5)),
                                                          low(at_pointer(a, 7)) if a[7] else 0)


def declared_check(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | declared %s" % (text(a[2]), record(a[0], a[1])), a


def record_check(a):
    return "declared %s" % record(a[0], a[1]), a


def lexical_check(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | scope %s" % (text(a[2]), node(a[0], a[1])), a


def yes(a, value):
    return "answer %d" % low(value)


def field_check(a):
    return "owner %s index %d" % (node(a[0], a[1], False), a[2]), a


def limit(a):
    return "owner %s child %s" % (node(a[0], a[1], False), node(a[0], a[2], False) if a[2] else "0"), a


def size(a, value):
    return "limit %d (count %d)" % (value, count(a[1]))


def method_scope(a):
    if text(a[2]) not in NAMES:
        return None
    return "name %s | dynamic %d | %s" % (text(a[2]), low(a[3]), frame_of(a[0], a[1])), a


def visible_s1(a):
    if text(a[3]) not in NAMES:
        return None
    return "name %s | owner %s | limit %d | dynamic %d" % (text(a[3]), node(a[0], a[2], False), a[4], low(a[5])), a


def visible_s1_found(a, value):
    if value == 0:
        return "count 0"
    holder, at = word64(a[6]), word64(a[7])
    return "count %d | holder %s at %d | declaration %s" % (value, node(a[0], holder), at,
                                                          record(a[0], get_in(a[0], holder, at)))


def find_base(a):
    if text(a[3]) not in NAMES:
        return None
    return "name %s | owner %s | dynamic %d" % (text(a[3]), node(a[0], a[2], False), low(a[5])), a


def find_base_found(a, value):
    if value == 0:
        return "count 0"
    at = word64(a[4])
    return "count %d | at %d | declaration %s" % (value, at, record(a[0], get_in(a[0], a[2], at)))


EXTRA_TABLE = {
    "lmx_graph_work_row": (work_row, row_found),
    "lmx_graph_work_row_scope": (row_scope, row_found),
    "lmx_graph_input_row": (input_row, row_found),
    "lmx_graph_space_binding": (space_binding, space_found),
    "lmx_graph_work_method_scope": (method_scope, space_found if False else pointer),
    "lmx_graph_select_binding": (chain, chain_found),
    "lmx_graph_lexical_binding": (chain, chain_found),
    "lmx_graph_lexical_private": (lexical_check, yes),
    "lmx_graph_declared_private": (declared_check, yes),
    "lmx_graph_record_private": (record_check, yes),
    "lmx_graph_field_private": (field_check, yes),
    "lmx_graph_field_limit": (limit, size),
}
if S1:
    EXTRA_TABLE["lmx_graph_work_data_visible"] = (visible_s1, visible_s1_found)
else:
    EXTRA_TABLE["lmx_graph_work_data_find_scope"] = (find_base, find_base_found)
for name in ("lmx_graph_data_visible", "lmx_graph_work_data_visible", "lmx_graph_work_data_find_scope",
             "lmx_graph_work_data_find", "lmx_graph_data_find_scope", "lmx_graph_space_find", "lmx_graph_step_index",
             "lmx_graph_work_open_marked", "lmx_graph_work_open_row", "lmx_graph_input_next"):
    TABLE.pop(name, None)
TABLE.update(EXTRA_TABLE)

class Return(gdb.Breakpoint):
    def __init__(self, address, stack, label, args, reader):
        super().__init__("*0x%x" % address, internal=True)
        self.stack, self.label, self.args, self.reader = stack, label, args, reader

    def stop(self):
        if number("$rsp") != self.stack + 8:
            return False
        pending.append(self)
        return True


pending = []
gdb.execute("set pagination off")
gdb.execute("set confirm off")
gdb.execute("starti", to_string=True)
entries = {}
for name in TABLE:
    try:
        address = number("(long long)&" + name)
    except gdb.error:
        # A candidate may not hold a function as its own symbol (renamed or inlined): said, not hidden.
        OUT.write("no symbol %s" % name + chr(10))
        continue
    entries[address] = name
    gdb.Breakpoint("*0x%x" % address)
serial, shown_tree = 0, False
while True:
    gdb.execute("continue", to_string=True)
    if gdb.selected_inferior().pid == 0:
        break
    value = number("$rax") if pending else 0
    answered = bool(pending)
    # A tail call returns for both frames at one stop: every pending return takes this value.
    while pending:
        done = pending.pop(0)
        try:
            said = done.reader(done.args, value)
        except gdb.error as error:
            said = "unreadable: %s" % error
        OUT.write("    <- %s %s\n" % (done.label, said))
        OUT.flush()
        done.delete()
    if answered:
        continue
    name = entries.get(number("$pc"))
    if name is None:
        continue
    rsp = number("$rsp")
    args = [number("$rcx"), number("$rdx"), number("$r8"), number("$r9")]
    args += [word64(rsp + 0x28 + 8 * i) for i in range(7)]
    reader, answer = TABLE[name]
    try:
        got = reader(args)
    except gdb.error as error:
        got = ("unreadable: %s" % error, args)
    if got is None:
        continue
    said, kept = got
    serial += 1
    # The data of the first body entered is D (the DATA of the launch D...): its written fields, as built.
    if name == "lmx_graph_invoke_data_value" and not shown_tree and args[2] != 0 and kind(args[0], args[2]) == 4:
        shown_tree = True
        OUT.write("    built data of the first entry = %#x" % args[2] + chr(10))
        OUT.write(chr(10).join(tree(args[0], args[2])) + chr(10))
    OUT.write("%d %s %s\n" % (serial, name[len("lmx_graph_"):], said))
    OUT.flush()
    Return(word64(rsp), rsp, "%d %s" % (serial, name[len("lmx_graph_"):]), kept, answer)
OUT.write("exit %s\n" % gdb.parse_and_eval("$_exitcode"))
