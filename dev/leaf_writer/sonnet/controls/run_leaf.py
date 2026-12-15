"""Run the controls of the general leaf writer and restorer on a graph tool and compare with EXPECTED.tsv.

    python -I -B dev/leaf_writer/sonnet/controls/run_leaf.py TOOL LABEL [SET]

TOOL is a graph_trans-prod.exe, LABEL its name. SET is the folder of a set with EXPECTED.tsv and programs/: this folder
by default (the leaf controls), write_path for the controls of the write path, recorded apart. Results go to
SET/candidate-LABEL. Interp only, in the lmx-dev sandbox-build slot. A row `exit N` is met by that exit code; a `print` row also needs every expected line,
as a whole line, in the printed graph before the run; a row `refusal` is met by `run N` only (a refusal of the build is
another outcome: the declarations are valid by the norm). Writes OUTDIR/RESULTS.md (the result, tracked) and, since 4 Dec 2026
(the author's rule: run outputs live in build2/, not in dev/), the logs to build2/controls-runs/LABEL/SETNAME/logs/<program>.log
(SETNAME is the folder name of the set: controls, write_path, frame_read).
Exit 0 when all rows are as expected, else 1.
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
LOGS = ROOT / "build2/controls-runs"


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


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    tool = Path(sys.argv[1]).resolve()
    label = sys.argv[2]
    chosen = (HERE / sys.argv[3]) if len(sys.argv) == 4 else HERE
    out = chosen / ("candidate-" + label)
    if not tool.is_file():
        sys.exit("no graph tool: " + str(tool))
    if not (chosen / "EXPECTED.tsv").is_file():
        sys.exit("no set: " + str(chosen))
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()
    lines = (chosen / "EXPECTED.tsv").read_text(encoding="utf-8").split("\n")
    expected = [dict(zip(lines[0].split("\t"), line.split("\t"))) for line in lines[1:] if line]
    rows = []
    for row in expected:
        name = row["program"]
        work = ROOT / "build2/sonnet-leaf" / label / chosen.name
        work.mkdir(parents=True, exist_ok=True)
        command, said, result = run(tool, chosen / "programs" / (name + ".lm2"), work)
        if said is not None:
            logs = LOGS / label / chosen.name / "logs"
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        missing = []
        if row["check"] == "print":
            found = re.search(r"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END", said or "", re.S)
            printed = [line.strip() for line in found.group(1).split("\n")] if found else []
            missing = [line for line in row["expected printed lines"].split(" | ") if line not in printed]
        if row["expected"] == "refusal":
            same = result.startswith("run ")
        else:
            same = result == row["expected"] and not missing
        rows.append((name, row["receiver"], row["check"], row["expected"], result, "; ".join(missing), same))
        print(name, "|", result, "|", "as expected" if same else "DIFFERS", flush=True)
    different = [r[0] for r in rows if not r[6]]
    given = " " + chosen.name if chosen != HERE else ""
    text = ["# Leaf controls on " + label + (", set " + chosen.name if given else ""), "",
            "Graph tool `%s`, sha256 `%s`. Interp, sandbox slot." % (str(tool).replace("\\", "/"), digest),
            "Command: `python -I -B dev/leaf_writer/sonnet/controls/run_leaf.py TOOL %s%s`." % (label, given),
            "Logs: `build2/controls-runs/%s/%s/logs/` (untracked run output)." % (label, chosen.name), "",
            "**Result: %d of %d as expected, %d differ.**" % (len(rows) - len(different), len(rows), len(different)),
            "", "| program | receiver | check | expected | actual | printed lines missing | |",
            "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        text.append("| %s | %s | %s | %s | %s | %s | %s |" % (r[:6] + ("ok" if r[6] else "**differs**",)))
    out.mkdir(parents=True, exist_ok=True)
    (out / "RESULTS.md").write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    print("as expected", len(rows) - len(different), "of", len(rows))
    sys.exit(0 if not different else 1)


main()
