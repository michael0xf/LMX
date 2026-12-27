#!/usr/bin/env python3
# run_case_pkg.py (mac-haiku, 27 December 2026): block-l2/run_case_full.py with the include folders of the package number on the clang
# line when LMX_CASE_PACKAGES names it: its decNumber and libbf headers (number.defines: default.include=decnumber, libbf), from the
# vendored library of the repository. Otherwise the same. Usage (from the repository root):
#   python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_case_pkg.py KERNEL TOOL SOURCE_FILE ENTRY OUT_DIR
import os
import pathlib
import shutil
import subprocess as sp
import sys

ROOT = pathlib.Path(".").resolve()
kernel, tool, source, entry, out = sys.argv[1:6]
kernel, tool, source, out = pathlib.Path(kernel).resolve(), pathlib.Path(tool).resolve(), pathlib.Path(source).resolve(), pathlib.Path(out).resolve()
name = source.name
shutil.copy(source, kernel / "tests" / name)
if out.exists():
    shutil.rmtree(out)
(out / "o").mkdir(parents=True)
prep = sp.run(["sh", "tools/lmx_dev/prepare_case.sh", str(kernel), str(out / "s"), str(kernel / "tests" / name), entry],
              cwd=ROOT, env={**os.environ, "LMX_CASE_WAY": "long"}, stdout=sp.PIPE, stderr=sp.STDOUT)
print("prepare:", prep.returncode, prep.stdout.decode(errors="replace")[-200:].replace("\n", " | "))
t = sp.run([str(tool), "../s/recipe.lm2", "../s", "../s/program.lm2", "."], cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT)
print("tool:", t.returncode, t.stdout.decode(errors="replace").replace("\n", " | ")[:600])
if t.returncode:
    sys.exit(0)
vendor = ROOT / "third_party" / "lmx_c99_compact" / "vendor"
extra = []
if "number" in os.environ.get("LMX_CASE_PACKAGES", "").split():
    extra = ["-I" + str(vendor / "decnumber"), "-I" + str(vendor / "libbf")]
c = sp.run(["clang", "-std=gnu99", os.environ.get("LMX_OPT", "-O0"), "-w", *extra, "-o", "lmx", "lmx.c", "-lpthread", "-lm"],
           cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT)
print("clang:", c.returncode)
if c.returncode:
    print("clang output (first 25 lines):")
    print("\n".join(c.stdout.decode(errors="replace").splitlines()[:25]))
    sys.exit(0)
r = sp.run(["./lmx"], cwd=out / "o", stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=600)
(pathlib.Path(out) / "program.out").write_text(r.stdout.decode(errors="replace"), encoding="utf-8")
print("program output: full text in", pathlib.Path(out) / "program.out")
print("program exit:", r.returncode)
