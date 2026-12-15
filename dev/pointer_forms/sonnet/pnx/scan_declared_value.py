"""Count, for each row of the graph set, the hits of lmx_graph_declared_value (the execution of a computed declaration read through a path) in the interpreter of a4b.
    python scan_declared_value.py > scan.tsv
A row is run as `graph_trans-prod.exe 0 entry 0 -- run SRC 1` under gdb with one counting breakpoint (no tracing)."""
import concurrent.futures
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXE = HERE / "g.exe"
STAGE_TESTS = Path("C:/Nyasha_Planet/LMX/build2/opus-lw/stage-a4b/tests")
LISTS = [Path("C:/Nyasha_Planet/LMX/dev/acceptance/a4-wide/graph-full-%d.tsv" % i) for i in (1, 2, 3, 4)]
GDB = HERE / "count.gdb"


def rows():
    out = []
    for lst in LISTS:
        for line in lst.read_text(encoding="utf-8").splitlines()[1:]:
            parts = line.split("\t")
            if len(parts) >= 3 and parts[1] == "graph":
                out.append((parts[0], parts[2]))
    return out


def one(item):
    name, source = item
    src = STAGE_TESTS / source.replace("tests/", "", 1)
    work = HERE / "scan_work" / name
    work.mkdir(parents=True, exist_ok=True)
    row = work / "row.lm3"
    row.write_text(src.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    try:
        done = subprocess.run(["gdb", "-batch", "-nx", "-x", str(GDB), "--args", str(EXE), "0", "entry", "0", "--", "run", "row.lm3", "1"],
                              cwd=str(work), capture_output=True, timeout=90, stdin=subprocess.DEVNULL)
        text = (done.stdout + done.stderr).decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return name, "timeout", ""
    m = re.search(r"already hit (\d+) time", text)
    answer = re.search(r"graph: run answered (\d+)", text)
    return name, m.group(1) if m else "0", answer.group(1) if answer else ("ok" if "exited normally" in text else "?")


with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    for name, hits, answer in pool.map(one, rows()):
        print("%s\t%s\t%s" % (name, hits, answer), flush=True)
