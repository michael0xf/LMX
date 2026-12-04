"""SOL-SONNET-COMMA-20261203-01: the eight operator-boundary inputs of 2294c6a6b, interp, native and forced, on one stage.

    python -I -B build2/sol-comma-probes-sonnet/run_probes.py LABEL NEW_RUN_NAME

LABEL is the build label (build2/opus-lw/stage-LABEL, tag opus-LABEL). The run refuses until the build log of LABEL
says LW-BUILT or LW-QUICK-BUILT. The inputs are taken from git 2294c6a6b into the run directory; the expected values
are the CASES table of that commit's check_operator_boundaries.py. Each row goes through the standard
`lmxtool graph-check` (interpreter in the graph tool; native and forced: emit-check, l1trans, gcc -O0, link with the
runtime's driver.o, run of the image), inside `lmx-dev sandbox-build` (the second shared slot). graph-check's own
PASS/FAIL is not used (its expected-dump file is an empty placeholder): the phase and the four Observed fields are read
from the logs and the printed graph of each route. Writes RUN/results.tsv and RUN/summary.txt.
"""
import hashlib
import importlib.util
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = ROOT / "build2/sol-comma-probes-sonnet"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
BASE = ROOT / "build2/codex_fix250generationchain01/cold-candidate48/full48/g2/frontend"
COMMIT = "2294c6a6b"
WITNESS = "steps/witnesses/expression-grouping-20261203/"
ROUTES = ("interp", "native", "forced")


def git_bytes(path):
    return subprocess.run(["git", "-C", str(ROOT), "show", COMMIT + ":" + path], capture_output=True, check=True).stdout


def digest(data):
    return hashlib.sha256(data).hexdigest()


def posix(p):
    return str(p).replace("\\", "/")


def text(path):
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") if path.is_file() else ""


def stage_matches(stage):
    """Every source the commit changed, against the stage copy (line endings normalised)."""
    names = subprocess.run(["git", "-C", str(ROOT), "show", "--name-only", "--format=", COMMIT], capture_output=True,
                           text=True, check=True).stdout.split()
    rows = []
    for name in names:
        for marker in ("/s5/src/", "/s5/tools/"):
            if marker in name:
                rel = name.split("/s5/", 1)[1]
                want = digest(git_bytes(name).replace(b"\r\n", b"\n"))
                copy = stage / rel
                have = digest(copy.read_bytes().replace(b"\r\n", b"\n")) if copy.is_file() else "missing"
                rows.append((rel, "same" if want == have else "DIFFERENT"))
    return rows


def fields_of(log, names):
    """The four Observed fields of the graph printed after execution; None where the log prints no such graph."""
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", log, re.S)
    if not match:
        return None
    seen = {}
    for line in match.group(1).splitlines():
        line = line.strip()
        if line == "end: Observed":
            break
        parts = line.split()
        if len(parts) == 3 and parts[0] == "int:" and parts[1] in names:
            seen[parts[1]] = int(parts[2])
    return tuple(seen.get(n) for n in names)


def diagnosis(log):
    found = re.findall(r"^graph: .*$", log, re.M)
    return " | ".join(found)


def route_result(row, route, names):
    """(phase, executed, fields, diagnosis): phase ok / run-N / build-N / emit-N / stop / <step> failed / not-run."""
    if route == "interp":
        log = text(row / "interp.log")
        if not log:
            return "not-run", False, None, ""
        found = re.search(r"^graph: (build|run|emit) answered (\d+)$", log, re.M)
        phase = "-".join(found.groups()) if found else ("ok" if "42 checks, 0 roots" in log else "no-verdict")
        executed = not phase.startswith("build-")
        return phase, executed, fields_of(log, names), diagnosis(log)
    folder = row / route
    emit = text(folder / "emit.log")
    if not emit:
        return "not-run", False, None, ""
    found = re.search(r"^graph: (build|emit) answered (\d+)$", emit, re.M)
    if found or not (folder / "p.lm1").is_file():
        phase = "-".join(found.groups()) if found else "emit failed"
        return phase, False, None, diagnosis(emit)
    for step, product in (("L1.log", "p.c"), ("CC.log", "p.o"), ("LD.log", "p-prod.exe")):
        if not (folder / product).is_file():
            return step[:-4] + " failed", False, None, " ".join(text(folder / step).split())[-300:]
    run = text(folder / "run.log")
    if not run:
        return "image not run", False, None, diagnosis(emit)
    answered = re.search(r"^graph: run answered (\d+)$", run, re.M)
    if answered:
        phase = "run-" + answered.group(1)
    elif "lmx: R0 was stopped" in run:
        phase = "stop"
    elif "42 checks, 0 roots" in run:
        phase = "ok"
    else:
        phase = "no-verdict"
    return phase, True, fields_of(run, names), diagnosis(run) or diagnosis(emit)


def judge(expected, phase, fields):
    """As check_operator_boundaries.py: `ok` rows need phase ok and the fields; `rejected` rows need a refusal and
    untouched counters. A refusal before the image exists (build-N, emit-N) has no Observed fields: it is a refusal
    with nothing executed, reported as such."""
    outcome, values = expected
    refused = phase.startswith(("run-", "build-", "emit-")) or phase == "stop"
    if outcome == "ok":
        return "PASS" if phase == "ok" and fields == values else "FAIL"
    if not refused:
        return "FAIL"
    if fields is None:
        return "PASS (refused, not executed)" if phase.startswith(("build-", "emit-")) else "FAIL (no fields)"
    return "PASS" if fields == values else "FAIL"


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"[A-Za-z0-9_-]+", sys.argv[2]):
        sys.exit(__doc__)
    label = sys.argv[1]
    run = HERE / sys.argv[2]
    stage = ROOT / ("build2/opus-lw/stage-" + label)
    tag = "opus-" + label
    log = text(ROOT / ("build2/opus-lw/%s-build.out" % label))
    if "LW-BUILT" not in log and "LW-QUICK-BUILT" not in log:
        sys.exit("REFUSED: the build of %s has not reported LW-BUILT / LW-QUICK-BUILT" % label)
    tool = stage / (tag + "-tool01") / "lmxtool-tool.exe"
    fe = stage / (tag + "-feh01") / "l2trans.exe"
    rt = stage / (tag + "-rt02")
    graph = stage / (tag + "-graph02") / "graph_trans-prod.exe"
    for product in (DRIVER, tool, fe, rt / "driver.o", graph):
        if not product.is_file():
            sys.exit("REFUSED: missing %s" % product)
    run.mkdir(parents=True, exist_ok=False)
    source = run / "operator-boundaries.lm3"
    source.write_bytes(git_bytes(WITNESS + "operator-boundaries.lm3"))
    checker = run / "check_operator_boundaries.py"
    checker.write_bytes(git_bytes(WITNESS + "check_operator_boundaries.py"))
    # The commit's checker holds the expectation table; it imports check_scope from the cwd, so load it from the root.
    old = Path.cwd()
    import os
    os.chdir(ROOT)
    spec = importlib.util.spec_from_file_location("boundaries", checker)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    os.chdir(old)
    names, cases = module.FIELDS, module.CASES
    placeholder = run / "unused.expected"
    placeholder.write_bytes(b"")
    header = ["commit %s; stage %s" % (COMMIT, posix(stage)),
              "input operator-boundaries.lm3 sha256 %s" % digest(source.read_bytes()),
              "graph %s sha256 %s" % (posix(graph), digest(graph.read_bytes())),
              "frontend sha256 %s; driver.o sha256 %s" % (digest(fe.read_bytes()), digest((rt / "driver.o").read_bytes()))]
    header += ["stage source %s: %s" % row for row in stage_matches(stage)]
    rows = []
    for name, expected in cases.items():
        folder = run / name
        folder.mkdir()
        entry = "Case\\" + name
        command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(folder), "--",
                   posix(tool), "0", "entry", "0", "--", "graph-check", posix(ROOT), posix(stage), posix(BASE),
                   posix(fe), posix(rt), posix(graph), posix(folder / "check"), posix(source), posix(placeholder),
                   "0", "1", "0", entry]
        for attempt in range(360):
            done = subprocess.run(command, capture_output=True, timeout=3600, stdin=subprocess.DEVNULL)
            said = (done.stdout + done.stderr).decode("utf-8", "replace")
            if "Pipeline busy" not in said and '"execution":"unavailable"' not in said:
                break
            time.sleep(10)
        (folder / "sandbox.log").write_text(said, encoding="utf-8")
        (folder / "command.txt").write_text(" ".join(command) + "\n", encoding="utf-8")
        if not (folder / "check").is_dir():
            sys.exit("REFUSED: %s did not run, see %s" % (name, posix(folder / "sandbox.log")))
        for route in ROUTES:
            phase, executed, fields, said_why = route_result(folder / "check", route, names)
            rows.append((name, route, "%s %s" % (expected[0], expected[1]), phase, "yes" if executed else "no",
                         *("-" if fields is None else str(v) for v in (fields or (None,) * 4)),
                         judge(expected, phase, fields), said_why))
            print(name, route, phase, "executed" if executed else "not executed", fields, rows[-1][-2], flush=True)
    columns = ["entry", "route", "expected", "phase", "executed", *names, "verdict", "diagnosis"]
    (run / "results.tsv").write_text("\n".join("\t".join(map(str, r)) for r in [columns] + rows) + "\n",
                                     encoding="utf-8", newline="\n")
    summary = header[:]
    for route in ROUTES:
        mine = [r for r in rows if r[1] == route]
        summary.append("%s: %d/%d PASS" % (route, sum(r[9].startswith("PASS") for r in mine), len(mine)))
    (run / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(summary))
    return int(any(not r[9].startswith("PASS") for r in rows if r[1] != "interp"))


if __name__ == "__main__":
    raise SystemExit(main())
