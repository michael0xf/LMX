"""Run controls in interp on the two graph tools through the lmx-dev sandbox-build slot.

    [SOURCES=dev/physical_write/sonnet/twins] python -I -B dev/physical_write/sonnet/run_controls.py OUTDIR [name ...]
OUTDIR is relative to the repository root. Writes OUTDIR/<label>/<name>.log and prints one line per run.
"""
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
TOOLS = {
    "s1k04": ROOT / "build2/opus-s1/stage-s1k04/opus-s1k04-graph02/graph_trans-prod.exe",
    "s2k04": ROOT / "build2/opus-s2/stage-s2k04/opus-s2k04-graph02/graph_trans-prod.exe",
}
import os
SOURCES = ROOT / os.environ.get("SOURCES", "dev/physical_write/sonnet/controls")

out = ROOT / sys.argv[1]
names = sys.argv[2:] or sorted(p.stem for p in SOURCES.glob("*.lm2"))
for label, tool in TOOLS.items():
    work = out / label
    work.mkdir(parents=True, exist_ok=True)
    for name in names:
        source = SOURCES / (name + ".lm2")
        command = [str(DRIVER).replace("\\", "/"), "--root", "C:/Nyasha_Planet/LMX", "sandbox-build", "--cwd",
                   str(work).replace("\\", "/"), "--", str(tool).replace("\\", "/"), "0", "entry", "0", "--", "run",
                   str(source).replace("\\", "/")]
        for attempt in range(240):
            done = subprocess.run(command, capture_output=True, timeout=3600, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                break
            time.sleep(5)
        else:
            print(label, name, "NO RESULT (slot unavailable)")
            continue
        log = re.search(r"sandbox-build log: (.*)", said)
        if log:
            said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
        said = said.replace("\r\n", "\n")
        (work / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        build = re.search(r"graph: build answered (\d+)", said)
        run = re.search(r"graph: run answered (\d+)", said)
        exited = re.search(r"l2_eternal_driver: exit (-?\d+), expected 0", said)
        if build:
            result = "build answered " + build.group(1)
        elif run:
            result = "run answered " + run.group(1)
        elif exited:
            result = "exit " + exited.group(1)
        else:
            result = "exit 0 (no line)"
        extra = [line for line in said.split("\n")
                 if line.startswith(("graph:", "graph_trans:", "l2_eternal_driver:", "Compilation", "p0"))]
        print(label, name, "|", result, "|", " ; ".join(extra)[:220], flush=True)
