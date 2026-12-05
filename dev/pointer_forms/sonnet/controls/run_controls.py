"""Run the declaration-form controls on a graph tool and compare with EXPECTED.tsv.

    python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL LABEL

TOOL is a graph_trans-prod.exe, LABEL its name. Interp only, `run FILE 1 Case\\run`.
Uses lmx-dev sandbox-build when present; otherwise invokes the Graph directly (Mac / no driver).
A row `exit N` is met by that exit code and the expected line, as a whole line, in the graph printed after the run. A
row `refusal` is met by a `run N` or `build answered N` answer; it means something only when the accepting control of
the same form passes. A row `call refusal` requires a positive Graph answer from the run phase. Writes candidate-LABEL/RESULTS.md and candidate-LABEL/logs/<program>.log. Exit 0 when all rows
are as expected, else 1.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from host_paths import lmx_dev, repo_root  # noqa: E402

ROOT = repo_root()
DRIVER = lmx_dev(ROOT)


def run(tool, source, work):
    """The command, the driver's text and the result of one program; text None when the slot stays closed."""
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    if DRIVER is not None:
        command = [
            str(DRIVER),
            "--root",
            str(ROOT),
            "sandbox-build",
            "--cwd",
            str(work),
            "--",
            str(tool),
            "0",
            "entry",
            "0",
            "--",
            "run",
            str(source),
            "1",
            r"Case\run",
        ]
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
    else:
        command = [str(tool), "0", "entry", "0", "--", "run", str(source), "1", r"Case\run"]
        done = subprocess.run(
            command,
            capture_output=True,
            timeout=3600,
            stdin=subprocess.DEVNULL,
            cwd=str(work),
        )
        said = (done.stdout + done.stderr).decode("utf-8", "replace")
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
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    tool = Path(sys.argv[1]).resolve()
    label = sys.argv[2]
    out = HERE / ("candidate-" + label)
    if not tool.is_file():
        sys.exit("no graph tool: " + str(tool))
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()
    lines = (HERE / "EXPECTED.tsv").read_text(encoding="utf-8").split("\n")
    expected = [dict(zip(lines[0].split("\t"), line.split("\t"))) for line in lines[1:] if line]
    rows = []
    work = ROOT / "build2/sonnet-ptr" / label
    work.mkdir(parents=True, exist_ok=True)
    mode = "lmx-dev sandbox" if DRIVER is not None else "direct Graph (no lmx-dev)"
    for row in expected:
        name = row["program"]
        command, said, result = run(tool, HERE / "programs" / (name + ".lm3"), work)
        if said is not None:
            logs = out / "logs"
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(str(a) for a in command) + "\n" + said, encoding="utf-8", newline="\n")
        line = row["expected printed line after the run"]
        found = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", said or "", re.S)
        printed = [text.strip() for text in found.group(1).split("\n")] if found else []
        seen = next((text for text in printed if text.startswith("int: seen")), "")
        if row["expected"] == "call refusal":
            same = re.fullmatch(r"run [1-9][0-9]*", result) is not None
        elif row["expected"] == "refusal":
            same = result.startswith("run ") or result.startswith("build answered ")
            # A refusal row with a printed line also says what the graph holds after the refusal (no partial write): the line must stand in it.
            if same and line and result.startswith("run "):
                same = line in printed
        else:
            same = result == row["expected"] and line in printed
        rows.append((name, row["form"], row["expected"] + (", " + line if line else ""),
                     result + (", " + seen if seen else ""), "ok" if same else "**differs**"))
        print(name, "|", result, seen, "|", "as expected" if same else "DIFFERS", flush=True)
    different = [r[0] for r in rows if r[4] != "ok"]
    text = ["# Declaration-form controls on " + label, "",
            "Graph tool `%s`, sha256 `%s`. Interp, %s." % (str(tool).replace("\\", "/"), digest, mode),
            "Command: `python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL %s`." % label, "",
            "**Result: %d of %d as expected, %d differ.**" % (len(rows) - len(different), len(rows), len(different)),
            "", "| program | form | expected | actual | |", "| --- | --- | --- | --- | --- |"]
    for r in rows:
        text.append("| %s | `%s` | %s | %s | %s |" % r)
    out.mkdir(parents=True, exist_ok=True)
    (out / "RESULTS.md").write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    print("as expected", len(rows) - len(different), "of", len(rows))
    sys.exit(0 if not different else 1)


main()
