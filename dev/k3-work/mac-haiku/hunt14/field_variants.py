#!/usr/bin/env python3
# field_variants.py (mac-haiku, 26 December 2026): the 14-line minimal program of FxProfileRange\range with the group FxRangeProfile, which the
# minimizer left empty, given the field that the library declares: `arrayType :@` (sequence_profiles.lmx:5, an untyped pointer) or `arrayType :lmx`
# (the field of FxSeqAllocate, for comparison). The field's type decides whether the 14 stays. Each variant is translated alone over clean a705e6c4e.
#   python3 -B field_variants.py TOOL
import pathlib, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
TOOL = pathlib.Path(sys.argv[1]).resolve()
LOGS = ROOT / "build/mac-haiku/hunt14"
sys.path.insert(0, str(HERE))
import minimize_fn14 as m  # noqa: E402  (the judge: the tool's answer for one text)

base = (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
OLD = "FxRangeProfile:\nFxProfileRange:"
assert base.count(OLD) == 1, "the empty group is not where expected"
VARIANTS = [
    ("W0 as minimized (empty FxRangeProfile)", None),
    ("W1 FxRangeProfile with arrayType :@ (the library's)", "FxRangeProfile:\n    arrayType :@\nFxProfileRange:"),
    ("W2 FxRangeProfile with arrayType :lmx", "FxRangeProfile:\n    arrayType :lmx\nFxProfileRange:"),
]

if __name__ == "__main__":
    LOGS.mkdir(parents=True, exist_ok=True)
    rows = ["variant\tcode\tfirst line of the tool"]
    with open(LOGS / "field-variants.log", "w", encoding="utf-8") as log:
        for label, new in VARIANTS:
            text = base if new is None else base.replace(OLD, new)
            ok, code, first = m.judge(text, TOOL, log, "field")
            rows.append("\t".join([label, code, first[:150]]))
            print(f"{label}: code {code}: {first[:100]}", flush=True)
    (HERE / "field-variants.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
