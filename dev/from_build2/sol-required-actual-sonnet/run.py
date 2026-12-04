"""run.py [graph] [trace]: each Trial entry of assignment-actual-order.lm3, and with `trace` a gdb call trace of two."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-required-actual-sonnet"
GRAPH = ROOT / "build2/sol-scope-audit-6mQIUJ7R/stage-actual-writes-components-v2/actual-writes-graph02/graph_trans-prod.exe"
args = sys.argv[1:]
if args and args[0].endswith(".exe"):
    GRAPH = Path(args.pop(0))
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
B = chr(92)
posix = lambda p: str(p).replace(B, "/")
out = HERE / "logs"


def sandbox(program, rest, name):
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(out), "--", posix(program)] + rest
    done = subprocess.run(command, capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (out / name).write_text(log, encoding="utf-8", newline="\n")
    (out / (name + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    return log


source = Path(args[1] if len(args) > 1 else HERE / "assignment-actual-order.lm3")
print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16], source.name)
entries = re.findall(r"^    (\w+):$", source.read_text(encoding="utf-8").split("Trial:")[1], re.M)
for entry in entries:
    log = sandbox(GRAPH, ["0", "entry", "0", "--", "run", posix(source), "1", "Trial" + B + entry], source.stem + "." + entry + ".log")
    if '"execution":"unavailable"' in log:
        print(entry, "UNAVAILABLE")
        continue
    answer = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
    after = log[log.find("GRAPH-AFTER-BEGIN"):]
    seen = dict(re.findall(r"^ *int: (seen|caller|effects|entered) (-?\d+)$", after, re.M))
    print("%-18s %-8s %s" % (entry, "-".join(answer.groups()) if answer else "ok", seen))
if args and args[0] == "trace":
    names = ["lmx_graph_compile_levels", "lmx_graph_preflight_scope", "lmx_graph_bind_formals", "lmx_graph_eval_call_value",
             "lmx_graph_pair_written", "lmx_graph_actual_assignment", "lmx_graph_run_prepared", "lmx_graph_call_data", "lmx_graph_bind_inputs", "lmx_graph_work_open_row", "lmx_graph_eval_structural", "lmx_graph_bind_fields_mode"]
    (out / "names.txt").write_text("\n".join(names) + "\n", encoding="utf-8", newline="\n")
    (out / "prog.lm3").write_bytes(source.read_bytes())
    for entry in ("required_write", "required_skipped"):
        script = (HERE / "trace.py").read_text(encoding="utf-8").replace("ENTRY", "Trial" + B + entry)
        (out / (entry + ".trace.py")).write_text(script, encoding="utf-8", newline="\n")
        log = sandbox(Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe"), ["-batch", "-nx", "-x", posix(out / (entry + ".trace.py")), posix(GRAPH)], entry + ".trace.log")
        print("==", entry)
        print(log[log.find("TRACE-BEGIN"):log.find("TRACE-END")] or log[:600])
