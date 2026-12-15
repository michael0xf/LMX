"""Run Fable's visibility control, its twin and the letter's own form on a graph tool and record the outcomes.

    python -I -B dev/physical_write/sonnet/controls2/run_visibility.py TOOL LABEL [OUTDIR]

TOOL is a graph_trans-prod.exe, LABEL its name. OUTDIR defaults to visibility/candidate-LABEL next to this file.
Interp only, in the lmx-dev sandbox-build slot. Writes OUTDIR/RESULTS.md (the rule, the expected outcome, the observed
outcome) and OUTDIR/logs/<name>.log. This is a record, apart from the 25 controls and no gate: exit 0 when every
program gave a result, whatever it is; exit 2 when one gave none.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
HERE = Path(__file__).resolve().parent / "visibility"
RULE = ("a name is visible at a use when the walker has passed its declaration by then; the whole DATA of an owner is "
        "passed before its CODE is called, so a method calls a sibling described later by its short name "
        "(#declaration-visibility, FABLE-OPUS-VISIBILITY-AT-CALL-20261130-01)")
PROGRAMS = (("later_sibling", "the control", "exit 7"), ("earlier_sibling", "the twin, order swapped", "exit 7"),
            ("as_written", "the first letter's form, D: at the root",
             "a refusal: D: at the root is a call and declares no D (Fable's answer on the form)"))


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
    out = Path(sys.argv[3]).resolve() if len(sys.argv) == 4 else HERE / ("candidate-" + label)
    if not tool.is_file():
        sys.exit("no graph tool: " + str(tool))
    digest = hashlib.sha256(tool.read_bytes()).hexdigest()
    lines = ["# Visibility at a call on " + label, "",
             "Graph tool `%s`, sha256 `%s`. Interp, sandbox slot." % (str(tool).replace("\\", "/"), digest),
             "Command: `python -I -B dev/physical_write/sonnet/controls2/run_visibility.py TOOL %s`." % label, ""]
    complete = True
    for name, role, expected in PROGRAMS:
        work = ROOT / "build2/sonnet-physw/visibility" / label
        work.mkdir(parents=True, exist_ok=True)
        command, said, result = run(tool, HERE / (name + ".lm2"), work)
        complete = complete and not result.startswith("NO RESULT")
        if said is not None:
            logs = out / "logs"
            logs.mkdir(parents=True, exist_ok=True)
            (logs / (name + ".log")).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        lines += ["`%s.lm2` (%s):" % (name, role), "- Rule: %s." % RULE, "- Expected outcome: %s." % expected,
                  "- Observed outcome: %s." % result, ""]
        print(name, "| expected", expected, "| observed", result, flush=True)
    out.mkdir(parents=True, exist_ok=True)
    (out / "RESULTS.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    sys.exit(0 if complete else 2)


main()
