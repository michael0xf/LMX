#!/usr/bin/env python3
# make_acceptance2.py (mac-haiku, 26 December 2026): the acceptance rows of part 2 (p12a, p12b) over a705e6c4e, in the form of
# tools/lmx_dev/acceptance_cases.tsv. pN_tr is the program as it is: the translator refuses by the const rule (code 11). pN_in is the program
# with the own_expected module of the sample satisfies_static_s1081_02a: refuses (no value returned); the refusal words are printed by the
# module, and summarize_part2.py checks them in the log.
import pathlib
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
P = root / "dev/k3-work/mac-haiku/catch-223/item10/part2"
TESTS = P / "tests"
TESTS.mkdir(parents=True, exist_ok=True)
sample = (root / "lmx-dev/kernel-3/tests/satisfies_static_s1081_02a.lm2").read_text(encoding="utf-8")
block = sample[sample.index("    own_expected:\n"):sample.index("    return: int\n    run:\n")]
lines = block.splitlines()
gi = lines.index("        gives:")
ri = next(i for i, l in enumerate(lines) if l.lstrip().startswith("right :int"))
refuses = ["        refuses:"] + lines[gi + 1:ri] + [
    "            Memory\\address\\free(value)",
    "            if: flow = Interpreter\\flows\\returned",
    "                return: 0",
    "            Platform\\text\\line(\"no value: the run did not return\")",
    "            if: rule != 0",
    "                Platform\\text\\line(rule)",
    "            return: 1",
]
own = "\n".join(lines + refuses) + "\n"
INCLUDES = 'include: "<stdio.h>"\ninclude: "<stdlib.h>"\ninclude: "<string.h>"\n'
ROWS = [("p12a", "p12a_runtime_composite", "C12AIn", "(0)value := 8 under a const block of the method: the translator refuses by the const rule, naming value"),
        ("p12b", "p12b_runtime_bare", "C12BIn", "the bare value := 8 under the same const block (control): refused by the const rule, naming value")]
rows = ["case\ttest file\tentry\texpected exit\tnote"]
for tag, src_name, mod, what in ROWS:
    text = (P / f"{src_name}.lm2").read_text(encoding="utf-8")
    (TESTS / f"{tag}_tr.lm2").write_text(text, encoding="utf-8")
    module = f"{mod}:\n    import: @layout\n" + own + "    return: int\n    check:\n" + \
        f'        if: {mod}\\own_expected\\refuses("Probe" "run" 0ULL) = 0\n            return: 101\n        return: 0\n' + f"end: {mod}\n"
    (TESTS / f"{tag}_in.lm2").write_text(INCLUDES + text.rstrip("\n") + "\n" + module, encoding="utf-8")
    rows.append("\t".join([f"{tag}_tr", f"{tag}_tr.lm2", "Probe\\run", "11", f"translator road: {what}"]))
    rows.append("\t".join([f"{tag}_in", f"{tag}_in.lm2", f"{mod}\\check", "0",
                           "interpreter road: returns no value; the refusal words (const, nothing writes it by name) are printed and checked in the log"]))
(P / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("tests:", len(list(TESTS.glob("p12*.lm2"))), "| rows:", len(rows) - 1)
