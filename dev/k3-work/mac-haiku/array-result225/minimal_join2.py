#!/usr/bin/env python3
# minimal_join2.py (mac-haiku, 27 December 2026): the programs that reach the caller's join from the root (the probe takes its address), built
# from P1-X5 (the refusing program), one change each, on the PLAIN 225 tool. The shortest six of the previous run had no reachable method, so
# they were not translated as far as the emitter; these keep the probe. Variants:
#   Y3_no_call        the caller's join does not call the callee: `return: parts`  (is the call needed for the refusal?)
#   Y5_bare_callee    the callee's model is the bare `return: @`                   (the control that passed in the bare-@ rows)
#   Y7_space_control  the empty default becomes `" "`                              (the control asked by opus)
# Each keeps its folder under build/mac-haiku/minimal-join2-225/<variant>/. Rows: rows-minimal-join2.tsv beside this file.
import pathlib
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/minimal-join2-225"
TOOL = ROOT / "build/mac-haiku/tool225/lmx"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

X5 = (HERE / "P1-X5_separator_default.lm2").read_text(encoding="utf-8")
CALL = "        return: (FxStdJoinLike\\join(parts))@\n"
CALLEE_MODEL = "    return: @[]char\n"
EMPTY = '    separator :[]char ""\n'
for piece in (CALL, CALLEE_MODEL, EMPTY):
    assert X5.count(piece) == 1, (piece, X5.count(piece))
VARIANTS = {
    "Y3_no_call": X5.replace(CALL, "        return: parts\n"),
    "Y5_bare_callee": X5.replace(CALLEE_MODEL, "    return: @\n"),
    "Y7_space_control": X5.replace(EMPTY, '    separator :[]char " "\n'),
}


def run_kept(name, text):
    root = OUT / name
    (root / "examples").mkdir(parents=True, exist_ok=True)
    (root / "product").mkdir(parents=True, exist_ok=True)
    (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    (root / "case.lm2").write_text(text, encoding="utf-8")
    with open(root / "tool.out", "w", encoding="utf-8") as f:
        code = subprocess.run([str(TOOL), str(root / "recipe.lm2"), str(root), str(root / "case.lm2"), str(root / "product")],
                              cwd=str(root), stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode
    return code


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["variant\texit\twords\tproduct files"]
    for name, text in VARIANTS.items():
        (HERE / f"P1-{name}.lm2").write_text(text, encoding="utf-8")
        code = run_kept(name, text)
        lines = (OUT / name / "tool.out").read_text(encoding="utf-8", errors="replace").splitlines()
        words = " | ".join(line for line in lines if line and not line.startswith("tool:"))[:220] or "-"
        files = " ".join(sorted(p.name for p in (OUT / name / "product").iterdir())) or "-"
        rows.append(f"{name}\t{code}\t{words}\t{files}")
        print(f"{name}: exit {code}; words: {words}; product: {files}", flush=True)
    (HERE / "rows-minimal-join2.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
