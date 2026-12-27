#!/usr/bin/env python3
# variants_fprange.py (mac-haiku, 26 December 2026): the minimal program of FxProfileRange\range (min/FxProfileRange_range.lm2) with one
# construct changed at a time. Which change moves the code 14 is the first clue to the kernel place (opus's hunt). Each variant is translated
# alone over clean a705e6c4e with the judge of minimize_fn14.py. Output: variants-FxProfileRange.tsv here.
import pathlib, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
TOOL = ROOT / "build/mac-haiku/a705c-gen/b/3/lmx"
LOGS = ROOT / "build/mac-haiku/hunt14"
sys.path.insert(0, str(HERE))
import minimize_fn14 as m  # noqa: E402  (its judge: the tool's answer for one text)

base = (HERE / "min/FxProfileRange_range.lm2").read_text(encoding="utf-8")
CHANGES = [
    ("A base, as minimized", None, None),
    ("B the cast to a type word", "(arrayType: [])", "(int: [])"),
    ("C the make call with literals", "FxSeqAllocate\\make(profile\\arrayType 0)", "FxSeqAllocate\\make(0 0)"),
    ("D no info of the Array", ", info := FxSeqInfo\\get(out)", ""),
    ("E no throws of make", "        throws: FxKernelFailure FxTypeToken SequenceSize\n", ""),
    ("F no copy in the throws of range", "copy(@(FxThrows\\traversal)) ", ""),
]

if __name__ == "__main__":
    LOGS.mkdir(parents=True, exist_ok=True)
    summary = ["variant\tcode\tfirst line of the tool"]
    with open(LOGS / "variants-FxProfileRange.log", "w", encoding="utf-8") as log:
        for label, old, new in CHANGES:
            text = base
            if old is not None:
                count = text.count(old)
                assert count == 1, f"{label}: {count} matches"
                text = text.replace(old, new)
            ok, code, first = m.judge(text, TOOL, log, "variants")
            summary.append("\t".join([label, code, first[:150]]))
            print(f"{label}: code {code}: {first[:90]}", flush=True)
    (HERE / "variants-FxProfileRange.tsv").write_text("\n".join(summary) + "\n", encoding="utf-8")
