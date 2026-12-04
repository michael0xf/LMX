"""SOL-SONNET-SYS-OPERAND-20261203-07: P0 trees, graph build, interpreter runs and gdb traces of operands.lm3 on the
Graph of sol-selected-admission-20261203-200541, every process inside `lmx-dev sandbox-build` with this private folder.

    python -I -B build2/sol-sys-operand-sonnet/run_operands.py
"""
import hashlib
import re
import subprocess
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-sys-operand-sonnet"
STAGE = ROOT / "build2/opus-lw/stage-sol-selected-admission-20261203-200541"
GRAPH = STAGE / "opus-sol-selected-admission-20261203-200541-graph02/graph_trans-prod.exe"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = "C:/Qt/Tools/mingw1310_64/bin/gdb.exe"
B = chr(92)
ENTRIES = ["Probe" + B + "at", "Probe" + B + "pointer", "Trial" + B + "at", "Trial" + B + "pointer",
           "Trial" + B + "unknown", "Trial" + B + "priority"]


def posix(p):
    return str(p).replace(B, "/")


def sandbox(folder, program, args, log_name):
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(folder), "--", posix(program)] + args
    done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (folder / log_name).write_text(log, encoding="utf-8", newline="\n")
    (folder / (log_name + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    return done.returncode, log


def phase(code, log):
    found = re.search(r"^graph: (build|run|emit) answered (\d+)$", log, re.M)
    if found:
        return "-".join(found.groups())
    return "ok" if code == 0 else "exit-%d" % code


def observed(log):
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", log, re.S)
    if not match:
        return {}
    text = match.group(1)
    got = {}
    for name in ("seen", "called", "entered", "marker", "after"):
        value = re.search(r"int: %s (-?\d+)" % name, text)
        if value:
            got[name] = value.group(1)
    return got


def main():
    out = HERE / "logs"
    out.mkdir(exist_ok=False)
    source = HERE / "operands.lm3"
    rows = ["graph %s" % hashlib.sha256(GRAPH.read_bytes()).hexdigest(),
            "source %s" % hashlib.sha256(source.read_bytes()).hexdigest()]
    code, log = sandbox(out, GRAPH, ["0", "entry", "0", "--", "p0", posix(source), "nodes"], "p0.log")
    rows.append("p0 %s" % phase(code, log))
    code, log = sandbox(out, GRAPH, ["0", "entry", "0", "--", "check", posix(source)], "check.log")
    rows.append("check %s" % phase(code, log))
    (out / "prog.lm3").write_bytes(source.read_bytes())
    names = ["lmx_graph_call_data", "lmx_graph_compile_levels", "lmx_graph_preflight_scope", "lmx_graph_eval_assignment",
             "lmx_graph_eval_value", "lmx_graph_eval_application_value", "lmx_graph_sys_member", "lmx_graph_application_head",
             "lmx_graph_ref_of", "lmx_graph_eval_call_value", "lmx_graph_eval_structural", "lmx_graph_invoke_selected"]
    (out / "names.txt").write_text("\n".join(names) + "\n", encoding="utf-8", newline="\n")
    for entry in ENTRIES:
        tag = entry.replace(B, "-")
        code, log = sandbox(out, GRAPH, ["0", "entry", "0", "--", "run", posix(source), "1", entry], tag + ".run.log")
        rows.append("%s\trun\t%s\t%s" % (entry, phase(code, log), observed(log)))
        script = (HERE / "trace.py").read_text(encoding="utf-8").replace("@ENTRY@", entry)
        (out / (tag + ".trace.py")).write_text(script, encoding="utf-8", newline="\n")
        code, log = sandbox(out, Path(GDB), ["-batch", "-nx", "-x", posix(out / (tag + ".trace.py")), posix(GRAPH)], tag + ".trace.log")
        run_out = (out / "run.out")
        if run_out.is_file():
            (out / (tag + ".trace.run.out")).write_bytes(run_out.read_bytes())
    (out / "summary.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(rows))


main()
