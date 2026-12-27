#!/usr/bin/env python3
# input_step_variants.py (mac-haiku, 26 December 2026): the minimal FxProfileRange program with the name `arrayType` changed in one place at a time:
# the input (the field of FxSeqAllocate and its use in the cast), the step after `profile`, or both. The instrumented tool (a705f: it prints
# `SITE 7595 container N wanted NAME` at the no-memory note) says which name the walk looks for in each variant (opus: the input or the step?).
#   python3 -B input_step_variants.py INSTRUMENTED_TOOL
import pathlib, re, subprocess, sys, tempfile
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
OUT = ROOT / "build/mac-haiku/input-step"
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402

base = (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
INPUT_OLD = ("    arrayType :lmx\n", "    kind :lmx\n")
CAST_OLD = ("(arrayType: [])", "(kind: [])")
STEP_OLD = ("profile\\arrayType 0", "profile\\kind 0")
def replaced(pairs):
    text = base
    for old, new in pairs:
        assert text.count(old) == 1, f"{old!r} occurs {text.count(old)} times"
        text = text.replace(old, new)
    return text
VARIANTS = [
    ("B0 as minimized", base),
    ("I1 the input renamed to kind (field and cast)", replaced([INPUT_OLD, CAST_OLD])),
    ("S1 only the step after profile renamed to kind", replaced([STEP_OLD])),
    ("A1 both renamed", replaced([INPUT_OLD, CAST_OLD, STEP_OLD])),
]

def run(tool, text, label):
    with tempfile.TemporaryDirectory(prefix="lmx-input-step-") as tmp:
        root = pathlib.Path(tmp)
        (root / "examples").mkdir()
        (root / "product").mkdir()
        recipe = root / "recipe.lm2"
        recipe.write_text(ks.RECIPE, encoding="utf-8")
        program = root / "case.lm2"
        program.write_text(text, encoding="utf-8")
        with open(OUT / f"{label}.out", "w", encoding="utf-8") as f:
            code = subprocess.run([str(tool), str(recipe), str(root), str(program), str(root / "product")], cwd=root,
                                  stdout=f, stderr=subprocess.STDOUT, timeout=900).returncode
    lines = (OUT / f"{label}.out").read_text(encoding="utf-8", errors="replace").splitlines()
    wanted = sorted(set(re.findall(r"SITE 7595 container (\d+) wanted (\S+)", "\n".join(lines))))
    words = [x for x in lines if not x.startswith("SITE ") and x.strip()][-2:]
    return code, wanted, " / ".join(words)[:170]

def main():
    tool = pathlib.Path(sys.argv[1]).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ["variant\texit\tnote: container and name looked for\tthe tool's last words"]
    for label, text in VARIANTS:
        key = label.split()[0]
        code, wanted, words = run(tool, text, key)
        (HERE / "input-step-variants").mkdir(exist_ok=True)
        (HERE / "input-step-variants" / f"{key}.lm2").write_text(text, encoding="utf-8")
        rows.append("\t".join([label, str(code), "; ".join(f"{c} {n}" for c, n in wanted) or "none", words]))
        print(f"{label}: exit {code}; wanted {wanted}; {words[:90]}", flush=True)
    (HERE / "input-step-variants.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
