"""Run the call form probes on the accepted set coder-p0a2f02.

graph/    lmxtool graph-check of every row (interpreter, native, forced)
hosted/   lmxtool suite over rows.tsv (hosted programs, native and walked, roots 0 and 1)
machine/  the module route of run_l2.py (translate, backend, gcc, run)
The accepted stage is copied once into a private folder; nothing outside this folder is written.
"""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build2/sonnet-callable-20261129/forms"
ACCEPTED = ROOT / "build2/coder-grammar-20261127/stage-p0a2-fu-02"
TOOL = ACCEPTED / "coder-p0a2f02-tool01/lmxtool-tool.exe"
FE = ACCEPTED / "coder-p0a2f02-feh01/l2trans.exe"
BACK = ACCEPTED / "coder-p0a2f02-feh01/l1trans.exe"
RT = ACCEPTED / "coder-p0a2f02-rt02"
GRAPH = ACCEPTED / "coder-p0a2f02-graph02/graph_trans-prod.exe"
BASE = ROOT / "build2/codex_fix250generationchain01/cold-candidate48/full48/g2/frontend"
GCC = Path("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")
RUN = OUT / sys.argv[1]
STAGE = OUT / "stage"
RUN.mkdir(parents=True)
if not STAGE.exists():
    STAGE.mkdir()
    for name in ("src", "headers", "tools", "tests"):
        shutil.copytree(ACCEPTED / name, STAGE / name)
    for name in ("inputs.list", "inputs.sha256"):
        shutil.copy2(ACCEPTED / name, STAGE / name)


def run(argv, cwd, log, limit):
    try:
        done = subprocess.run([str(a) for a in argv], cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=limit)
        log.write_bytes(done.stdout)
        return done.returncode, done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    except subprocess.TimeoutExpired:
        return "timeout", ""


def after(text):
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    return match.group(1) if match else ""


def answer(text):
    match = re.search(r"graph: (?:run|build|emit) answered (\d+)", text)
    if match:
        return match.group(0).replace("graph: ", "")
    return "completed" if "42 checks, 0 roots" in text else "?"


def value(block, place):
    holder, field = place.split("\\")
    match = re.search(r"(?m)^" + holder + r":\n(?:    .*\n)*?    int: " + field + r" (-?\d+)$", block)
    if not match:
        match = re.search(r"(?m)^" + holder + r":.*?int: " + field + r" (-?\d+)", block)
    return int(match.group(1)) if match else None


sys.path.insert(0, str(HERE))
digests = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (TOOL, FE, GRAPH, RT / "driver.o")}
report = {"sha256": digests, "graph": {}, "machine": {}}

for source in sorted((HERE / "graph").glob("*.lm3")):
    name = source.stem
    place = source.read_text(encoding="utf-8").splitlines()[0].split(": ", 1)[1].split(" is ")[0]
    expected_value = int(source.read_text(encoding="utf-8").splitlines()[0].split(" is ")[1].split()[0])
    _, text = run([GRAPH, "0", "entry", "0", "--", "run", source, "1", "Main"], STAGE, RUN / (name + ".interp0.log"), 120)
    expected = RUN / (name + ".expected")
    expected.write_text(after(text), encoding="utf-8", newline="\n")
    row = RUN / "graph-rows" / name
    row.parent.mkdir(exist_ok=True)
    status, out = run([TOOL, "0", "entry", "0", "--", "graph-check", ROOT, STAGE, BASE, FE, RT, GRAPH, row, source,
                       expected, "0", "1", "0", "Main"], STAGE, RUN / (name + ".check.log"), 900)
    routes = {}
    for route, log in (("interp", "interp.log"), ("native", "native/run.log"), ("forced", "forced/run.log")):
        path = row / log
        text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n") if path.exists() else ""
        if not text and route != "interp":
            emit = row / route / "emit.log"
            text = emit.read_text(encoding="utf-8", errors="replace") if emit.exists() else ""
        block = after(text)
        routes[route] = {"answer": answer(text), "value": value(block, place) if block else None}
    checks = [line.split()[1] + "=" + line.split()[3] for line in out.splitlines() if line.startswith("GRAPH-CHECK") and len(line.split()) > 3]
    report["graph"][name] = {"norm": expected_value, "exit": status, "checks": checks, "routes": routes}
    print("graph", name, expected_value, " ".join(checks),
          " ".join("%s:%s/%s" % (k, v["answer"], v["value"]) for k, v in routes.items()), flush=True)

status, out = run([TOOL, "0", "entry", "0", "--", "suite", HERE / "hosted/rows.tsv", ROOT, STAGE, BASE, FE, RT / "driver.o",
                   RUN / "hosted", RT / "driver-observe.o"], STAGE, RUN / "hosted.log", 3000)
report["hosted"] = {"exit": status, "tail": out.splitlines()[-40:]}
print("hosted suite exit", status, flush=True)

SRC = STAGE / "src"
for source in sorted((HERE / "machine").glob("*.lm2")):
    name = source.stem
    case = RUN / "machine" / name
    case.mkdir(parents=True)
    header, lm1, c, exe = (case / (name + ext) for ext in (".h.lm1", ".lm1", ".c", ".exe"))
    steps = [
        ("L2", SRC, [FE, "0", "entry", "0", "--", "--library", "--machine", "main", "--header", header, source,
                     "l2src/convert.lm2", "l2src/primitive.lm2", lm1]),
        ("Header", case, [BACK, "--unit-root", case, header.name, name + ".lm1.h"]),
        ("C", case, [BACK, "--unit-root", case, lm1.name, c.name]),
        ("Link", case, [GCC, "-std=gnu11", "-O0", "-Werror=implicit-function-declaration",
                        "-Werror=incompatible-pointer-types", c.name, "-o", exe.name]),
        ("Run", case, [exe]),
    ]
    record = {}
    for phase, cwd, argv in steps:
        status, text = run(argv, cwd, case / (phase + ".log"), 60)
        record[phase] = status
        if status != 0:
            record["diagnostic"] = [line for line in text.splitlines() if line.startswith("l2trans")] or text.splitlines()[-4:]
            break
    report["machine"][name] = record
    print("machine", name, json.dumps(record), flush=True)

(RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
