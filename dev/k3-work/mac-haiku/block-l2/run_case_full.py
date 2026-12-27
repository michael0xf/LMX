import pathlib
#!/usr/bin/env python3
"""Run one test file of the kernel's tests the acceptance way (short case, the tool's product, clang, the program) and print the
tool's words, the program's output and its exit code. Usage (from the repository root):
    python3 -B run_case.py KERNEL TOOL SOURCE_FILE ENTRY OUT_DIR
KERNEL is a kernel-3 folder (kernel/, tests/); SOURCE_FILE is copied into KERNEL/tests; OUT_DIR is a new folder under build/mac-haiku/."""
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path(".").resolve()
kernel, tool, source, entry, out = sys.argv[1:6]
kernel, tool, source, out = Path(kernel).resolve(), Path(tool).resolve(), Path(source).resolve(), Path(out).resolve()
name = source.name
shutil.copy(source, kernel / "tests" / name)
if out.exists():
    shutil.rmtree(out)                      # a folder of this runner only (OUT_DIR is one of mine, under build/mac-haiku/)
(out / "o").mkdir(parents=True)
# the preparation program is built by this same tool (LMX_PREPARE_TOOL) from this checkout (LMX_REPO), as the released build does; without
# them prepare_case.sh has no tool and every case stops at prepare: 2 (27 December 2026)
prep = sp.run(["sh", "tools/lmx_dev/prepare_case.sh", str(kernel), str(out / "s"), str(kernel / "tests" / name), entry],
              cwd=ROOT, env={**os.environ, "LMX_CASE_WAY": "long", "LMX_PREPARE_TOOL": str(tool), "LMX_REPO": str(ROOT)},
              stdout=sp.PIPE, stderr=sp.STDOUT)
print("prepare:", prep.returncode, prep.stdout.decode(errors="replace")[-200:].replace("\n", " | "))
t = sp.run([str(tool), "../s/recipe.lm2", "../s", "../s/program.lm2", "."], cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT)
print("tool:", t.returncode, t.stdout.decode(errors="replace").replace("\n", " | ")[:600])
if t.returncode:
    sys.exit(0)
c = sp.run(["clang", "-std=gnu99", os.environ.get("LMX_OPT", "-O0"), "-w", "-o", "lmx", "lmx.c", "-lpthread", "-lm"], cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT)
print("clang:", c.returncode)
if c.returncode:
    print("clang output (first 25 lines):")
    print("\n".join(c.stdout.decode(errors="replace").splitlines()[:25]))
r = sp.run(["./lmx"], cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=600)
(pathlib.Path(out) / "program.out").write_text(r.stdout.decode(errors="replace"), encoding="utf-8")
print("program output: full text in", pathlib.Path(out) / "program.out", "failures:", r.stdout.decode(errors="replace").count("failed case:"), "programs:", r.stdout.decode(errors="replace").count("failed program:"))
print("program exit:", r.returncode)
