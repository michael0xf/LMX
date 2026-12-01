"""Parse check of migrated test texts: `graph_trans check FILE` for each, in the lmx-dev sandbox-build slot.

    python -I -B dev/test_migration/sonnet/check_texts.py <file or directory> [...]

Prints every text that does not parse, with the parser's line, and the count. Exit 1 when any text fails. A text that
parses is not thereby accepted: nothing runs. Logs and check.tsv go to build2/test_migration/check-NN/.
"""
from pathlib import Path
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
    files = []
    for given in sys.argv[1:]:
        path = Path(given).resolve()
        found = sorted(path.rglob("*")) if path.is_dir() else [path]
        files += [p for p in found if p.suffix in (".lm2", ".lm3", ".lmx")]
    if not files:
        sys.exit(__doc__)
    for source in files:
        require_text(source)
    out = ROOT / "build2/test_migration"
    out.mkdir(parents=True, exist_ok=True)
    number = 1
    while (out / ("check-%02d" % number)).exists():
        number += 1
    work = out / ("check-%02d" % number)
    work.mkdir()
    rows = []
    for n, source in enumerate(files):
        command = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GRAPH), "0", "entry",
                   "0", "--", "check", fwd(source)]
        # The slot is shared: a busy slot is no answer about the text, so the call waits and repeats.
        for attempt in range(120):
            done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if not no_slot(said):
                break
            time.sleep(5)
        log = re.search(r"sandbox-build log: (.*)", said)
        if log:
            said = Path(log.group(1).strip()).read_text(encoding="utf-8", errors="replace")
        (work / ("%03d.log" % n)).write_text(fwd(source) + "\n" + said, encoding="utf-8", newline="\n")
        if no_slot(said):
            sys.exit("the sandbox-build slot stayed busy: no result for " + fwd(source))
        why = [re.sub(r"^graph: \S+?\.lm\w:", "line ", line.strip()) for line in said.splitlines()
               if line.startswith("graph:")]
        shown = source.relative_to(ROOT).as_posix() if source.is_relative_to(ROOT) else fwd(source)
        rows.append((done.returncode, shown, " | ".join(why)))
    (work / "check.tsv").write_text("".join("%d\t%s\t%s\n" % row for row in rows), encoding="utf-8", newline="\n")
    for code, name, why in rows:
        if code != 0:
            print(code, name, why)
    parsed = sum(1 for row in rows if row[0] == 0)
    print("parsed %d of %d; %s" % (parsed, len(rows), fwd(work / "check.tsv")))
    sys.exit(0 if parsed == len(rows) else 1)


main()
