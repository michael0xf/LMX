#!/usr/bin/env python3
# lldb_chain.py (mac-haiku, 26 December 2026; opus's way by the debugger): the tool of kernel 224 (its C, its text and its build file from
# join224-full) built with clang -O0 -g beside its text; a breakpoint on the C function of Walk\state_places_memory\note; the backtrace of the
# first hit for the shortest program (min/FxProfileRange_range.lm2) and for two of the eight paths (FxStdJoin\join, FxSeqConcat\concat), each as
# kernel_status makes its closure and probe. Read from below: the first frame that hands container 0 is the fault.
#   python3 -B lldb_chain.py
import pathlib, shlex, shutil, subprocess as sp, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
SRC = ROOT / "build/mac-haiku/join224-full/base-gen/b/3"
TOOLDIR = ROOT / "build/mac-haiku/lldb224"
CASES = ROOT / "build/mac-haiku/lldb-case"
NOTE = "l_Walk_state_places_memory_note_3a2946901e1c2d88"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

def target_flags(build_file):
    out = sp.check_output(["sh", "-ec", '. tools/lmx_dev/target_row.sh; lmx_target "$1" ""; printf "%s\\n%s\\n" "$CFLAGS" "$LIBS"',
                           "sh", str(build_file)], cwd=ROOT, text=True)
    flags, libs = out.splitlines()[:2]
    return shlex.split(flags), shlex.split(libs)

def build_tool():
    if TOOLDIR.exists():
        shutil.rmtree(TOOLDIR)
    TOOLDIR.mkdir(parents=True)
    for name in ("lmx.c", "lmx.lmx", "lmx.build"):
        shutil.copy(SRC / name, TOOLDIR / name)
    flags, libs = target_flags(TOOLDIR / "lmx.build")
    flags = [f for f in flags if not f.startswith("-O")]
    with open(TOOLDIR / "compile-g.out", "w") as o:
        code = sp.run(["clang", "-O0", "-g", *flags, "-o", str(TOOLDIR / "lmx"), str(TOOLDIR / "lmx.c"), *libs],
                      cwd=TOOLDIR, stdout=o, stderr=sp.STDOUT).returncode
    print(f"debug build exit {code}", flush=True)
    return code

def closure_names(groups, deps, root):
    needed, pending = set(), [root]
    while pending:
        g = pending.pop()
        if g not in needed:
            needed.add(g)
            pending.extend(deps[g] - needed)
    return [g for g in groups if g in needed]

def case_texts():
    groups, deps = ks.declarations()
    texts = {"shortest_FxProfileRange_range": (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")}
    for path in (r"FxStdJoin\join", r"FxSeqConcat\concat"):
        names = closure_names(groups, deps, path.split("\\", 1)[0])
        probe = ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY
        texts[path.replace("\\", "_")] = "\n".join(groups[g] for g in names) + "\n" + probe
    return texts

def run_case(name, text):
    d = CASES / name
    if d.exists():
        shutil.rmtree(d)
    (d / "examples").mkdir(parents=True)
    (d / "product").mkdir()
    (d / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    (d / "case.lm2").write_text(text, encoding="utf-8")
    cmd = ["lldb", "-b", "-o", f"breakpoint set -n {NOTE}",
           "-o", f"run {d / 'recipe.lm2'} {d} {d / 'case.lm2'} {d / 'product'}",
           "-o", "bt 40", "-o", "quit", str(TOOLDIR / "lmx")]
    r = sp.run(cmd, cwd=d, capture_output=True, text=True, timeout=900)
    out = r.stdout + r.stderr
    (d / "lldb.txt").write_text(out, encoding="utf-8")
    frames = [x for x in out.splitlines() if x.startswith("frame #") or x.startswith("* thread")]
    (d / "bt.txt").write_text("\n".join(frames) + "\n", encoding="utf-8")
    print(f"== {name}: {len(frames)} frame lines; first frames:", flush=True)
    for x in frames[:14]:
        print("   " + x[:170], flush=True)

def main():
    if build_tool() != 0:
        raise SystemExit("the debug build did not end: see build/mac-haiku/lldb224/compile-g.out")
    for name, text in case_texts().items():
        run_case(name, text)

if __name__ == "__main__":
    main()
