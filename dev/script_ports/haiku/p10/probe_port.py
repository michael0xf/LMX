"""Probes the port exe step by step to find where the heap corruption happens (inside the sandbox)."""
import shutil
import subprocess
import sys
from pathlib import Path

EXE = Path(sys.argv[1]).resolve()
WORK = Path(sys.argv[2]).resolve()
if WORK.exists():
    shutil.rmtree(WORK)
(WORK / "e").mkdir(parents=True)
(WORK / "e" / "empty.lmx").write_bytes(b"")
(WORK / "e" / "one.lmx").write_bytes(b"Root:\n    int: x 1\n---\n")
probes = [
    ("help", ["-h"]),
    ("no args", []),
    ("unknown option", ["--bogus", "x"]),
    ("missing path", ["nope.lmx"]),
    ("empty file report", ["e/empty.lmx", "--report", "r0.json"]),
    ("one file preview", ["e/one.lmx"]),
    ("one file check", ["e/one.lmx", "--check"]),
    ("dir preview", ["e"]),
    ("dir report", ["e", "--report", "r1.json"]),
]
for label, args in probes:
    r = subprocess.run([str(EXE)] + args, cwd=WORK, capture_output=True, timeout=120)
    out = r.stdout.decode("utf-8", "replace").strip().replace("\r", "")
    err = r.stderr.decode("utf-8", "replace").strip().replace("\r", "")
    print(f"{label:22} rc {r.returncode} out {len(r.stdout)} err {len(r.stderr)} | {out[:150]} | {err[:150]}")
