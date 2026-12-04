"""P0 dump, graph check and entry runs of forms.lm3 on a built Graph, through lmx-dev sandbox-build in this folder."""
import hashlib
import re
import subprocess
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-signature-sonnet"
GRAPH = ROOT / "build2/opus-lw/stage-sol-group-values-20261203-202535/opus-sol-group-values-20261203-202535-graph02/graph_trans-prod.exe"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
B = chr(92)


def run(name, args):
    out = HERE / "logs"
    out.mkdir(exist_ok=True)
    command = [str(DRIVER).replace(B, "/"), "--root", str(ROOT).replace(B, "/"), "sandbox-build", "--cwd", str(out).replace(B, "/"), "--",
               str(GRAPH).replace(B, "/"), "0", "entry", "0", "--"] + args
    done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (out / (name + ".log")).write_text(log, encoding="utf-8", newline="\n")
    (out / (name + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    answered = re.search(r"^graph: (build|run) answered (\d+)$", log, re.M)
    print(name, "-".join(answered.groups()) if answered else ("ok" if done.returncode == 0 else "exit %d" % done.returncode))
    return log


source = str(HERE / "forms.lm3").replace(B, "/")
print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16])
run("p0", ["p0", source, "nodes"])
run("check", ["check", source])
run("keep", ["run", source, "1", "Case" + B + "keep"])
run("body", ["run", source, "1", "Case" + B + "body"])
