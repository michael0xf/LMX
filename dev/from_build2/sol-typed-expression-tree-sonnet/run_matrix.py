"""Run each case of expected.tsv on a Graph inside lmx-dev sandbox-build: answer, observed field, prediction.

    python -I -B run_matrix.py [graph_trans-prod.exe] [log-subfolder]
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-typed-expression-tree-sonnet"
GRAPH = ROOT / "build2/sol-scope-audit-6mQIUJ7R/stage-next-forms-graph-retry-runtime-headers/next-forms-graph02/graph_trans-prod.exe"
if len(sys.argv) > 1:
    GRAPH = Path(sys.argv[1])
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
B = chr(92)
posix = lambda p: str(p).replace(B, "/")
out = HERE / (sys.argv[2] if len(sys.argv) > 2 else "logs")
out.mkdir(exist_ok=True)
print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16])
for row in (HERE / "expected.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    case, field, want = row.split("\t")
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(out), "--", posix(GRAPH), "0", "entry", "0", "--",
               "run", posix(HERE / ("t-%s.lm3" % case)), "1", "Trial" + B + "run"]
    done = subprocess.run(command, capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (out / (case + ".log")).write_text(log, encoding="utf-8", newline="\n")
    if '"execution":"unavailable"' in log:
        print("%-15s UNAVAILABLE" % case)
        continue
    answer = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
    after = log[log.find("GRAPH-AFTER-BEGIN"):]
    value = re.search(r"^ *\w+: %s (\S+)$" % field, after, re.M)
    print("%-15s %-8s %-8s predicted: %s" % (case, "-".join(answer.groups()) if answer else "ok", value.group(1) if value else "?", want))
