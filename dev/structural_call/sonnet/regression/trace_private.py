"""The lookup of x from read's code in bind_private_receiver.lm3, in interp (graph_trans run), on the base and on
s1k02 (OPUS-SONNET-S1-REGRESSION-20261129-18). The tables of ../s1base/s1_trace.py, extended here; gdb runs in the
lmx-dev sandbox-build slot; nothing is built.

    python -I -B trace_private.py

Writes build2/sonnet-s1base/private-NN/{base,s1k02}.trace.txt and .gdb.log.
"""
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "s1base/s1_trace.py"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
SOURCE = ROOT / "selfbuild/tests/graph/bind_private_receiver.lm3"
TOOLS = {
    "base": ROOT / "build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-graph02/graph_trans-prod.exe",
    "s1k02": ROOT / "build2/opus-s1/stage-s1k02/opus-s1k02-graph02/graph_trans-prod.exe",
}
EXTRA = r'''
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
'''


def fwd(path):
    return str(path).replace("\\", "/")


def main():
    shared = SHARED.read_text(encoding="utf-8")
    mark = "\nclass Return(gdb.Breakpoint):"
    assert shared.count(mark) == 1
    out = ROOT / "build2/sonnet-s1base"
    number = 1
    while (out / ("private-%02d" % number)).exists():
        number += 1
    work = out / ("private-%02d" % number)
    work.mkdir()
    for label, tool in TOOLS.items():
        script = work / (label + "_trace.py")
        script.write_text(shared.replace(mark, "\nS1 = %s\n" % (label == "s1k02") + EXTRA + mark), encoding="utf-8",
                          newline="\n")
        command, trace = work / (label + ".gdb"), work / (label + ".trace.txt")
        command.write_text('python TRACE_OUT = r"%s"\npython WATCH = ["x"]\nsource %s\n' % (fwd(trace), fwd(script)),
                           encoding="utf-8", newline="\n")
        argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GDB), "-nx", "-batch",
                "-x", fwd(command), "--args", fwd(tool), "0", "entry", "0", "--", "run", fwd(SOURCE), "1"]
        for attempt in range(120):
            done = subprocess.run(argv, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                break
            time.sleep(5)
        found = re.search(r"sandbox-build log: (.*)", said)
        log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
        (work / (label + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
        lines = trace.read_text(encoding="utf-8").split("\n") if trace.is_file() else []
        answer = [line for line in log.split("\n") if "int: seen" in line]
        print(label, "trace lines", len(lines), "|", [l for l in lines if l.startswith("exit ")][-1:], answer[-1:])
    print(work)


sys.exit(main())
