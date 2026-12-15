"""The five receipt traces of an S1 candidate (OPUS-SONNET-S1-RECEIPT-TRACES-20261129-19), under gdb in the lmx-dev
sandbox-build slot; nothing is built.

    python -I -B trace_receipt.py LABEL [ITEM ...]

Interp: build2/opus-s1/stage-LABEL/opus-LABEL-graph02/graph_trans-prod.exe over the stage's tests; native and forced:
build2/opus-s1/LABEL/graph-set/graph-rows/NAME/{native,forced}/p-prod.exe. The tables of ../s1base/s1_trace.py,
extended here; the lookup signatures follow the candidate's kernel (with or without the `field` out parameter).
Writes build2/sonnet-s1base/receipt-LABEL-NN/: ITEM-ROUTE.trace.txt, .gdb.log, summary.txt.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "s1base/s1_trace.py"
FORMER = HERE.parent / "regression/former_without_private.lm3"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
# item: names watched, interp entry name, the interp's expected answer, routes, native's `entry` argument
ITEMS = {
    "entry_path": (["Case", "seen"], "Case\\run", "0", ("interp",), "0"),
    "bind_private_receiver": (["x"], "", "0", ("interp", "native"), "0"),
    "sc_input_default_nested": (["C", "x"], "Outer\\run", "0", ("interp",), "0"),
    "ambig_place_structure": (["x"], "", "3", ("interp", "native", "forced"), "1"),
    "former_without_private": (["x"], "", "0", ("interp",), "0"),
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


def watched(position, text_of):
    def read(a):
        if text(a[position]) not in NAMES:
            return None
        return "name %s | %s" % (text(a[position]), text_of(a)), a
    return read


def row_found(a, value):
    return "row %#x" % value if value else "row 0"


def chain_found(a, value):
    return "value %#x | row %#x | declared %s | status %d" % (
        value, at_pointer(a, 3), record(a[0], at_pointer(a, 5)), low(at_pointer(a, 7)) if a[7] else 0)


def yes(a, value):
    return "answer %d" % low(value)


# data_visible(g, data, name, limit, dynamic, holder, at[, field]); work_data_visible(g, frame, owner, name, limit,
# dynamic, holder, slot[, field]).
def visible(owner, name, limit, holder):
    def found(a, value):
        if value == 0:
            return "count 0 (owner has %d fields)" % count(a[owner]) if a[owner] else "count 0"
        where, at = word64(a[holder]), word64(a[holder + 1])
        said = "count %d | holder %s at %d | declaration %s" % (value, node(a[0], where), at,
                                                             record(a[0], get_in(a[0], where, at)))
        if FIELD:
            field = word64(a[holder + 2])
            said += " | field %d of the owner %s" % (field, record(a[0], get_in(a[0], a[owner], field)))
        return said
    return watched(name, lambda a: "owner %s | limit %d | dynamic %d" % (node(a[0], a[owner], False), a[limit],
                                                                       low(a[limit + 1]))), found


EXTRA_TABLE = {
    "lmx_graph_work_row_scope": (watched(2, lambda a: "scope %s | %s" % (node(a[0], a[3], False), frame_of(a[0], a[1]))),
                                 row_found),
    "lmx_graph_input_row": (watched(2, lambda a: "dynamic %d | activation %#x" % (low(a[3]), a[1])), row_found),
    "lmx_graph_select_binding": (watched(2, lambda a: "scope %s | prepare %d" % (node(a[0], a[1]), low(a[6]))),
                                 chain_found),
    "lmx_graph_lexical_binding": (watched(2, lambda a: "scope %s | prepare %d" % (node(a[0], a[1]), low(a[6]))),
                                  chain_found),
    "lmx_graph_declared_private": (watched(2, lambda a: "declared %s" % record(a[0], a[1])), yes),
    "lmx_graph_data_visible": visible(1, 2, 3, 5),
    "lmx_graph_work_data_visible": visible(2, 3, 4, 6),
}
for name in ("lmx_graph_work_open_marked", "lmx_graph_work_open_row", "lmx_graph_input_next", "lmx_graph_step_index",
             "lmx_graph_space_find"):
    TABLE.pop(name, None)
TABLE.update(EXTRA_TABLE)
'''


def fwd(path):
    return str(path).replace("\\", "/")


def main():
    label, wanted = sys.argv[1], sys.argv[2:] or list(ITEMS)
    stage = ROOT / "build2/opus-s1" / ("stage-" + label)
    graph = stage / ("opus-%s-graph02" % label) / "graph_trans-prod.exe"
    rows = ROOT / "build2/opus-s1" / label / "graph-set/graph-rows"
    kernel = stage / "src/l2src/lmx_graph_run.lm2"
    text = kernel.read_text(encoding="utf-8")
    field = "c.Lmx@@: holder; size_t@: at; size_t@: field) size_t" in text
    shared = SHARED.read_text(encoding="utf-8")
    mark = "\nclass Return(gdb.Breakpoint):"
    assert shared.count(mark) == 1
    out = ROOT / "build2/sonnet-s1base"
    number = 1
    while (out / ("receipt-%s-%02d" % (label, number))).exists():
        number += 1
    work = out / ("receipt-%s-%02d" % (label, number))
    work.mkdir(parents=True)
    script = work / "trace.py"
    script.write_text(shared.replace(mark, "\nFIELD = %s\n" % field + EXTRA + mark), encoding="utf-8", newline="\n")
    summary = ["candidate %s | graph %s %s" % (label, fwd(graph), hashlib.sha256(graph.read_bytes()).hexdigest()[:16]),
               "kernel %s %s | field parameter %s" % (fwd(kernel), hashlib.sha256(kernel.read_bytes()).hexdigest()[:16],
                                                      field)]
    for item in wanted:
        names, entry, expected, routes, native_entry = ITEMS[item]
        source = FORMER if item == "former_without_private" else stage / ("tests/graph/%s.lm3" % item)
        for route in routes:
            tag = item + "-" + route
            if route == "interp":
                program = [fwd(graph), "0", "entry", expected, "--", "run", fwd(source), "1"] + ([entry] if entry else [])
                binary = graph
            else:
                binary = rows / item / route / "p-prod.exe"
                program = [fwd(binary), "0", "entry", native_entry]
            if not binary.is_file() or not source.is_file():
                summary.append("== %s: no file %s" % (tag, fwd(binary if not binary.is_file() else source)))
                continue
            command, trace = work / (tag + ".gdb"), work / (tag + ".trace.txt")
            command.write_text('python TRACE_OUT = r"%s"\npython WATCH = %r\nsource %s\n'
                               % (fwd(trace), names, fwd(script)), encoding="utf-8", newline="\n")
            argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GDB), "-nx",
                    "-batch", "-x", fwd(command), "--args"] + program
            for attempt in range(120):
                done = subprocess.run(argv, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
                said = (done.stdout + done.stderr).decode("utf-8", "replace")
                if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                    break
                time.sleep(5)
            found = re.search(r"sandbox-build log: (.*)", said)
            log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
            (work / (tag + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
            lines = trace.read_text(encoding="utf-8").split("\n") if trace.is_file() else []
            ended = [line for line in lines if line.startswith("exit ")]
            observed = [line.strip() for line in log.split("\n") if re.match(r"\s+int: (seen|result|r) ", line)]
            answers = [line for line in log.split("\n") if line.startswith("graph:")]
            summary.append("== %s: %s %s" % (tag, fwd(binary), hashlib.sha256(binary.read_bytes()).hexdigest()[:16]))
            summary.append("   source %s %s" % (fwd(source), hashlib.sha256(source.read_bytes()).hexdigest()[:16]))
            summary.append("   trace %d lines, %s | last observed %s | %s"
                           % (len(lines), ended[-1] if ended else "NO EXIT LINE: not a result", observed[-1:], answers[-1:]))
            summary.append("   missing symbols: %s" % [line for line in lines if line.startswith("no symbol")])
    (work / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(summary))
    print(work)


main()
