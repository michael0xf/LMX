#!/usr/bin/env python3
# make_acceptance_f5.py (mac-haiku, 26 December 2026): the acceptance rows of the operator-sign form (F5, "an operation of this sign is not
# interpreted yet") over a705e6c4e, in the form of tools/lmx_dev/acceptance_cases.tsv. Each book program with a numeric expectation in
# forms-224.tsv gives two rows: pN_tr (the program as it is: the translator runs it and returns the expected value) and pN_in (the program with
# the own_expected module of satisfies_static_s1081_02a: gives(expected) on the interpreter road). The rows the form does not yet write are red.
import csv, pathlib, re
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
F = root / "dev/k3-work/mac-haiku/forms224/f5"
B = root / "dev/k3-work/astra-web/books"
TESTS = F / "tests"
TESTS.mkdir(parents=True, exist_ok=True)
forms = (root / "dev/k3-work/mac-haiku/results/forms-224.tsv").read_text(encoding="utf-8").splitlines()
exp = {}
for l in forms[1:]:
    f = l.split("\t")
    if f[0] == "F5":
        exp.setdefault(f[2].replace(".lm2", ""), f[3])
PROGS = ["s0115/02b", "s2402/02a", "s2402/02b", "s0710/01a", "s1140/04a", "s1140/05a", "s1140/05b"]
sample = (root / "lmx-dev/kernel-3/tests/satisfies_static_s1081_02a.lm2").read_text(encoding="utf-8")
block = sample[sample.index("    own_expected:\n"):sample.index("    return: int\n    run:\n")]
own = "\n".join(block.splitlines()) + "\n"
INCLUDES = 'include: "<stdio.h>"\ninclude: "<stdlib.h>"\ninclude: "<string.h>"\n'
rows = ["case\ttest file\tentry\texpected exit\tnote"]
for k, p in enumerate(PROGS, start=1):
    e = exp[p]
    assert e.isdigit(), (p, e)
    book, letter = p.split("/")
    case = f"f5_{book.replace('s', 's', 1)}_{letter}".replace("/", "_")
    text = (B / f"{p}.lm2").read_text(encoding="utf-8")
    assert "\nProbe:\n" in text or text.startswith("Probe:"), p
    (TESTS / f"{case}_tr.lm2").write_text(f"# form F5 row: the book program {p} as it is (dev/k3-work/astra-web/books/{p}.lm2).\n" + text, encoding="utf-8")
    mod = f"F5Row{k}In"
    module = (f"{mod}:\n    import: @layout\n" + own + "    return: int\n    check:\n"
              f'        if: {mod}\\own_expected\\gives("Probe" "run" {e}ULL) = 0\n            return: 101\n        return: 0\n'
              f"end: {mod}\n")
    (TESTS / f"{case}_in.lm2").write_text(INCLUDES + text.rstrip("\n") + "\n" + module, encoding="utf-8")
    rows.append("\t".join([f"{case}_tr", f"{case}_tr.lm2", "Probe\\run", e,
                           f"translator road of {p}: the book's value {e} (forms-224.tsv); red while the form is not written"]))
    rows.append("\t".join([f"{case}_in", f"{case}_in.lm2", f"{mod}\\check", "0",
                           f"interpreter road of {p}: gives the book's value {e}; red while the form is not interpreted"]))
(F / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("tests:", len(list(TESTS.glob("f5_*.lm2"))), "| rows:", len(rows) - 1)
