#!/usr/bin/env python3
"""Translate each single-file package of the library with kernel 218's tool, one after another (the short way).

Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/library-count/run_library.py RUN [pkg ...]
RUN names the result folder build/mac-haiku/library-count/results/RUN (a new name for each run: nothing is removed).
Each package's probe is copied into the KERNEL's tests folder (a build copy of kernel 218), prepared by tools/lmx_dev/prepare_case.sh with
LMX_CASE_PACKAGES=<pkg> and LMX_PACKAGES=<pkgs>, then translated by the tool. The result per package: the preparation, the tool's
exit code and the tool's words. Written to results/RUN/results.tsv; a package's case folder is removed once its row is read.
Environment: TOOL (default: product 2 of the unpatched 218, build/mac-haiku/library-count/gen218/b/3/lmx) and KERNEL (default:
build/mac-haiku/library-count/k218, a copy of kernel-3 at 218 without the array-count patch).
"""
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / "build/mac-haiku/library-count"
KERNEL = Path(os.environ.get("KERNEL", OUT / "k218")).resolve()
TOOL = Path(os.environ.get("TOOL", OUT / "gen218/b/3/lmx")).resolve()
PKGS = OUT / "pkgs"
PROBES = OUT / "probes"


def run_one(run, pkg):
    probe = PROBES / (pkg + ".lm2")
    test = KERNEL / "tests" / ("probe_" + pkg + ".lm2")
    shutil.copyfile(probe, test)
    case = OUT / "results" / run / pkg
    (case / "o").mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "LMX_CASE_WAY": "short", "LMX_CASE_PACKAGES": pkg, "LMX_PACKAGES": str(PKGS)}
    prep = sp.run(["sh", "tools/lmx_dev/prepare_case.sh", str(KERNEL), str(case / "s"), str(test), "Probe\\run"],
                  cwd=ROOT, env=env, stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=900)
    if prep.returncode:
        tail = prep.stdout.decode(errors="replace")[-200:].replace("\n", " ")
        return pkg, f"prepare {prep.returncode}", "-", tail
    t = sp.run([str(TOOL), "../s/recipe.lm2", "../s", "../s/program.lm2", "."], cwd=case / "o",
               stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=1200)
    words = t.stdout.decode(errors="replace").replace("\n", " ").replace("\t", " ")
    return pkg, "prepared", str(t.returncode), words[:700]


def main():
    run = sys.argv[1]
    names = sys.argv[2:] or sorted(p.stem for p in PROBES.glob("*.lm2"))
    (OUT / "results" / run).mkdir(parents=True, exist_ok=True)
    rows = []
    for pkg in names:
        row = run_one(run, pkg)
        rows.append(row)
        print("\t".join(row), flush=True)
        shutil.rmtree(OUT / "results" / run / pkg, ignore_errors=True)
    (OUT / "results" / run / "results.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    translated = [r[0] for r in rows if r[2] == "0"]
    print(f"done: {len(rows)} packages, translated {len(translated)}", flush=True)


if __name__ == "__main__":
    main()
