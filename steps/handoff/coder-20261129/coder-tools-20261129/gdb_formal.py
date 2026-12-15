# coder: a focused gdb driver (Python): at every entry of lmx_graph_admit_field print the index, the kind of the formal
# the data give it, its name, its count and the kind of the actual; then continue. Read the command file that sources it.
import re

import gdb

gdb.execute("set pagination off")
gdb.execute("set confirm off")
marker = gdb.Breakpoint("lmx_graph_admit_field", internal=True)
marker.silent = True
gdb.execute("run")
shown = 0
while gdb.selected_inferior().pid != 0 and shown < 12:
    frame = gdb.newest_frame()
    if frame is None or frame.pc() is None:
        break
    if frame.name() != "lmx_graph_admit_field":
        gdb.write("STOP at %s\n" % frame.name())
        break
    args = {}
    for line in gdb.execute("info args", to_string=True).splitlines():
        match = re.match(r"(l2_p\d+_\d+_(\w+)) = (.*)", line.strip())
        if match:
            args[match.group(2)] = (match.group(1), match.group(3).split(" ", 1)[0])
    try:
        g, code, data, index, actual = (args[key][0] for key in ("g", "code", "args", "index", "actual"))
        gdb.write("admit_field: code=%s index=%s actual_kind=%s\n" % (
            gdb.parse_and_eval("(char *) lmx_graph_name_of(%s, %s)" % (g, code)).string(),
            gdb.parse_and_eval(index), gdb.parse_and_eval("lmx_graph_kind(%s, %s)" % (g, args["actual"][0]))))
        formal = "(void *) lmx_graph_formal_raw(%s, %s, %s)" % (g, data, index)
        name_text = gdb.parse_and_eval("(char *) lmx_graph_name_of(%s, %s)" % (g, formal))
        gdb.write("   formal=%s kind=%d count=%d name=%s\n" % (
            str(gdb.parse_and_eval(formal)),
            int(gdb.parse_and_eval("lmx_graph_kind(%s, %s)" % (g, formal))),
            int(gdb.parse_and_eval("lmx_graph_count(%s, (Lmx *) %s)" % (g, formal))),
            name_text.string() if int(name_text) != 0 else "-"))
    except gdb.error as error:
        gdb.write("   error %s\n" % str(error)[:160])
    shown += 1
    try:
        gdb.execute("continue", to_string=True)
    except gdb.error as error:
        gdb.write("CONTINUE END: %s\n" % str(error)[:120])
        break
gdb.execute("quit")
