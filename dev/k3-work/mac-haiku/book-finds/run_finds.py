#!/usr/bin/env python3
"""Run the neighbour programs of book-finds through the kernel-217 tool, the way astra-web/books/check.py does.

Usage, from the repository root:
    python3 -B dev/k3-work/mac-haiku/book-finds/run_finds.py [name ...]

Environment: TOOL (default build/mac-haiku/tool217/lmx; its graph lmx.lmx and its lmx.build lie beside it), CC (default clang).
Each program is written to build/mac-haiku/book-finds/<name>/ as examples/probe.lm2 with the root line Probe\\run(), and the
tool translates it (recipe with `program: examples`, no kernel components: the tool carries its own kernel).

The translator answer: `ок` when the tool writes the C; otherwise the tool's exit code and its words.
Where the C is written, it is compiled with the mac flags of its lmx.build and run; the run answer is the exit code and its words.
The results go to stdout (name, translator answer, run answer; tab-separated) and to build/mac-haiku/book-finds/results.tsv.
"""
import os
import re
import shlex
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path.cwd()
HERE = ROOT / os.environ.get("FINDS_DIR", "dev/k3-work/mac-haiku/book-finds")
OUT = ROOT / "build/mac-haiku" / os.environ.get("FINDS_OUT", "book-finds")
TOOL = (ROOT / os.environ.get("TOOL", "build/mac-haiku/tool217/lmx")).resolve()
CC = os.environ.get("CC", "clang")
RECIPE = 'recipe:\n    program: examples\n    product: "lmx.c"\n    checks:\n'
ROOT_LINE = "Probe\\run()\n"


def words(output: bytes, folder: Path) -> str:
    lines = output.decode(errors="replace").replace(str(folder) + "/", "").splitlines()
    lines = [line.strip() for line in lines if line.strip() and not line.startswith(("tool: text:", "tool: exit"))]
    return re.sub(r"\s+", " ", " ".join(lines))[:210].strip()


def flags_and_libs():
    out = sp.check_output(
        ["sh", "-ec", '. tools/lmx_dev/target_row.sh; lmx_target "$1" "${ATOMIC:-}"; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"',
         "sh", str(TOOL) + ".build"],
        text=True, cwd=ROOT)
    flags, libs = out.splitlines()[:2]
    return shlex.split(flags), shlex.split(libs)


def run_one(name, flags, libs):
    folder = OUT / name
    if folder.exists():
        shutil.rmtree(folder)
    (folder / "examples").mkdir(parents=True)
    (folder / "bin").mkdir()
    (folder / "examples/probe.lm2").write_text((HERE / f"{name}.lm2").read_text(encoding="utf-8"), encoding="utf-8")
    (folder / "program.lm2").write_text(ROOT_LINE, encoding="utf-8")
    (folder / "recipe.lm2").write_text(RECIPE, encoding="utf-8")
    t = sp.run([str(TOOL), str(folder / "recipe.lm2"), str(folder), str(folder / "program.lm2"), str(folder / "bin")],
               cwd=folder, stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=300)
    if t.returncode < 0:
        return f"переводчик сигнал {-t.returncode}", "-"
    if t.returncode:
        return f"переводчик {t.returncode} {words(t.stdout, folder)}".strip(), "-"
    c = sp.run([CC, *flags, "-o", "bin/lmx", "bin/lmx.c", *libs], cwd=folder,
               stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=600)
    if c.returncode:
        return "ок", f"сборка {c.returncode} {words(c.stdout, folder)}".strip()
    r = sp.run(["./bin/lmx"], cwd=folder, stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=65)
    if r.returncode < 0:
        return "ок", f"сигнал {-r.returncode}"
    return "ок", f"{r.returncode} {words(r.stdout, folder)}".strip()


def main():
    names = sys.argv[1:] or sorted(p.stem for p in HERE.glob("*.lm2"))
    OUT.mkdir(parents=True, exist_ok=True)
    flags, libs = flags_and_libs()
    rows = []
    for name in names:
        translator, run = run_one(name, flags, libs)
        rows.append((name, translator, run))
        print(name, translator, run, sep="\t", flush=True)
    (OUT / "results.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


if __name__ == "__main__":
    main()
