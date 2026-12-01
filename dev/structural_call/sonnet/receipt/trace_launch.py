"""One line per launch of the S2 receipt programs: the code, its physical parent and the DATA passed
(OPUS-SONNET-S2-RECEIPT-TRACES-20261129-21). gdb in the sandbox-build slot; nothing is built. The helpers and the
stop loop are ../s1base/s1_trace.py's; only the table of watched functions is replaced.

    python -I -B trace_launch.py GRAPH_TOOL NATIVE_DIR [PROGRAM ...]      NATIVE_DIR "-" = interp only

Interp: `GRAPH_TOOL 0 entry 0 -- run SOURCE`; native: `NATIVE_DIR/PROGRAM/p-prod.exe 0 entry N`.
Writes build2/sonnet-s2/launch-NN/: PROGRAM-ROUTE.trace.txt, .gdb.log, summary.txt.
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
CONTROLS = ROOT / "dev/structural_call/opus"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
# program: (directory of the source, the native entry argument, names whose search is recorded)
PROGRAMS = {
    "z1_bare_const": ("s2-controls", "7", []),
    "stmt_named_const": ("s2-controls", "12", []),
    "stmt_bare_const": ("s2-controls", "12", []),
    "c1_detached": ("s1-controls", "11", []),
    "ptr_positive": ("s2-controls", "7", []),
    "call2_args": ("s2-controls", "251", []),
    "p2_path_const": ("s2-controls", "0", []),
    "v1_later_in_record": ("s2-controls", "7", ["Later"]),
    "v2_later_after": ("s2-controls", "7", ["Later"]),
    "v2_plain_twin": ("s2-controls", "7", ["Later"]),
    "v2_direct_twin": ("s2-controls", "0", ["Later"]),
}
EXTRA = r'''
def short(g, value):
    if value == 0:
        return "0"
    try:
        if kind(g, value) != 4:
            return "%#x kind %d" % (value, kind(g, value))
        said, above = name_of(g, value), word64(value)
        if said == "-" and above and kind(g, above) == 4 and name_of(g, above) == "@":
            # The unnamed body of the record `@: NAME (...)`: say whose body it is.
            word = get_in(g, above, 0)
            if word and kind(g, word) != 4:
                said = "body of @: %s" % text(number(
                    "((char*(*)(void*,void*))lmx_graph_word_text)((void*)%d,(void*)%d)" % (g, word)))
        return "%s@%#x" % (said, value)
    except gdb.error:
        return "%#x unreadable" % value


def launched(code_at, data_at, body_at=None):
    def read(a):
        g, code, data = a[0], a[code_at], a[data_at]
        above = word64(code) if code else 0
        data_above = word64(data) if data else 0
        said = "code %s | code parent %s | DATA %s (its parent %s) | DATA is the code's parent: %s" % (
            short(g, code), short(g, above), short(g, data), short(g, data_above),
            "yes" if data != 0 and data == above else "no")
        if body_at is not None:
            said += " | body %s" % short(g, a[body_at])
        return said, a
    return read


def frame_code(g, frame):
    return "no frame" if frame == 0 else "activation of %s" % short(g, word64(frame))


def watched(position, text_of):
    def read(a):
        if text(a[position]) not in NAMES:
            return None
        return "name %s | %s" % (text(a[position]), text_of(a)), a
    return read


def answered(holder, at):
    def read(a, value):
        if low(value) == 0:
            return "count 0"
        said = "count %d | holder %s at %d" % (low(value), short(a[0], word64(a[holder])), word64(a[at]))
        # The kernel of the candidate may pass a further out parameter: the owner's field that holds the declaration.
        if FIELD:
            said += " | field %d of the owner" % word64(a[at + 1])
        return said
    return read


def status_of(a, value):
    return "status %d" % low(value)


def value_of(a, value):
    return "-> %s" % short(a[0], value)


def named(position, text_of, answer):
    return watched(position, text_of), answer


def in_frame(frame_at, rest=lambda a: ""):
    return lambda a: "%s%s" % (frame_code(a[0], a[frame_at]), rest(a))


def scope_of(at):
    return lambda a: "scope %s" % short(a[0], a[at])


def row_of(a, value):
    return "row %#x" % value


def found_in(slot_at):
    def read(a, value):
        return "count %d at %d" % (value, word64(a[slot_at]) if a[slot_at] else 0)
    return read


LOOKUPS = {
    "lmx_graph_input_take": named(1, lambda a: "", status_of),
    "lmx_graph_work_capture_context": named(2, in_frame(1, lambda a: " | optional %d" % low(a[3])), status_of),
    "lmx_graph_work_require": named(2, in_frame(1), status_of),
    "lmx_graph_work_bind_slot": named(3, in_frame(1, lambda a: " | slot %d" % a[2]), status_of),
    "lmx_graph_work_data_find": named(3, in_frame(1, lambda a: " | owner %s" % short(a[0], a[2])), found_in(4)),
    "lmx_graph_work_data_find_scope": named(3, in_frame(1, lambda a: " | owner %s | dynamic %d" % (
        short(a[0], a[2]), low(a[5]))), found_in(4)),
    "lmx_graph_data_find_scope": named(2, lambda a: "owner %s | mode %d | n %d | dynamic %d" % (
        short(a[0], a[1]), low(a[3]), a[4], low(a[6])), found_in(5)),
    "lmx_graph_space_binding": named(2, lambda a: "%s | dynamic %d" % (scope_of(1)(a), low(a[3])), value_of),
    "lmx_graph_work_method_scope": named(2, in_frame(1, lambda a: " | dynamic %d" % low(a[3])), value_of),
    "lmx_graph_work_method": named(2, in_frame(1), value_of),
    "lmx_graph_work_autofill": named(3, in_frame(1), status_of),
    "lmx_graph_call_candidates": named(2, scope_of(1), status_of),
    "lmx_graph_resolve_binding_context": named(2, scope_of(1), value_of),
    "lmx_graph_resolve": named(2, scope_of(1), value_of),
    "lmx_graph_operand_name": named(2, scope_of(1), value_of),
    "lmx_graph_work_row": named(2, in_frame(1), row_of),
    "lmx_graph_caller_place": named(2, in_frame(1), value_of),
}


TABLE = {
    "lmx_graph_invoke_data_value": (launched(1, 2, 3), status_of),
    "lmx_graph_launch_prepared": (launched(1, 2), status_of),
    "lmx_graph_eval_structural": (lambda a: ("scope %s | code %s" % (short(a[0], a[1]), short(a[0], a[2])), a), status_of),
    "lmx_graph_launch_structure_value": (lambda a: ("code %s" % short(a[0], a[1]), a), status_of),
    "lmx_graph_invoke_values": (lambda a: ("code %s" % short(a[0], a[1]), a), status_of),
    "lmx_graph_operand_read": (lambda a: ("name %s" % text(a[2]), a), status_of),
    "lmx_graph_result_receive": (lambda a: ("code %s" % short(a[0], a[1]), a), status_of),
    "lmx_graph_work_data_visible": (watched(3, lambda a: "%s | owner %s | limit %d | dynamic %d" % (
        frame_code(a[0], a[1]), short(a[0], a[2]), a[4], low(a[5]))), answered(6, 7)),
    "lmx_graph_data_visible": (watched(2, lambda a: "owner %s | limit %d | dynamic %d" % (
        short(a[0], a[1]), a[3], low(a[4]))), answered(5, 6)),
    "lmx_graph_work_row_scope": (watched(2, lambda a: "%s | scope %s | dynamic %d" % (
        frame_code(a[0], a[1]), short(a[0], a[3]), low(a[4]))), lambda a, v: "row %#x" % v),
    "lmx_graph_input_row": (watched(2, lambda a: "dynamic %d" % low(a[3])), lambda a, v: "row %#x" % v),
    "lmx_graph_select_binding": (watched(2, lambda a: "scope %s | prepare %d" % (short(a[0], a[1]), low(a[6]))), value_of),
    "lmx_graph_lexical_binding": (watched(2, lambda a: "scope %s | prepare %d" % (short(a[0], a[1]), low(a[6]))), value_of),
}
for key, entry in LOOKUPS.items():
    TABLE.setdefault(key, entry)
'''


def fwd(path):
    return str(path).replace("\\", "/")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def main():
    graph, native, wanted = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3:] or list(PROGRAMS)
    shared = SHARED.read_text(encoding="utf-8")
    mark = "\nclass Return(gdb.Breakpoint):"
    assert shared.count(mark) == 1
    out = ROOT / "build2/sonnet-s2"
    number = 1
    while (out / ("launch-%02d" % number)).exists():
        number += 1
    work = out / ("launch-%02d" % number)
    work.mkdir(parents=True)
    script = work / "trace.py"
    kernel = graph.parent.parent / "src/l2src/lmx_graph_run.lm2"
    field = "c.Lmx@@: holder; size_t@: at; size_t@: field) size_t" in kernel.read_text(encoding="utf-8")
    script.write_text(shared.replace(mark, "\nFIELD = %s\n" % field + EXTRA + mark), encoding="utf-8", newline="\n")
    summary = ["graph tool %s %s" % (fwd(graph), digest(graph)),
               "kernel %s %s | field parameter %s" % (fwd(kernel), digest(kernel), field)]
    for name in wanted:
        directory, entry, names = PROGRAMS[name]
        source = CONTROLS / directory / (name + ".lm2")
        runs = [("interp", [fwd(graph), "0", "entry", "0", "--", "run", fwd(source)], graph)]
        if native != "-":
            binary = Path(native).resolve() / name / "p-prod.exe"
            if entry is None:
                summary.append("== %s-native: no entry argument set for this program" % name)
            elif not binary.is_file():
                summary.append("== %s-native: no file %s" % (name, fwd(binary)))
            else:
                runs.append(("native", [fwd(binary), "0", "entry", entry], binary))
        for route, program, binary in runs:
            tag = name + "-" + route
            command, trace = work / (tag + ".gdb"), work / (tag + ".trace.txt")
            command.write_text('python TRACE_OUT = r"%s"\npython WATCH = %r\nsource %s\n'
                               % (fwd(trace), names, fwd(script)), encoding="utf-8", newline="\n")
            argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GDB), "-nx",
                    "-batch", "-x", fwd(command), "--args"] + program
            for attempt in range(120):
                # No short timeout: killing the driver leaves the sandbox slot locked.
                done = subprocess.run(argv, capture_output=True, timeout=7200, stdin=subprocess.DEVNULL)
                said = (done.stdout + done.stderr).decode("utf-8", "replace")
                if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                    break
                time.sleep(5)
            found = re.search(r"sandbox-build log: (.*)", said)
            log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
            (work / (tag + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
            lines = trace.read_text(encoding="utf-8").split("\n") if trace.is_file() else []
            ended = [line for line in lines if line.startswith("exit ")]
            stopped = [line for line in log.split("\n") if re.search(r"run answered|build answered|l2_eternal_driver: exit|R0 was stopped", line)]
            summary.append("== %s: %s %s | source %s" % (tag, fwd(binary), digest(binary), digest(source)))
            summary.append("   %s | %s" % (ended[-1] if ended else "NO EXIT LINE: not a result", stopped))
            summary.append("   missing symbols: %s" % [line for line in lines if line.startswith("no symbol")])
            for line in lines:
                if re.match(r"\d+ (invoke_data_value|launch_prepared) ", line):
                    serial = line.split(" ", 1)[0]
                    back = [other for other in lines if re.match(r"\s+<- %s " % serial, other)]
                    summary.append("   " + line + (" | " + back[0].strip().split(" ", 3)[-1] if back else " | NO ANSWER"))
            failed = [line.strip() for line in lines if re.match(r"\s+<- \d+ \w+ status [1-9]", line)]
            summary.append("   first non-zero status: %s" % (failed[0] if failed else "none"))
    (work / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(summary))
    print(work)


main()
