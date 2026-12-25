#!/usr/bin/env python3
"""Count how often the array refusal's sentence is written in the translator's output for own rows, to see whether one refusal
is recorded twice (opus: no duplicates when the same declaration is walked by both passes).

Usage (from the repository root):
    TOOL=build/mac-haiku/array-count/gen218/b/3/lmx KERNEL=build/mac-haiku/array-count/k218 OUT=build/mac-haiku/array-count/dup218 \
        python3 -B dev/k3-work/mac-haiku/array-count/dup_check.py ROW [ROW ...]

Each row is prepared the way neighbours.py prepares it (the short way), its test file is copied into KERNEL/tests, the tool is run
on it, and the whole output is saved to OUT/ROW.out. The line printed per row: the exit code, how many times the sentence occurs,
and on how many lines.
"""
import os
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path.cwd()
TOOL = Path(os.environ["TOOL"]).resolve()
KERNEL = Path(os.environ["KERNEL"]).resolve()
OUT = Path(os.environ["OUT"]).resolve()
OWN = ROOT / "dev/k3-work/mac-haiku/array-count"
SENTENCE = "the Array does not take that shape: its written extents and the source's differ"


def own_row(name):
    for line in (OWN / "ACCEPTANCE-ROWS.tsv").read_text(encoding="utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) >= 4 and parts[0] == name:
            return parts
    raise SystemExit(f"no own row {name}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:]:
        parts = own_row(name)
        src = OWN / parts[1]
        test = KERNEL / "tests" / src.name
        shutil.copy(src, test)
        case = OUT / name
        shutil.rmtree(case, ignore_errors=True)
        (case / "o").mkdir(parents=True)
        prep = sp.run(["sh", "tools/lmx_dev/prepare_case.sh", str(KERNEL), str(case / "s"), str(test), parts[2]],
                      cwd=ROOT, env={**os.environ, "LMX_CASE_WAY": "short"}, stdout=sp.PIPE, stderr=sp.STDOUT, timeout=900)
        if prep.returncode:
            print(f"{name}\tnot prepared ({prep.returncode})", flush=True)
            continue
        t = sp.run([str(TOOL), "../s/recipe.lm2", "../s", "../s/program.lm2", "."], cwd=case / "o",
                   stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=1200)
        text = t.stdout.decode(errors="replace")
        (OUT / (name + ".out")).write_text(text, encoding="utf-8")
        lines = [line for line in text.splitlines() if SENTENCE in line]
        print(f"{name}\texit {t.returncode}\tsentence {text.count(SENTENCE)} time(s) on {len(lines)} line(s)", flush=True)


if __name__ == "__main__":
    main()
