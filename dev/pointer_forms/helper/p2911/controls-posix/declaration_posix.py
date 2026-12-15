"""POSIX twin of dev/pointer_forms/sonnet/controls/run_controls.py (CODER-HELPER-CORPUS-MIGRATION-20261204-13).

    python3 -I -B declaration_posix.py TOOL LABEL OUT_DIR

The same 238 rows of dev/pointer_forms/sonnet/controls/EXPECTED.tsv, the same interp `run FILE 1
Case\\run` operation, the same result parsing and the same verdicts -- but the Graph binary is
called DIRECTLY (no lmx-dev sandbox-build slot, no machine.lock.d), and the receipts (RESULTS.md,
logs/, work/) go to OUT_DIR instead of a candidate- directory beside the fixtures. The fixtures
are read-only. Exit 0 when all rows are as expected, else 1.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[5]


def run(tool, source, work):
    """The command, the tool's own text and the result of one program."""
    command = [str(tool), "0", "entry", "0", "--", "run", str(source), "1", "Case\\run"]
    done = subprocess.run(command, capture_output=True, timeout=300, cwd=str(work),
                          stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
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
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    tool = Path(sys.argv[1]).resolve()
    label = sys.argv[2]
    out = Path(sys.argv[3]).resolve()
    if not tool.is_file():
        sys.exit("no graph tool: " + str(tool))
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()
    lines = (ROOT / "dev/pointer_forms/sonnet/controls/EXPECTED.tsv").read_text(encoding="utf-8").split("\n")
    expected = [dict(zip(lines[0].split("\t"), line.split("\t"))) for line in lines[1:] if line]
    rows = []
    work = out / "work"
    work.mkdir(parents=True, exist_ok=True)
    for row in expected:
        name = row["program"]
        command, said, result = run(tool, ROOT / "dev/pointer_forms/sonnet/controls/programs" / (name + ".lm3"), work)
        if said is not None:
            logs = out / "logs"
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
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
            "Graph tool `%s`, sha256 `%s`. Interp, direct call, POSIX twin of run_controls.py (no sandbox slot)." % (str(tool), digest),
            "Command: `python3 -I -B dev/pointer_forms/helper/p2911/controls-posix/declaration_posix.py TOOL %s OUT_DIR`." % label, "",
            "**Result: %d of %d as expected, %d differ.**" % (len(rows) - len(different), len(rows), len(different)),
            "", "| program | form | expected | actual | |", "| --- | --- | --- | --- | --- |"]
    for r in rows:
        text.append("| %s | `%s` | %s | %s | %s |" % r)
    out.mkdir(parents=True, exist_ok=True)
    (out / "RESULTS.md").write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    print("as expected", len(rows) - len(different), "of", len(rows))
    sys.exit(0 if not different else 1)


main()
