#!/usr/bin/env python3
"""The generations of a kernel-3 folder on Mac: tools/lmx_dev/generations_wsl.sh, with clang for the pinned TinyCC.

Usage (from the repository root):
    python3 -B dev/k3-work/mac-haiku/array-count/generations_mac.py TOOL KERNEL_ROOT OUT

TOOL         a binary of the kernel that stands, with its text TOOL.lmx beside it (generation 1; build/mac-haiku/tool217/lmx here)
KERNEL_ROOT  the kernel-3 folder: recipe.lm2, tool-program.lm2, kernel/ (the patched copy in build/mac-haiku/array-count/k)
OUT          the folder of the run: a/1 (generation 1 and product 1), a/2 (product 1 built), b/3 (product 2), b/4 (product 3)

The verdict is the fixed point: products 2 and 3 compared byte for byte (C and text). Where they differ in line 2 alone (the writer's mark), one generation
more is made, as the WSL script does. Exit 0 when the fixed point holds, 1 when it does not, 2 when a step did not end as it should.
"""
import os
import shlex
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path.cwd()
CC = os.environ.get("CC", "clang")
VERDICT = []


def say(line):
    print(line, flush=True)
    VERDICT.append(line)


def refuse(line):
    say("REFUSED: " + line)
    (OUT / "verdict.txt").write_text("\n".join(VERDICT) + "\n", encoding="utf-8")
    sys.exit(2)


def target_flags(build_file):
    out = sp.check_output(
        ["sh", "-ec", '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"',
         "sh", str(build_file)], cwd=ROOT, text=True)
    flags, libs = out.splitlines()[:2]
    return shlex.split(flags), shlex.split(libs)


def translate(tool, folder, what):
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "run.out", "w") as out, open(folder / "run.err", "w") as err:
        code = sp.run([str(tool), str(KERNEL / "recipe.lm2"), str(KERNEL), str(KERNEL / "tool-program.lm2"), str(folder)],
                      cwd=folder, stdout=out, stderr=err, stdin=sp.DEVNULL).returncode
    say(f"{what}: translate exit {code}")
    if code or not (folder / "lmx.c").exists() or not (folder / "lmx.lmx").exists():
        refuse(f"{what}: no C or no text of the program")


def build(folder, binary, what):
    flags, libs = target_flags(folder / "lmx.build")
    with open(folder / "compile.out", "w") as out:
        code = sp.run([CC, *flags, "-o", str(binary), str(folder / "lmx.c"), *libs], cwd=folder,
                      stdout=out, stderr=sp.STDOUT, stdin=sp.DEVNULL).returncode
    say(f"{what}: built by {CC} exit {code}")
    if code:
        refuse(f"the C of {what} is not built")


def same(a, b):
    return (a / "lmx.c").read_bytes() == (b / "lmx.c").read_bytes() and (a / "lmx.lmx").read_bytes() == (b / "lmx.lmx").read_bytes()


def main():
    global KERNEL, OUT
    TOOL = Path(sys.argv[1]).resolve()
    KERNEL = Path(sys.argv[2]).resolve()
    OUT = Path(sys.argv[3]).resolve()
    if not (KERNEL / "recipe.lm2").exists() or not (KERNEL / "tool-program.lm2").exists():
        refuse(f"no recipe.lm2 or tool-program.lm2 under {KERNEL}")
    if not TOOL.exists() or not Path(str(TOOL) + ".lmx").exists():
        refuse(f"no tool at {TOOL} with its text {TOOL}.lmx beside it")
    shutil.rmtree(OUT, ignore_errors=True)
    a1, a2, b3, b4 = OUT / "a" / "1", OUT / "a" / "2", OUT / "b" / "3", OUT / "b" / "4"
    for folder in (a1, a2, b3, b4):
        folder.mkdir(parents=True)
    say(f"kernel={KERNEL}")
    say(f"generation1={TOOL}")
    shutil.copy(TOOL, a1 / "lmx")
    shutil.copy(str(TOOL) + ".lmx", a1 / "lmx.lmx")
    translate(a1 / "lmx", a2, "product 1, by generation 1")
    build(a2, a2 / "lmx", "product 1")
    translate(a2 / "lmx", b3, "product 2, by product 1")
    build(b3, b3 / "lmx", "product 2")
    translate(b3 / "lmx", b4, "product 3, by product 2")
    final = b4
    if not same(b3, b4):
        diff = sp.run(["diff", str(b3 / "lmx.c"), str(b4 / "lmx.c")], capture_output=True, text=True).stdout
        changed = [line for line in diff.splitlines() if line[:1] in "<>-"]
        if (same(b3, b3) and (b3 / "lmx.lmx").read_bytes() == (b4 / "lmx.lmx").read_bytes()
                and diff.splitlines()[:1] == ["2c2"] and len(changed) == 2):
            say("product 2 and product 3 differ in the mark of their writer alone (line 2): one generation more")
            build(b4, b4 / "lmx", "product 3")
            c5 = OUT / "b" / "5"
            c5.mkdir()
            translate(b4 / "lmx", c5, "product 4, by product 3")
            final = c5
            b3_final = b4
            verdict_pair = (b4, c5)
        else:
            verdict_pair = (b3, b4)
    else:
        verdict_pair = (b3, b4)
    p1 = (a2 / "lmx.c").read_bytes() == (b3 / "lmx.c").read_bytes()
    say("product 1 = product 2" if p1 else "product 1 differs from product 2: the change alters what the translator writes")
    if same(*verdict_pair):
        say("=== GENERATIONS EQUAL")
        code = 0
    else:
        say("=== GENERATIONS DIFFER")
        code = 1
    say(f"the tool for the cases: {verdict_pair[0] / 'lmx'} (product 2)")
    (OUT / "verdict.txt").write_text("\n".join(VERDICT) + "\n", encoding="utf-8")
    sys.exit(code)


if __name__ == "__main__":
    main()
