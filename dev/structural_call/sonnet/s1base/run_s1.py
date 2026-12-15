"""Baseline of the S1 controls on the accepted set (OPUS-SONNET-S1-BASE-20261129-16).

    python -I -B run_s1.py build          the nine programs of s1-controls
    python -I -B run_s1.py build z        the bare-name probes z1, z2 beside this script (question 3)
    python -I -B run_s1.py build n        the four programs of the design's draft 10 (f1 rewritten, f1_before,
                                          f1_outer, k1_own_name)

Under machine.lock.d: for each program of dev/structural_call/opus/s1-controls, the native binary by the accepted
graph-program command, and a forced binary by the same four commands as graph-program records them, with the emit mode
`forced` (the tool has no forced program command). Each binary runs with `0 entry N` and `0 entry N+1`, N the
interpreter answer of the base run. Outputs: build2/sonnet-s1base/build-NN/.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build2/sonnet-s1base"
SOURCES = ROOT / "dev/structural_call/opus/s1-controls"
STAGE = ROOT / "build2/opus-s3/stage-s3-01"
TOOL = STAGE / "opus-s301-tool01/lmxtool-tool.exe"
CF = ROOT / "build2/codex_fix250generationchain01"
BASE = CF / "cold-candidate48/full48/g2/frontend"
SET = ROOT / "build2/coder-grammar-20261127/stage-p0a4-02"
FE = SET / "coder-p0a402-feh01/l2trans.exe"
RT = SET / "coder-p0a402-rt02"
GRAPH = SET / "coder-p0a402-graph02/graph_trans-prod.exe"
LOCK = CF / "runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d"
VALUES = {"a1_short_before": 5, "a2_path_before": 5, "a3_short_after": 5, "a4_code_early": 3, "b1_box": 12,
          "c1_detached": 11, "d1_grandchild": 3, "e1_inner": 4, "f1_two_k": 3}


# z1: the interpreter answers 5 (the binary's real code is then 1); z2 exits 7.
PROBES = {"z1_bare_const": 1, "z2_bare_plain": 7}
if sys.argv[2:] == ["z"]:
    SOURCES, VALUES = HERE, PROBES
if sys.argv[2:] == ["n"]:
    VALUES = {"f1_two_k": 1, "f1_before": 1, "f1_outer": 5, "k1_own_name": 7}


def fwd(path):
    return str(path).replace("\\", "/")


def direct(cwd, argv, log, timeout=900):
    done = subprocess.run([fwd(a) for a in argv], cwd=cwd, capture_output=True, timeout=timeout, stdin=subprocess.DEVNULL)
    text = (done.stdout + done.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
    log.write_text(" ".join(map(fwd, argv)) + "\nexit " + str(done.returncode) + "\n" + text, encoding="utf-8",
                   newline="\n")
    return done.returncode, text


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def runs(work, name, mode, exe, value):
    row = {"sha256": digest(exe)}
    for expected in (value, value + 1):
        code, text = direct(exe.parent, [exe, "0", "entry", str(expected)],
                            work / ("%s.%s.entry%d.log" % (name, mode, expected)), 120)
        row["entry %d" % expected] = {"exit": code, "said": [l for l in text.split("\n")
                                      if l.startswith("l2_eternal_driver") or l.startswith("graph:")]}
    return row


def forced(work, name, native):
    """The commands of graph-program as its record holds them, emitted forced into a second directory."""
    target = work / (name + "-forced")
    target.mkdir()
    commands = [line[2:].split(" ") for line in (native / "record.txt").read_text(encoding="utf-8", errors="replace")
                .replace("\r", "").split("\n") if line.startswith("$ ")]
    assert len(commands) == 4, (name, len(commands))
    for step, (command, cwd) in enumerate(zip(commands, (target, STAGE / "src", target, target))):
        command = [a.replace(fwd(native) + "/", fwd(target) + "/") for a in command]
        if step == 0:
            assert command[-1] == "native"
            command[-1] = "forced"
        code, text = direct(cwd, command, target / ("step%d.log" % step))
        if code != 0:
            return {"build": code, "step": step, "said": [l for l in text.split("\n") if l.startswith("graph:")]}
    return target / "p-prod.exe"


OUT.mkdir(parents=True, exist_ok=True)
work = OUT / ("build-%02d" % (1 + len(list(OUT.glob("build-[0-9][0-9]")))))
work.mkdir()
report = {"tool": digest(TOOL), "graph": digest(GRAPH)}
waited = 0
while True:
    try:
        LOCK.mkdir()
        break
    except FileExistsError:
        time.sleep(10)
        waited += 10
        if waited > 480:
            sys.exit("machine.lock.d stays taken: nothing built")
try:
    for name, value in VALUES.items():
        source = SOURCES / (name + ".lm2")
        native = work / name
        code, text = direct(STAGE, [TOOL, "0", "entry", "0", "--", "graph-program", ROOT, STAGE, BASE, FE, RT, GRAPH,
                                    source, native], work / (name + ".graph-program.log"))
        row = {"source": digest(source), "graph-program": code,
               "said": [l for l in text.split("\n") if l.startswith("GRAPH-PROGRAM") or l.startswith("graph:")]}
        if code == 0:
            row["native"] = runs(work, name, "native", native / "p-prod.exe", value)
            built = forced(work, name, native)
            row["forced"] = runs(work, name, "forced", built, value) if isinstance(built, Path) else built
        else:
            row["record"] = (native / "record.txt").read_text(encoding="utf-8", errors="replace")[-1500:] \
                if (native / "record.txt").is_file() else ""
            row["emit"] = (native / "emit.log").read_text(encoding="utf-8", errors="replace")[-800:] \
                if (native / "emit.log").is_file() else ""
        report[name] = row
finally:
    LOCK.rmdir()
(work / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
for name in VALUES:
    row = report[name]
    print(name, "graph-program", row["graph-program"], row["said"][-1:] if row["graph-program"] else "")
    for mode in ("native", "forced"):
        if mode in row:
            if "sha256" in row[mode]:
                print("  ", mode, row[mode]["sha256"][:16], {k: (v["exit"], v["said"][:1]) for k, v in row[mode].items()
                                                          if k != "sha256"})
            else:
                print("  ", mode, row[mode])
    if row["graph-program"]:
        print(row.get("emit", "")[-600:])
print(work)
