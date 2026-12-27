#!/usr/bin/env python3
# make_index_entry.py (mac-haiku, 26 December 2026): the programs and the acceptance rows of the index forms p[i] (mac-opus's eight points),
# each program on both roads: pN_tr is the program as it is (the translator), pN_in is the program with an own_expected module of the sample
# satisfies_static_s1081_02a (the interpreter: gives(expected) where a value is expected, refuses where the book gives a refusal).
# Where the book does not say the expectation, the expected exit is "?" and the column question says what to decide.
import pathlib
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
I = root / "dev/k3-work/mac-haiku/index-entry"
PROG = I / "programs"
TESTS = I / "tests"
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
"idx1_untyped": ("1: p :@ on one Structure; p[1] is the address of the second record b", 20,
  "is p[1]@ the value 20 of record b, as the reading of p[1] as the address of record 1 (LMX_semantics :2644, :2409) says? not written as an example",
  """Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[1]@
"""),
"idx1_typed": ("1: p :@Body on the same Structure: the same answer as p :@", 20,
  "same question as idx1_untyped; the typed form p :@Body @Body is taken from :2407 (ptr :@Struct @Struct), not from a verbatim example",
  """Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@Body @Body
        return: p[1]@
"""),
"idx2_type": ("2: type(p[i]@) for an int field, a nested Structure and an array field, in while: i < length(p)", 4,
  "the book states type(x) as the declared type (:2210) and does not state type(p[i]@) on these three kinds of record; the expected count 4 is the number of records",
  """Body:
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
"idx3a_length": ("3: index equal to length(p): refused at run time (abort)", None,
  "the book says an out-of-range index fails with the implicit interpreter failure (:2183-2187); the abort words and the exit code are not stated: what must the row expect?",
  """Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[length(p)]@
"""),
"idx3b_negative": ("3: negative index: refused at run time, as the length case", None,
  "the guide says a negative scalar index is invalid (guide :1223); the abort words and exit are not stated: what must the row expect?",
  """Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        return: p[0 - 1]@
"""),
"idx4_null": ("4: p equal to 0: refused with words at run time", None,
  "p := 0 sets null (:2031); the book says an impossible access through null throws (:3632) and the interpreter refuses with 'a dereference of a null pointer': which words and which exit does the row expect?",
  """Body:
    a :int 10
Probe:
    return: int
    run:
        p :@ @Body
        p := 0
        return: p[0]@
"""),
"idx5_comment": ("5: a Structure with a comment cell: the comment counts in length", 3,
  "the book says a comment counts as one cell (:2372, the author's answer of 26 December: all cells); whether S[i] numbering counts it is not stated",
  """Body:
    a :int 10
    # the comment cell between the two fields
    b :int 20
Probe:
    return: int
    run:
        return: length(Body)
"""),
"idx6a_int": ("6: x :int p[i]@ with an int field into an int place", 10,
  "the int field into the int place is admitted; the value 10 is the first field",
  """Body:
    a :int 10
    b :int 20
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[0]@
        return: x
"""),
"idx6b_short": ("6: x :int p[i]@ with a short field into an int place", 3,
  "the book does not state short into int; the short element is shown only as @short pointer reads (sljit_pointers.lm2:177): admitted or refused?",
  """Body:
    a :int 10
    s :short 3
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[1]@
        return: x
"""),
"idx6c_double": ("6: x :int p[i]@ with a double field into an int place: refused", None,
  "the book does not state the double-into-int refusal; typing_samples.py admits it (a redesign sample); the translator's code and words are the open question",
  """Body:
    a :int 10
    d :double 2.5
Probe:
    return: int
    run:
        p :@ @Body
        x :int p[1]@
        return: x
"""),
"idx7_assign": ("7: p[i] := address changes the record; the next read takes the new one", 9,
  "the book shows Struct[2]:= [a b] writes that slot (:2120); p[0] := @Other as the address write is not stated as an example",
  """Body:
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
"idx8_scalar": ("8: b[1]\\n for b :@Body where record 1 is an int: refused at translation (a scalar has no fields)", None,
  "the translator's words 'the item indexed is a scalar' exist in walk.lm2 (21551, 21957); the book does not state the form, the code or the words: which code does the row expect?",
  """Body:
    x :int 5
    y :int 6
Probe:
    return: int
    run:
        b :@Body @Body
        return: b[1]\\n
"""),
}

rows = ["case\ttest file\tentry\texpected exit\tnote\tquestion"]
for k, (name, (what, exp, question, body)) in enumerate(PROGRAMS.items(), start=1):
    (PROG / f"{name}.lm2").write_text(f"# index entry, {what} (mac-haiku, 26 December 2026)\n" + body, encoding="utf-8")
    (TESTS / f"{name}_tr.lm2").write_text(f"# index entry, {what}\n" + body, encoding="utf-8")
    mod = f"IdxRow{k}In"
    if exp is None:
        check = f'        if: {mod}\\own_expected\\refuses("Probe" "run" 0ULL) = 0\n            return: 101\n        return: 0\n'
        in_note = "interpreter road: the book's refusal, no value returned (the words are printed by the module)"
        tr_exp = "?"
    else:
        check = f'        if: {mod}\\own_expected\\gives("Probe" "run" {exp}ULL) = 0\n            return: 101\n        return: 0\n'
        in_note = f"interpreter road: gives the expected value {exp}"
        tr_exp = str(exp)
    module = f"{mod}:\n    import: @layout\n" + own + "    return: int\n    check:\n" + check + f"end: {mod}\n"
    (TESTS / f"{name}_in.lm2").write_text(INCLUDES + body.rstrip("\n") + "\n" + module, encoding="utf-8")
    rows.append("\t".join([f"{name}_tr", f"{name}_tr.lm2", "Probe\\run", tr_exp, f"translator road: {what}", question]))
    rows.append("\t".join([f"{name}_in", f"{name}_in.lm2", f"{mod}\\check", "0", in_note, question]))
(I / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
print("programs:", len(PROGRAMS), "| rows:", len(rows) - 1)
