"""The S0 controls on the accepted set. Interpreter runs and prints go through the sandbox-build slot; the builds
(graph-check, graph-program and the runs of the built binaries) hold machine.lock.d, as the opus S3 acceptance does.

    python -I -B run_s0.py run|build
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build2/sonnet-s0"
STAGE = ROOT / "build2/opus-s3/stage-s3-01"
TOOL = STAGE / "opus-s301-tool01/lmxtool-tool.exe"
CF = ROOT / "build2/codex_fix250generationchain01"
BASE = CF / "cold-candidate48/full48/g2/frontend"
SET = ROOT / "build2/coder-grammar-20261127/stage-p0a4-02"
FE = SET / "coder-p0a402-feh01/l2trans.exe"
RT = SET / "coder-p0a402-rt02"
GRAPH = SET / "coder-p0a402-graph02/graph_trans-prod.exe"
LOCK = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
VALUES = {"empty": 5, "call_one": 5, "call_two": 2, "all": 12}


def fwd(path):
    return str(path).replace("\\", "/")


def sandbox(cwd, argv, log):
    command = [str(DRIVER), "--root", str(ROOT), "sandbox-build", "--cwd", fwd(cwd), "--"] + [fwd(a) for a in argv]
    done = subprocess.run(command, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
    said = done.stdout.decode("utf-8", "replace") + done.stderr.decode("utf-8", "replace")
    found = re.search(r"sandbox-build log: (.*)", said)
    text = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
    log.write_text(" ".join(map(fwd, argv)) + "\nexit " + str(done.returncode) + "\n" + text, encoding="utf-8",
                   newline="\n")
    return done.returncode, text.replace("\r\n", "\n")


def direct(cwd, argv, log, timeout=900):
    done = subprocess.run([fwd(a) for a in argv], cwd=cwd, capture_output=True, timeout=timeout,
                          stdin=subprocess.DEVNULL)
    text = (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
    log.write_text(" ".join(map(fwd, argv)) + "\nexit " + str(done.returncode) + "\n" + text, encoding="utf-8",
                   newline="\n")
    return done.returncode, text


def block(text, mark):
    found = re.search(r"GRAPH-%s-BEGIN\n(.*?)GRAPH-%s-END" % (mark, mark), text, re.S)
    return found.group(1) if found else ""


def fields(dump):
    """The values of the fields of Counter in a printed graph."""
    inner = re.search(r"\n    Counter:\n(.*?)\n    end: Counter", "\n" + dump, re.S)
    return dict(re.findall(r"int: (\w+) (-?\d+)", inner.group(1))) if inner else {}


def lines(text):
    return [l for l in text.split("\n") if "answered" in l or "l2_eternal_driver" in l or l.startswith("GRAPH")
            and "BEGIN" not in l and "END" not in l]


report = {"tool": hashlib.sha256(TOOL.read_bytes()).hexdigest()[:8],
          "graph": hashlib.sha256(GRAPH.read_bytes()).hexdigest()[:8]}
OUT.mkdir(parents=True, exist_ok=True)
mode = sys.argv[1]
work = OUT / (mode + "%02d" % (1 + len(list(OUT.glob(mode + "[0-9][0-9]")))))
work.mkdir()
if mode == "run":
    for source in sorted(HERE.glob("d_*.lm2")):
        name = source.stem
        code, text = sandbox(work, [GRAPH, "0", "entry", "0", "--", "run", source, "1", "Main"], work / (name + ".run.log"))
        report[name] = {"exit": code, "said": lines(text), "Counter": fields(block(text, "AFTER"))}
        (work / (name + ".expected")).write_text(block(text, "AFTER"), encoding="utf-8", newline="\n")
    for source in ("d_all.lm2", "r_all.lm2", "d_row13.lm2", "d_row14.lm2"):
        code, text = sandbox(work, [GRAPH, "0", "entry", "0", "--", "check", HERE / source], work / (source[:-4] + ".check.log"))
        report["check " + source] = {"exit": code, "before": block(text, "BEFORE")}
    for name, value in VALUES.items():
        row = {}
        for expected in (value, value + 1):
            code, text = sandbox(work, [GRAPH, "0", "entry", str(expected), "--", "run", HERE / ("r_%s.lm2" % name), "1"],
                                 work / ("r_%s.run%d.log" % (name, expected)))
            row[str(expected)] = {"exit": code, "said": lines(text)}
        report["r_" + name] = row
else:
    runs = sorted(p for p in OUT.glob("run*") if p.is_dir())[-1]
    waited = 0
    while True:
        try:
            LOCK.mkdir()
            break
        except FileExistsError:
            time.sleep(10)
            waited += 10
            if waited > 3000:
                sys.exit("machine.lock.d stays taken")
    try:
        for source in sorted(HERE.glob("d_*.lm2")):
            name = source.stem
            expected = runs / (name + ".expected")
            said = (runs / (name + ".run.log")).read_text(encoding="utf-8")
            answered = re.search(r"graph: run answered (\d+)", said)
            exit_args = ["1", "1", answered.group(1)] if answered else ["0", "1", "0"]
            code, text = direct(STAGE, [TOOL, "0", "entry", "0", "--", "graph-check", ROOT, STAGE, BASE, FE, RT, GRAPH,
                                        work / name, source, expected] + exit_args + ["Main"], work / (name + ".graph-check.log"))
            report["graph-check " + name] = {"exit": code, "expected_exit": exit_args,
                                             "said": [l for l in text.split("\n") if l.startswith("GRAPH-CHECK")]}
        for name, value in VALUES.items():
            target = work / ("r_" + name)
            code, text = direct(STAGE, [TOOL, "0", "entry", "0", "--", "graph-program", ROOT, STAGE, BASE, FE, RT, GRAPH,
                                        HERE / ("r_%s.lm2" % name), target], work / ("r_%s.graph-program.log" % name))
            row = {"build": code, "said": [l for l in text.split("\n") if l.startswith("GRAPH-PROGRAM")]}
            if code == 0:
                row["exe"] = hashlib.sha256((target / "p-prod.exe").read_bytes()).hexdigest()[:16]
                for expected in (value, value + 1):
                    got, said = direct(target, [target / "p-prod.exe", "0", "entry", str(expected)],
                                       work / ("r_%s.exe%d.log" % (name, expected)), 120)
                    row[str(expected)] = {"exit": got, "said": lines(said)[-3:]}
            report["graph-program r_" + name] = row
    finally:
        LOCK.rmdir()
(work / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(json.dumps(report, ensure_ascii=False, indent=1)[:12000])
