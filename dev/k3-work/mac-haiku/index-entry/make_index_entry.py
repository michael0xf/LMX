#!/usr/bin/env python3
# make_index_entry.py (mac-haiku, 26 December 2026; fixed after mac-opus's answers the same day): the programs and the acceptance rows of
# the index forms p[i] and of the comparisons on p[i]@, each on both roads. <name>_tr.lm2 is the program as it is (the translator);
# <name>_in.lm2 is the same program with a module of own_expected that the interpreter runs (gives: the value; refuses: no value returned).
# The translator's expected code is in the rows: the value, 134 for an abort, 15 for a form not written yet, `?` where no code is fixed.
import pathlib

root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
I = root / "dev/k3-work/mac-haiku/index-entry"
PROG, TESTS = I / "programs", I / "tests"
PROG.mkdir(parents=True, exist_ok=True)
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

PROGRAMS = {
"idx1_untyped": dict(what="1: p :@ on one Structure; p[1]@ is the value of record b", kind="value", value=20, tr="20",
    question="answered by mac-opus: 20", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[1]@
"""),
"idx1_typed": dict(what="1: p :@Body on the same Structure: the same answer as p :@", kind="value", value=20, tr="20",
    question="answered by mac-opus: 20", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@Body @Body
        return: p[1]@
"""),
"idx2_type": dict(what="2: type(p[i]@) on int, nested and array fields, in while: i < length(p)", kind="value", value=4, tr="4",
    question="answered by mac-opus: 4 (type(p[i]@) asks the record itself, :2210)", body=r"""Body:
    a :int 10
    inner:
        k :int 5
    arr :[]int [6 7]
    d :double 2.5
Probe:
    return: int
    run:
        p :@ @Body
        i :int 0
        while: i < length(p)
            t :lmx type(p[i]@)
            i := i + 1
        return: i
"""),
"idx3a_length": dict(what="3: index equal to length(p) (abort at translation, refusal at run time)", kind="refusal", tr="134",
    question="answered by mac-opus: abort 134, 'an index beyond the length of the Structure that the pointer holds'; interpreter refuses", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[length(p)]@
"""),
"idx3b_negative": dict(what="3: negative index (abort at translation, refusal at run time)", kind="refusal", tr="134",
    question="answered by mac-opus: abort 134, the same words; interpreter refuses", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[0 - 1]@
"""),
"idx4_null": dict(what="4: p equal to 0 (abort at translation, refusal at run time)", kind="refusal", tr="134",
    question="answered by mac-opus: abort 134, 'a dereference of a null pointer'; the interpreter gives the same words", body=r"""Body:
    a :int 10
Probe:
    return: int
    run:
        p :@ @Body
        p := 0
        return: p[0]@
"""),
"idx5_comment": dict(what="5: a Structure with a comment cell; length(@Body) counts the comment", kind="value", value=3, tr="3",
    question="answered by mac-opus: the comment cell counts, 3; the form is length(@Body), not the bare name", body=r"""Body:
    a :int 10
    # the comment cell between the two fields
    b :int 20
Probe:
    return: int
    run:
        return: length(@Body)
"""),
"idx6a_int": dict(what="6: x :int p[i]@ with an int field into an int place", kind="value", value=10, tr="10",
    question="", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[0]@
        return: x
"""),
"idx6b_short": dict(what="6: x :int p[i]@ with a short field into an int place", kind="value", value=3, tr="3",
    question="answered by mac-opus: short into int is admitted by the conversion table, 3", body=r"""Body:
    a :int 10
    s :short 3
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[1]@
        return: x
"""),
"idx6c_double": dict(what="6: x :int p[i]@ with a double field into an int place (refused)", kind="refusal", tr="134",
    question="answered by mac-opus: abort 134 with the route words and the type names; depends on numbers2 from mac-numbers", body=r"""Body:
    a :int 10
    d :double 2.5
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[1]@
        return: x
"""),
"idx7_assign": dict(what="7: p[0] := @(Other\\c) changes the record; the next read takes the new one", kind="value", value=9, tr="9",
    question="answered by mac-opus: fixed to @(Other\\c), expected 9", body=r"""Body:
    a :int 1
    b :int 2
Other:
    c :int 9
Probe:
    return: int
    run:
        p :@ @Body
        p[0] := @(Other\c)
        return: p[0]@
"""),
"idx7_refuse": dict(what="7: p[0] := @Other with Other a Structure: refused by right", kind="refusal", tr="?",
    question="answered by mac-opus: refused by right; the code is open: 11 or 134?", body=r"""Body:
    a :int 1
    b :int 2
Other:
    c :int 9
Probe:
    return: int
    run:
        p :@ @Body
        p[0] := @Other
        return: p[0]@
"""),
"idx8_scalar": dict(what="8: b[1]\\n for b :@Body where record 1 is an int: refused at translation", kind="refusal", tr="15",
    question="answered by mac-opus: refused:15 now, the words are not written yet (the path form past the record)", body=r"""Body:
    x :int 5
    y :int 6
Probe:
    return: int
    run:
        b :@Body @Body
        return: b[1]\n
"""),
"cmp_gt": dict(what="new: p[0]@ > 5 on both roads", kind="value", value=1, tr="1",
    question="new (mac-opus): the comparison on an int field", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: (cast: (int) (p[0]@ > 5))
"""),
"cmp_add": dict(what="new: m + p[0]@ with m :long", kind="value", value=13, tr="13",
    question="new (mac-opus): int into long in + admitted by the conversion table?", body=r"""Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        m :long 3
        return: (cast: (int) (m + p[0]@))
"""),
"cmp_if": dict(what="new: if: 7 = p[0]@ on both roads", kind="value", value=1, tr="1",
    question="new (mac-opus): the equality in if:", body=r"""Body:
    a :int 7
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        if: 7 = p[0]@
            return: 1
        return: 0
"""),
}

rows = ["case\ttest file\tentry\texpected exit\tnote\tquestion"]
for k, (name, spec) in enumerate(PROGRAMS.items(), start=1):
    what, kind, body = spec["what"], spec["kind"], spec["body"]
    (PROG / f"{name}.lm2").write_text(f"# index entry, {what} (mac-haiku, 26 December 2026)\n" + body, encoding="utf-8")
    (TESTS / f"{name}_tr.lm2").write_text(f"# index entry, {what}\n" + body, encoding="utf-8")
    mod = f"IdxRow{k}In"
    if kind == "refusal":
        check = f'        if: {mod}\\own_expected\\refuses("Probe" "run" 0ULL) = 0\n            return: 101\n        return: 0\n'
        in_note = "interpreter road: refuses (the book's refusal; no value returned)"
    else:
        check = f'        if: {mod}\\own_expected\\gives("Probe" "run" {spec["value"]}ULL) = 0\n            return: 101\n        return: 0\n'
        in_note = f"interpreter road: gives the expected value {spec['value']}"
    module = f"{mod}:\n    import: @layout\n" + own + "    return: int\n    check:\n" + check + f"end: {mod}\n"
    (TESTS / f"{name}_in.lm2").write_text(INCLUDES + body.rstrip("\n") + "\n" + module, encoding="utf-8")
    rows.append("\t".join([f"{name}_tr", f"{name}_tr.lm2", "Probe\\run", spec["tr"], f"translator road: {what}", spec["question"]]))
    rows.append("\t".join([f"{name}_in", f"{name}_in.lm2", f"{mod}\\check", "0", in_note, spec["question"]]))
(I / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("programs:", len(PROGRAMS), "| rows:", len(rows) - 1)
