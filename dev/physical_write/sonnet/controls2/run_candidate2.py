"""Run the 25 controls of the second physical-write design on a candidate graph tool and compare with EXPECTED.tsv.

    python -I -B dev/physical_write/sonnet/controls2/run_candidate2.py TOOL LABEL [OUTDIR]

TOOL is the candidate's graph_trans-prod.exe, LABEL its name (for example pwk03). OUTDIR defaults to candidate-LABEL
next to this file. Interp only, in the lmx-dev sandbox-build slot (no main lock). A row is as expected when its result
equals the `candidate` column of EXPECTED.tsv and its graph verdict (same graph, graph changed) equals the base's in
BASE.tsv. Writes OUTDIR/RESULTS.md and OUTDIR/logs/<folder>/<name>.log. Exit 0 when all rows are as expected, else 1.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
HERE = Path(__file__).resolve().parent


def table(name):
    lines = (HERE / name).read_text(encoding="utf-8").split("\n")
    return [dict(zip(lines[0].split("\t"), line.split("\t"))) for line in lines[1:] if line]


def run(tool, source, work):
    """The command, the driver's text and the result of one program; text None when the slot stays closed."""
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
        return command, None, "NO RESULT (slot unavailable)"
    log = re.search(r"sandbox-build log: (.*)", said)
    if log:
        said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
    said = said.replace("\r\n", "\n")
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
    return command, said, result


def graph_of(said):
    before = re.search(r"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END", said or "", re.S)
    after = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", said or "", re.S)
    if before and after:
        return "same graph" if before.group(1) == after.group(1) else "graph changed"
    return ""


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    tool = Path(sys.argv[1]).resolve()
    label = sys.argv[2]
    out = Path(sys.argv[3]).resolve() if len(sys.argv) == 4 else HERE / ("candidate-" + label)
    if not tool.is_file():
        sys.exit("no candidate tool: " + str(tool))
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()
    graphs = {(row["folder"], row["name"]): row["s2k04 graph"] for row in table("BASE.tsv")}
    expected = table("EXPECTED.tsv")
    rows = []
    for row in expected:
        folder, name = row["folder"], row["name"]
        work = ROOT / "build2/sonnet-physw/controls2" / label / folder
        work.mkdir(parents=True, exist_ok=True)
        command, said, result = run(tool, HERE / folder / (name + ".lm2"), work)
        graph = graph_of(said)
        if said is not None:
            logs = out / "logs" / folder
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        same = result == row["candidate"] and graph == graphs[(folder, name)]
        rows.append((folder, name, row["status"], row["candidate"], graphs[(folder, name)], result, graph, same))
        print(folder, name, "|", result, "|", graph, "|", "as expected" if same else "DIFFERS", flush=True)
    different = [r[1] for r in rows if not r[7]]
    lines = ["# Controls of the second physical-write design on " + label, "",
             "Graph tool `%s`, sha256 `%s`." % (str(tool).replace("\\", "/"), digest),
             "Command: `python -I -B dev/physical_write/sonnet/controls2/run_candidate2.py TOOL %s`. Interp, sandbox slot."
             % label,
             "Expected: the `candidate` column of `../EXPECTED.tsv`; the graph verdict as in `../BASE.tsv`.", "",
             "**Result: %d of %d as expected, %d differ.**" % (len(rows) - len(different), len(rows), len(different)),
             "", "| folder | name | status | expected | expected graph | actual | actual graph | |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (r[:7] + ("ok" if r[7] else "**differs**",)))
    out.mkdir(parents=True, exist_ok=True)
    (out / "RESULTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("as expected", len(rows) - len(different), "of", len(rows), "; differ:", different)
    sys.exit(0 if not different else 1)


main()
