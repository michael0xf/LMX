#!/usr/bin/env python3
# empty_rows.py (mac-haiku, 27 December 2026): the rows of the mend for 227 (opus's letter: X5, X8, the real join, and a control with " "),
# each run with the tool that the mended kernel gave (the TOOL argument: a product of generations_mac.py). Rows:
#   X5_separator_default   P1-X5: the callee @[]char, the caller's default "" (refused by block_form before the mend)
#   X8_two_inputs          P1-X8: the same with the callee's two inputs (refused before the mend)
#   P1B_real_join          P1B_join: the real join's shape with the declared model (refused before the mend)
#   Z_space_control        P1B_join with the default " " (passed before the mend; must still pass)
#   A_bare_callee          A_bare_callee: the callee's bare @ (15 from walk before the mend; must not change)
# Each row keeps its folder under build/mac-haiku/empty-rows-227/<row>/. Rows: rows-empty-227.tsv beside this file.
#   python3 -B empty_rows.py build/mac-haiku/gen227/b/3/lmx
import pathlib
import subprocess
import sys

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = pathlib.Path(__file__).resolve().parent
ARR = ROOT / "dev/k3-work/mac-haiku/array-result225"
OUT = ROOT / "build/mac-haiku/empty-rows-227"
TOOL = (ROOT / sys.argv[1]) if len(sys.argv) == 2 else ROOT / "build/mac-haiku/gen227/b/3/lmx"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

P1B = (ARR / "P1B_join.lm2").read_text(encoding="utf-8")
EMPTY = '    separator :[]char ""\n'
assert P1B.count(EMPTY) == 1
ROWS = {
    "X5_separator_default": (ARR / "P1-X5_separator_default.lm2").read_text(encoding="utf-8"),
    "X8_two_inputs": (ARR / "P1-X8_two_inputs.lm2").read_text(encoding="utf-8"),
    "P1B_real_join": P1B,
    "Z_space_control": P1B.replace(EMPTY, '    separator :[]char " "\n'),
    "A_bare_callee": (ARR / "A_bare_callee.lm2").read_text(encoding="utf-8"),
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
    rows = ["row\texit\twords\tproduct files"]
    for name, text in ROWS.items():
        code = run_kept(name, text)
        lines = (OUT / name / "tool.out").read_text(encoding="utf-8", errors="replace").splitlines()
        words = " | ".join(line for line in lines if line and not line.startswith("tool:"))[:220] or "-"
        files = " ".join(sorted(p.name for p in (OUT / name / "product").iterdir())) or "-"
        rows.append(f"{name}\t{code}\t{words}\t{files}")
        print(f"{name}: exit {code}; words: {words}; product: {files}", flush=True)
    (HERE / "rows-empty-227.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
