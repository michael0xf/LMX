"""Interpreter run of migrated test texts on the accepted graph tool, in the lmx-dev sandbox-build slot.

    python -I -B dev/test_migration/sonnet/run_texts.py [--exit N] [--entry NAME] [--graph] <file> [...]

--exit N: the expected exit code of the program (default 0). --entry NAME: the entry column of the row; without it the
text runs as the root program. --graph: also print the graph after the run. A run says what the interpreter answers; it
says nothing about native or forced, and an answer of the former text must be compared before a failure is blamed on
the rewrite. Logs go to build2/test_migration/run-NN/.
"""
from pathlib import Path
import argparse
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GRAPH = ROOT / "build2/coder-grammar-20261127/stage-p0a4-02/coder-p0a402-graph02/graph_trans-prod.exe"


def no_slot(said):
    """The sandbox-build slot gave no run: busy, or refused for lack of memory. Not a result."""
    return "Pipeline busy" in said or '"execution":"unavailable"' in said


def fwd(path):
    return str(path).replace("\\", "/")


def require_text(source):
    """A file without a single line of program answers success by itself: it is refused, not checked."""
    lines = source.read_text(encoding="utf-8", errors="replace").splitlines()
    if not any(line.strip() and not line.lstrip().startswith("#") for line in lines):
        sys.exit("no program text in " + fwd(source) + ": nothing to check")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exit", default="0")
    parser.add_argument("--entry")
    parser.add_argument("--graph", action="store_true")
    parser.add_argument("files", nargs="+")
    given = parser.parse_args()
    out = ROOT / "build2/test_migration"
    out.mkdir(parents=True, exist_ok=True)
    number = 1
    while (out / ("run-%02d" % number)).exists():
        number += 1
    work = out / ("run-%02d" % number)
    work.mkdir()
    failed = 0
    for n, name in enumerate(given.files):
        source = Path(name).resolve()
        if not source.is_file():
            sys.exit("no such file: " + fwd(source))
        require_text(source)
        command = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GRAPH), "0", "entry",
                   given.exit, "--", "run", fwd(source), "1"] + ([given.entry] if given.entry else [])
        for attempt in range(120):
            done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if not no_slot(said):
                break
            time.sleep(5)
        log = re.search(r"sandbox-build log: (.*)", said)
        if log:
            said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
        said = said.replace("\r\n", "\n")
        (work / ("%03d.log" % n)).write_text(" ".join(command) + "\n" + said, encoding="utf-8", newline="\n")
        if no_slot(said):
            sys.exit("the sandbox-build slot stayed busy: no result for " + fwd(source))
        why = [line.strip() for line in said.split("\n")
               if line.startswith("l2_eternal_driver: exit") or line.startswith("graph:")]
        print("exit", done.returncode, "PASS" if done.returncode == 0 else "FAIL", fwd(source), " | ".join(why))
        failed += done.returncode != 0
        after = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", said, re.S)
        if given.graph and after:
            print(after.group(1))
    print("passed %d of %d; logs %s" % (len(given.files) - failed, len(given.files), fwd(work)))
    sys.exit(1 if failed else 0)


main()
