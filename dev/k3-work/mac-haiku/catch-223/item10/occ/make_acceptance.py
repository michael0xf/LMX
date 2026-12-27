#!/usr/bin/env python3
# make_acceptance.py (mac-haiku, 26 December 2026): the acceptance rows of item 10 part 1, p1-p11, over both roads, in the form of
# tools/lmx_dev/acceptance_cases.tsv. pN_tr is the program as it is: the translator road (exit 0 where the program runs; the translator's
# refusal code 11 where the rule refuses it). pN_in is the program with an own_expected module of the sample satisfies_static_s1081_02a:
# the interpreter road gives(expected) where the row runs, and refuses (no value returned) where the row must refuse; the refusal words are
# printed by the module, so they are in the log.
import pathlib
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
C = root / "dev/k3-work/mac-haiku/catch-223/item10"
OUT = C / "occ"
TESTS = OUT / "tests"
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
P = [
    ("p1_pairs", 0, "gives", 0, "runs: the step returns 2015, Probe returns 0"),
    ("p2_const_assign", 11, "refuses", None, "const binding written by its bare name: refused by the const rule"),
    ("p3_const_incr", 11, "refuses", None, "const binding incremented by its bare name: refused by the const rule"),
    ("p4_const_pair_incr", 11, "refuses", None, "composite occurrence under const, ++: refused by the const rule"),
    ("p5_const_pair_decr", 11, "refuses", None, "composite occurrence under const, --: refused by the const rule"),
    ("p6_const_pair_plus", 11, "refuses", None, "composite occurrence under const, +=: refused by the const rule"),
    ("p7_explicit_incr", 0, "gives", 0, "explicit path through const (LMX_semantics :2453): runs, Probe returns 0"),
    ("p8_explicit_assign", 0, "gives", 0, "explicit path through const (LMX_semantics :2453): runs, Probe returns 0"),
    ("p9_expr_composite", 11, "refuses", None, "composite assignment inside an expression under const: refused by the const rule"),
    ("p10_expr_bare", 11, "refuses", None, "bare name written inside an expression under const: refused by the const rule"),
    ("p11_double_paren", 11, "refuses", None, "composite under two wrappers under const: the translator refuses by the const rule; the interpreter has no such form yet (placeholder, no words required)"),
]
rows = ["case\ttest file\tentry\texpected exit\tnote"]
for k, (name, tr_exit, kind, val, what) in enumerate(P, start=1):
    text = (C / "rows224" / f"item10_{name}.lm2").read_text(encoding="utf-8")
    tr_file = f"item10_p{k}_tr.lm2"
    (TESTS / tr_file).write_text(text, encoding="utf-8")
    mod = f"C10P{k}In"
    if kind == "gives":
        check = f'        if: {mod}\\own_expected\\gives("Probe" "run" {val}ULL) = 0\n            return: 101\n        return: 0\n'
    else:
        check = f'        if: {mod}\\own_expected\\refuses("Probe" "run" 0ULL) = 0\n            return: 101\n        return: 0\n'
    module = f"{mod}:\n    import: @layout\n" + own + "    return: int\n    check:\n" + check + f"end: {mod}\n"
    in_file = f"item10_p{k}_in.lm2"
    (TESTS / in_file).write_text(INCLUDES + text.rstrip("\n") + "\n" + module, encoding="utf-8")
    rows.append("\t".join([f"item10_p{k}_tr", tr_file, "Probe\\run", str(tr_exit),
                           f"translator road of {name}: {what}"]))
    rows.append("\t".join([f"item10_p{k}_in", in_file, f"{mod}\\check", "0",
                           f"interpreter road of {name}: " + (f"gives the expected value {val}" if kind == "gives" else "returns no value (refused); the words are printed by the module")]))
(OUT / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("tests:", len(list(TESTS.glob("item10_p*.lm2"))), "| rows:", len(rows) - 1)
