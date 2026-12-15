"""Run controls in interp on the two graph tools through the lmx-dev sandbox-build slot.

    [SOURCES=dev/physical_write/sonnet/twins] python -I -B dev/physical_write/sonnet/run_controls.py OUTDIR [name ...]
OUTDIR is relative to the repository root. Writes OUTDIR/<label>/<name>.log and prints one line per run.
A comment line `# GRAPH-AFTER <holder> element <n>: <text>` of a program is compared with the n-th element (from 0) of
the Structure <holder> in the graph printed after the run; the line then ends with `after ok` or `after differs`.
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

def element(printed, holder, number):
    """The first line of element NUMBER of the Structure HOLDER in a printed graph, or None."""
    lines = printed.split("\n")
    for i, line in enumerate(lines):
        if line.strip() != holder + ":":
            continue
        deeper = len(line) - len(line.lstrip()) + 4
        found = []
        for inner in lines[i + 1:]:
            depth = len(inner) - len(inner.lstrip())
            if depth < deeper:
                break
            if depth == deeper and not inner.strip().startswith(("end:", ")")):
                found.append(inner.strip())
        return found[number] if number < len(found) else None
    return None


def judged(source, said):
    """The verdict on the GRAPH-AFTER lines of the program, "" when it has none."""
    wanted = re.findall(r"(?m)^# GRAPH-AFTER (\S+) element (\d+): (.+)$", source.read_text(encoding="utf-8"))
    if not wanted:
        return ""
    printed = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", said, re.S)
    verdicts = []
    for holder, number, text in wanted:
        got = element(printed.group(1), holder, int(number)) if printed else None
        verdicts.append("after ok" if got == text else "after differs: %s element %s is %r" % (holder, number, got))
    return "; ".join(verdicts)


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
        verdict = judged(source, said)
        print(label, name, "|", result + (", " + verdict if verdict else ""), "|", " ; ".join(extra)[:220], flush=True)
