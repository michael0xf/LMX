"""Compares the error output (stderr, stdout, exit status) of the reference and the port on inputs that fail.
Usage: python -I -B p10_stderr.py <reference script> <port exe> <work dir>"""
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REF = Path(sys.argv[1]).resolve()
EXE = Path(sys.argv[2]).resolve()
WORK = Path(sys.argv[3]).resolve()


def clear(func, path, _exc):
    import os
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


if WORK.exists():
    shutil.rmtree(WORK, onexc=clear)
WORK.mkdir(parents=True)
(WORK / "bad").mkdir()
(WORK / "bad" / "invalid.lmx").write_bytes(b"Root:\n\xff\xfe bad utf8\n")
(WORK / "bad" / "ok.lmx").write_bytes(b"Root:\n    int: x 1\n---\n")
(WORK / "empty").mkdir()

CASES = [
    ("no arguments", []),
    ("unknown option", ["--bogus", "bad"]),
    ("missing path", ["nope.lmx"]),
    ("invalid utf-8 file", ["bad/invalid.lmx", "--check"]),
    ("invalid utf-8 in directory", ["bad", "--check"]),
    ("empty directory", ["empty", "--check"]),
    ("report to missing dir", ["bad/ok.lmx", "--report", "nodir/r.json"]),
]
for label, args in CASES:
    out = []
    for side in ("ref", "port"):
        if side == "ref":
            cmd = [sys.executable, "-X", "utf8", "-B", str(REF)] + args
        else:
            cmd = [str(EXE)] + args
        r = subprocess.run(cmd, cwd=WORK, capture_output=True, timeout=120)
        err = r.stderr.decode("utf-8", "replace").replace("\r", "")
        print(f"== {label} [{side}] rc {r.returncode}")
        print("   stdout:", r.stdout.decode("utf-8", "replace").strip()[:200].replace("\n", " | "))
        for line in err.strip().split("\n")[-4:]:
            print("   stderr:", line[:220])
