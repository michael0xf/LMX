"""Run and gdb-trace the three inputs on Sol's expression-operators Graph, inside lmx-dev sandbox-build."""
import hashlib
import re
import subprocess
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-assignment-result-sonnet"
GRAPH = ROOT / "build2/opus-lw/stage-sol-expression-operators-20261203-211259/opus-sol-expression-operators-20261203-211259-graph02/graph_trans-prod.exe"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = "C:/Qt/Tools/mingw1310_64/bin/gdb.exe"
B = chr(92)
posix = lambda p: str(p).replace(B, "/")
NAMES = ["lmx_graph_eval_assignment", "lmx_graph_eval_number", "lmx_graph_eval_value", "lmx_graph_eval_record",
         "lmx_graph_eval_compound", "lmx_graph_compound_write", "lmx_graph_expression_group", "lmx_graph_eval_chain",
         "lmx_graph_read_received_value", "lmx_graph_store_path_scalar", "lmx_graph_store_path_int",
         "lmx_graph_store_field", "lmx_graph_place_store_int"]


def sandbox(folder, program, args, name):
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(folder), "--", posix(program)] + args
    done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (folder / (name + ".log")).write_text(log, encoding="utf-8", newline="\n")
    (folder / (name + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    return log


out = HERE / "logs"
print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16])
(out / "names.txt").write_text("\n".join(NAMES) + "\n", encoding="utf-8", newline="\n")
(out / "trace.py").write_bytes((HERE / "trace.py").read_bytes())
for case in ("assign_value", "assign_twice", "compound_value"):
    (out / "prog.lm3").write_bytes((HERE / (case + ".lm3")).read_bytes())
    log = sandbox(out, Path(GDB), ["-batch", "-nx", "-x", posix(out / "trace.py"), posix(GRAPH)], case + ".trace")
    run_out = (out / "run.out").read_text(encoding="utf-8", errors="replace") if (out / "run.out").is_file() else ""
    (out / (case + ".run.out")).write_text(run_out, encoding="utf-8")
    after = run_out[run_out.find("GRAPH-AFTER-BEGIN"):]
    print(case, re.findall(r"^graph: .*answered.*$", run_out, re.M)[:1], dict(re.findall(r"^ *int: (value|place) (-?\d+)$", after, re.M)))
    trace = log[log.find("TRACE-BEGIN"):log.find("TRACE-END")]
    print(trace if trace else log[:600])
