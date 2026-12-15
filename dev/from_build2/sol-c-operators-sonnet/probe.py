"""P0 dump, build check, entry runs and emit-check of ops.lm3 on a built Graph, inside lmx-dev sandbox-build here."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-c-operators-sonnet"
GRAPH = ROOT / "build2/opus-lw/stage-sol-group-values-20261203-202535/opus-sol-group-values-20261203-202535-graph02/graph_trans-prod.exe"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
B = chr(92)
posix = lambda p: str(p).replace(B, "/")


def run(name, args):
    out = HERE / "logs"
    out.mkdir(exist_ok=True)
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(out), "--", posix(GRAPH), "0", "entry", "0", "--"] + args
    done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    log = log.replace("\r\n", "\n")
    (out / (name + ".log")).write_text(log, encoding="utf-8", newline="\n")
    (out / (name + ".command.txt")).write_text(" ".join(command) + "\n", encoding="utf-8")
    answered = re.search(r"^graph: (build|run|emit) answered (\d+)$", log, re.M)
    return ("-".join(answered.groups()) if answered else ("ok" if done.returncode == 0 else "exit %d" % done.returncode)), log


if __name__ == "__main__":
    source = posix(HERE / "ops.lm3")
    print("graph", hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:16])
    print("p0", run("p0", ["p0", source, "nodes"])[0])
    phase, log = run("check", ["check", source])
    print("check", phase)
    before = log[log.find("GRAPH-BEFORE-BEGIN"):log.find("GRAPH-BEFORE-END")]
    built = dict(re.findall(r"^(\w+):\n?\s*run: (.*)$", before, re.M))
    for case in (HERE / "cases.txt").read_text().split():
        phase, log = run("run-" + case, ["run", source, "1", case + B + "run"])
        after = log[log.find("GRAPH-AFTER-BEGIN"):]
        seen = re.findall(r"int: seen (-?\d+)", after)
        print(case, phase, seen[:1], built.get(case, ""))
