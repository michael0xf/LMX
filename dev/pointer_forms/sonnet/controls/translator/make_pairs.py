"""Controls of the author's prefix-count equalities on the module translator: pairs of L2 modules that differ only in
the spelling of one TYPE. Expected, written before any run: both translate, and their L1 text is identical.

    python -I -B dev/pointer_forms/sonnet/controls/translator/make_pairs.py

Sonnet, 1 December 2026 (Opus's check 2, after Fable). Norm: TYPE_DECLARATION_FORMS #extent-vector-prefix;
LMX_blog/2026-12-01-type-prefix-forms.md. The array heads of E2-E4 are not read by this translator's declarations yet
(pf04 switches their readers); a refusal of those is the open finding, not a changed expectation.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = {
    "E1_declare": ("@(2)int: p 0", "@@int: p 0"),
    "E1_cast": ("q := (cast: (@(2)int) x)", "q := (cast: (@@int) x)"),
    "E2_declare": ("[](2)int: a", "[][]int: a"),
    "E3_declare": ("[]([2 3])int: a", "[2][3]int: a"),
    "E4_sum": ("[]([(1 + 1) 3])int: a", "[2][3]int: a"),
    "V2_void": ("[](3): a", "[][][]: a"),
    "V3_void_sizes": ("[]([2 3]): a", "[2][3]: a"),
}

# Generality at assignment on the translator (TYPE_DECLARATION_FORMS #extent-vector-prefix; ARRAY_STORAGE
# #array-admission): the formal's requirement, the place, and whether the type pair is admitted. A static pair knows no
# length, so a one-axis open source is refused at a fixed place.
ADMIT = {
    "A1_admits": ("@[2][3]int", "@[][]int", "translates"),
    "A2_refused": ("@[][]int", "@[2][3]int", "refused"),
    "A3_admits": ("@[3]c.Lmx", "@[]c.Lmx", "translates"),
    "A4_refused": ("@[]c.Lmx", "@[3]c.Lmx", "refused"),
    "A5_admits": ("@[3]int", "@[]int", "translates"),
    "A6_refused": ("@[]int", "@[3]int", "refused"),
    "A7_admits": ("@[2][3]int", "@[]int", "translates"),
    "A8_refused": ("@[3][2]int", "@[2][3]int", "refused"),
    "V4_admits": ("@[2][3]int", "@[]", "translates"),
    "V7_refused": ("@[]", "@[]int", "refused"),
    "V10_refused": ("@[2][3]int", "@[](3)", "refused"),
}


def module(line, cast):
    body = ["fn: probe (@: x) int"]
    if cast:
        body.append("    @@int: q 0")
    body += ["    " + line, "    return: 42"]
    return "\n".join(body) + "\n"


def main():
    rows = ["pair\tfirst\tsecond\texpected"]
    for name, (first, second) in PAIRS.items():
        for side, line in (("a", first), ("b", second)):
            folder = HERE / name / side
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "probe.lm2").write_text(module(line, name == "E1_cast"), encoding="utf-8", newline="\n")
        rows.append("\t".join([name, first, second, "both translate, identical L1"]))
    (HERE / "EXPECTED.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    rows = ["module\tsource requirement\tplace\texpected"]
    for name, (source, place, expected) in ADMIT.items():
        folder = HERE / name
        folder.mkdir(parents=True, exist_ok=True)
        text = "fn: probe (%s: m) int\n    %s: p 0\n    p := m\n    return: 42\n" % (source, place)
        (folder / "probe.lm2").write_text(text, encoding="utf-8", newline="\n")
        rows.append("\t".join([name, source, place, expected]))
    (HERE / "ADMISSION.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print("pairs", len(PAIRS), "admission", len(ADMIT))


main()
