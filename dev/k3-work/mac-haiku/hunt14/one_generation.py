#!/usr/bin/env python3
# one_generation.py (mac-haiku, 26 December 2026): ONE generation only, as opus asked for a candidate tool: the tool translates the kernel root
# into OUT/lmx.c and its text OUT/lmx.lmx, and clang builds OUT/lmx with the target flags of the build file (the same steps as
# generations_mac.py, without the second and third generations and without the fixed-point check). Run from the repository root.
#   CC=... python3 -B one_generation.py TOOL KERNEL_ROOT OUT
import os, pathlib, shlex, subprocess as sp, sys
ROOT = pathlib.Path.cwd()
CC = os.environ.get("CC", "clang")

def target_flags(build_file):
    out = sp.check_output(
        ["sh", "-ec", '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"',
         "sh", str(build_file)], cwd=ROOT, text=True)
    flags, libs = out.splitlines()[:2]
    return shlex.split(flags), shlex.split(libs)

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    kernel = pathlib.Path(sys.argv[2]).resolve()
    out = pathlib.Path(sys.argv[3]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "run.out", "w") as o, open(out / "run.err", "w") as e:
        code = sp.run([str(tool), str(kernel / "recipe.lm2"), str(kernel), str(kernel / "tool-program.lm2"), str(out)],
                      cwd=out, stdout=o, stderr=e, stdin=sp.DEVNULL).returncode
    print(f"translate exit {code}", flush=True)
    if code or not (out / "lmx.c").exists() or not (out / "lmx.lmx").exists():
        raise SystemExit("no C or no text of the program: the one generation did not end")
    flags, libs = target_flags(out / "lmx.build")
    with open(out / "compile.out", "w") as o:
        code = sp.run([CC, *flags, "-o", str(out / "lmx"), str(out / "lmx.c"), *libs], cwd=out,
                      stdout=o, stderr=sp.STDOUT, stdin=sp.DEVNULL).returncode
    print(f"built by {CC} exit {code}: {out / 'lmx'}", flush=True)
    raise SystemExit(code)

if __name__ == "__main__":
    main()
