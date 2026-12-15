"""Run every t-*.lm3 of cases.txt on a Graph inside lmx-dev sandbox-build; print answer and the observed value.

    python -I -B run_matrix.py [graph_trans-prod.exe] [log-subfolder]
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-typed-updates-sonnet"
GRAPH = ROOT / "build2/sol-scope-audit-6mQIUJ7R/stage-next-forms-graph-retry-runtime-headers/next-forms-graph02/graph_trans-prod.exe"
if len(sys.argv) > 1:
    GRAPH = Path(sys.argv[1])
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
B = chr(92)
posix = lambda p: str(p).replace(B, "/")
out = HERE / (sys.argv[2] if len(sys.argv) > 2 else "logs")
out.mkdir(exist_ok=True)
FIELD = {"char": "tag", "uchar": "tag", "ulong": "tag", "long": "tag", "int": "tag", "unsigned": "seen_unsigned", "size": "seen_size", "short": "new_short", "double": "new_double"}
print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16])
for case in (HERE / "cases-extra.txt").read_text().split():
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(out), "--", posix(GRAPH), "0", "entry", "0", "--",
               "run", posix(HERE / ("t-%s.lm3" % case)), "1", "Trial" + B + "run"]
    done = subprocess.run(command, capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (out / (case + ".log")).write_text(log, encoding="utf-8", newline="\n")
    (out / (case + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    answer = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
    after = log[log.find("GRAPH-AFTER-BEGIN"):]
    field = FIELD[case.split("_")[0]]
    value = re.search(r"^ *\w+: %s (\S+)$" % field, after, re.M)
    if '"execution":"unavailable"' in log:
        print(case, "UNAVAILABLE")
        continue
    print("%-18s %-8s %s" % (case, "-".join(answer.groups()) if answer else "ok", value.group(1) if value else "?"))
