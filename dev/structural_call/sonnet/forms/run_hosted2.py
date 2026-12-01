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


status, out = run([TOOL, "0", "entry", "0", "--", "suite", HERE / "hosted2/rows.tsv", ROOT, STAGE, BASE, FE, RT / "driver.o",
                   RUN / "hosted", RT / "driver-observe.o"], STAGE, RUN / "hosted.log", 3000)
for log in sorted((RUN / "hosted").glob("*/run-root0.log")):
    lines = [l for l in log.read_text(encoding="utf-8", errors="replace").splitlines() if "exit" in l or "lmx:" in l]
    print(log.parent.name, " | ".join(lines[-3:]) or "ran: expected code")
for log in sorted((RUN / "hosted").glob("*/p.L2.log")):
    said = [l for l in log.read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith("l2trans")]
    if said:
        print(log.parent.name, said)
print(out.splitlines()[-3:])
