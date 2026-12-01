# coder: a focused gdb driver (Python) for case 122 of dyn/graph_call_frames: at every entry of the frame opening,
# the index write and the row load of the kernel print the arguments, the names and kinds they resolve to; at the
# index write and at every later load it prints the frame of the call: its data D, D[0] (the retained declaration P),
# P[1] and every work row with its cell; then continue. Read the command file that sources it.
import re

import gdb

gdb.execute("set pagination off")
gdb.execute("set confirm off")
FUNCTIONS = ["lmx_graph_work_open_parts", "lmx_graph_index_write_parts", "lmx_graph_work_load"]
for name in FUNCTIONS:
    mark = gdb.Breakpoint(name, internal=True)
    mark.silent = True
state = {"hits": {}, "written": 0, "frame": "0", "data": "0", "graph": "0"}
gdb.execute("run")


def args_of(frame):
    found = {}
    for line in gdb.execute("info args", to_string=True).splitlines():
        match = re.match(r"(l2_p\d+_\d+_(\w+)) = (.*)", line.strip())
        if match:
            found[match.group(2)] = (match.group(1), match.group(3).split(" ", 1)[0])
    return found


def call(text):
    try:
        return str(gdb.parse_and_eval(text))
    except gdb.error as error:
        return "?" + str(error)[:70]


def kind(graph, value):
    if value in ("0", "0x0"):
        return "0"
    return call("lmx_graph_kind(%s, (void *) %s)" % (graph, value))


def named(graph, value):
    if value in ("0", "0x0"):
        return "0"
    text = call('(char *) lmx_graph_name_of(%s, (void *) %s)' % (graph, value))
    if text == "0x0":
        return "-(" + value + ")"
    try:
        return gdb.parse_and_eval('(char *) lmx_graph_name_of(%s, (void *) %s)' % (graph, value)).string() + "(" + value + ")"
    except gdb.error:
        return text + "(" + value + ")"


def field(graph, holder, index):
    if holder in ("0", "0x0"):
        return "0"
    return call("(void *) lmx_graph_get_in(%s, (Lmx *) %s, %dU)" % (graph, holder, index))


def frame_now(label):
    graph, data, frame = state["graph"], state["data"], state["frame"]
    first = field(graph, data, 0)
    second = field(graph, first, 1)
    gdb.write("   %s: D=%s | D[0]=%s kind %s | D[0][1]=%s kind %s\n" % (label, data, first, kind(graph, first), second, kind(graph, second)))
    base = "((LmxGraphFrame *) %s)" % frame
    count = int(gdb.parse_and_eval(base + "->count"))
    for index in range(count):
        row = base + "->rows[%d]" % index
        cell = str(gdb.parse_and_eval("(void *) %s.cell" % row))
        try:
            loaded = str(gdb.parse_and_eval("%s.loaded" % row))
        except gdb.error:
            loaded = "?"
        gdb.write("   row %d: cell=%s kind %s name %s loaded %s%s\n" % (
            index, cell, kind(graph, cell), named(graph, cell), loaded,
            "  <-- D[0]" if cell == first else ("  <-- P[1]" if cell == second else "")))


shown = 0
while gdb.selected_inferior().pid != 0 and shown < 60:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    name = frame.name()
    if name not in FUNCTIONS:
        gdb.write("STOP at %s\n" % name)
        break
    number = state["hits"].get(name, 0) + 1
    state["hits"][name] = number
    args = args_of(frame)
    graph = "(LmxGraph *) " + args["g"][1] if "g" in args else state["graph"]
    if name == "lmx_graph_work_open_parts":
        state["frame"] = args["frame"][1]
        state["data"] = args["data"][1]
        state["graph"] = graph
        gdb.write("OPEN #%d code=%s data=%s body=%s\n" % (
            number, named(graph, args["code"][1]), named(graph, args["data"][1]), named(graph, args["body"][1])))
    elif name == "lmx_graph_index_write_parts":
        state["written"] = 1
        gdb.write("INDEX-WRITE #%d value=%s magnitude=%s negative=%s source=%s | kind of value %s, kind of source %s\n" % (
            number, named(graph, args["value"][1]), args["magnitude"][1], args["negative"][1], named(graph, args["source"][1]),
            kind(graph, args["value"][1]), kind(graph, args["source"][1])))
        frame_now("at the index write")
    else:
        if state["written"]:
            place = args["place"][0]
            gdb.write("LOAD #%d row=%s | kind of the row %s\n" % (number, args["place"][1], kind(graph, "%s[0]" % place)))
            frame_now("before the load")
    shown += 1
    try:
        gdb.execute("continue")
    except gdb.error as error:
        gdb.write("error on continue: %s\n" % str(error)[:160])
        break
gdb.write("EXITED or limit: shown %d, hits %s\n" % (shown, state["hits"]))
