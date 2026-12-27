#!/usr/bin/env python3
# ret_test.py (mac-haiku, 27 December 2026): is the 11 of the minimal program a true refusal? The minimal FxProfileRange_range
# (min/FxProfileRange_range.lm2) declares FxSeqAllocate with no `return:`; the library declares `count :int` and `return: @`
# (sequences_core.lmx:33-35). The silent 14 did not depend on those lines, so ddmin dropped them. Three texts, one tool:
#   R0 the minimal text as it is (control), R1 with `return: @` after arrayType, R2 with `count :int` and `return: @` (the library's lines).
#   python3 -B ret_test.py TOOL     (writes build/mac-haiku/ret/<name>.out and hunt14/ret-tests/<name>.lm2; the minimal file is only read)
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
OUT = ROOT / "build/mac-haiku/ret"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

BASE = (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
ANCHOR = "    arrayType :lmx\n"
assert BASE.count(ANCHOR) == 1, "the anchor must occur once in the minimal text"
VARIANTS = {
    "R0_minimal": BASE,
    "R1_return": BASE.replace(ANCHOR, ANCHOR + "    return: @\n"),
    "R2_count_return": BASE.replace(ANCHOR, ANCHOR + "    count :int\n    return: @\n"),
}


def run(tool, text, name):
    with tempfile.TemporaryDirectory(prefix="lmx-ret-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
        (root / "case.lm2").write_text(text, encoding="utf-8")
        with open(OUT / f"{name}.out", "w", encoding="utf-8") as f:
            code = subprocess.run(
                [str(tool), str(root / "recipe.lm2"), str(root), str(root / "case.lm2"), str(root / "product")],
                cwd=root, stdout=f, stderr=subprocess.STDOUT, timeout=900,
            ).returncode
    return code


def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    (HERE / "ret-tests").mkdir(exist_ok=True)
    for name, text in VARIANTS.items():
        (HERE / "ret-tests" / f"{name}.lm2").write_text(text, encoding="utf-8")
        code = run(tool, text, name)
        lines = (OUT / f"{name}.out").read_text(encoding="utf-8", errors="replace").splitlines()
        print(f"{name}: exit {code}; {len(lines)} lines", flush=True)
        for x in lines[:12]:
            print("  " + x[:170], flush=True)


if __name__ == "__main__":
    main()
