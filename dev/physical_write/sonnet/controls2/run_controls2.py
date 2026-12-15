"""Run the controls of the second physical-write design on the published base graph tool and on the counter pwn01.

    python -I -B dev/physical_write/sonnet/controls2/run_controls2.py
Interp only, in the lmx-dev sandbox-build slot (no main lock). Writes BASE.tsv next to this file and one log per run
under build2/sonnet-physw/controls2/<label>/<folder>/. The counter changes no behaviour; its PW lines show which
branch of the base a program reaches.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
TOOLS = {
    "s2k04": ROOT / "build2/opus-s2/stage-s2k04/opus-s2k04-graph02/graph_trans-prod.exe",
    "pwn01": ROOT / "build2/opus-s2/stage-pwn01/opus-pwn01-graph02/graph_trans-prod.exe",
}
HERE = Path(__file__).resolve().parent
WORK = ROOT / "build2/sonnet-physw/controls2"


def run(tool, source, work):
    """The result line of one program, the graph comparison, the PW lines; None results when the slot stays closed."""
    command = [str(DRIVER).replace("\\", "/"), "--root", "C:/Nyasha_Planet/LMX", "sandbox-build", "--cwd",
               str(work).replace("\\", "/"), "--", str(tool).replace("\\", "/"), "0", "entry", "0", "--", "run",
               str(source).replace("\\", "/")]
    for attempt in range(720):
        done = subprocess.run(command, capture_output=True, timeout=3600, stdin=subprocess.DEVNULL)
        said = (done.stdout + done.stderr).decode("utf-8", "replace")
        if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
            break
        time.sleep(5)
    else:
        return "NO RESULT (slot unavailable)", "", ""
    log = re.search(r"sandbox-build log: (.*)", said)
    if log:
        said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
    said = said.replace("\r\n", "\n")
    (work / (source.stem + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
    build = re.search(r"graph: build answered (\d+)", said)
    answered = re.search(r"graph: run answered (\d+)", said)
    exited = re.search(r"l2_eternal_driver: exit (-?\d+), expected 0", said)
    if build:
        result = "build answered " + build.group(1)
    elif answered:
        result = "run " + answered.group(1)
    elif exited:
        result = "exit " + exited.group(1)
    elif "l2_eternal_driver:" in said:
        result = "exit 0"
    else:
        result = "NO RESULT (no driver line)"
    before = re.search(r"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END", said, re.S)
    after = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", said, re.S)
    graph = ""
    if before and after:
        graph = "same graph" if before.group(1) == after.group(1) else "graph changed"
    counted = " ".join(sorted(set(line for line in said.split("\n") if line.startswith("PW"))))
    return result, graph, counted


def main():
    for label, tool in TOOLS.items():
        print(label, hashlib.sha256(tool.read_bytes()).hexdigest(), flush=True)
    rows = ["folder\tname\ts2k04\ts2k04 graph\tpwn01\tpwn01 lines"]
    for folder in ("programs", "reach"):
        for source in sorted((HERE / folder).glob("*.lm2")):
            seen = {}
            for label, tool in TOOLS.items():
                work = WORK / label / folder
                work.mkdir(parents=True, exist_ok=True)
                seen[label] = run(tool, source, work)
            rows.append("\t".join([folder, source.stem, seen["s2k04"][0], seen["s2k04"][1], seen["pwn01"][0],
                                   seen["pwn01"][2]]))
            print(rows[-1], flush=True)
    (HERE / "BASE.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")


main()
