# gen.py (haiku, 25 December 2026): for each word, the six programs of its shapes (F: a DATA field; L: a local; I: an input of a
# group's method; M: a method of main; G: a group; S: a Structure in an Array) and the same six with the harmless word qqq (the twins).
# One text per shape; the word replaces @@W@@ and nothing else. Writes programs/<case>.lm2, table.tsv (acceptance driver rows: each
# program's entry is main\run, expected 0, so the driver says FAIL exit N for a run and REFUSED / TCC for the rest) and index.tsv.
# Usage: python -I -B gen.py OUTDIR WORD [WORD ...]
import io
import os
import sys

TWIN = "qqq"
SHAPES = [
    ("F", "a DATA field of group main", 1,
     "main:\n    import: @layout\n    @@W@@ :int 1\n    return: int\n    run:\n        return: @@W@@\n"),
    ("L", "a local of its method", 2,
     "main:\n    import: @layout\n    return: int\n    run:\n        @@W@@ :int 2\n        return: @@W@@\n"),
    ("I", "an input of a method of another group", 5,
     "main:\n    import: @layout\n    return: int\n    run:\n        return: Take\\go(4)\nTake:\n    @@W@@ :int\n    return: int\n    go:\n        return: @@W@@ + 1\n"),
    ("M", "a method of group main", 5,
     "main:\n    import: @layout\n    return: int\n    @@W@@:\n        return: 5\n    run:\n        return: main\\@@W@@()\n"),
    ("G", "a group", 6,
     "@@W@@:\n    import: @layout\n    return: int\n    go:\n        return: 6\nmain:\n    import: @layout\n    return: int\n    run:\n        return: @@W@@\\go()\n"),
    ("S", "a Structure that an Array holds", 4,
     "main:\n    import: @layout\n    @@W@@:\n        v :int 4\n    ---\n    return: int\n    run:\n        xs :[2]@@W@@\n        return: xs[1]\\v\n"),
]


def program(word, desc, tpl):
    # the root is Main, capitalised like every test root: a lowercase root cannot see the kernel's names (Platform, Arena)
    head = "# the name is " + desc + "; the twin is the same program with qqq\n"
    return head + tpl.replace("@@W@@", word).replace("main", "Main")


def main(argv):
    out = argv[1]
    words = argv[2:]
    os.makedirs(os.path.join(out, "programs"), exist_ok=True)
    rows = []
    index = []
    # the twins first: one per shape, shared by every word
    for shape, desc, exp, tpl in SHAPES:
        case = "twin_" + shape
        write(out, case, program(TWIN, desc, tpl))
        rows.append((case, shape, TWIN, exp, "twin"))
    for word in words:
        for shape, desc, exp, tpl in SHAPES:
            case = word + "_" + shape
            write(out, case, program(word, desc, tpl))
            rows.append((case, shape, word, exp, "word"))
    with io.open(os.path.join(out, "table.tsv"), "w", encoding="utf-8", newline="\n") as h:
        for case, shape, word, exp, kind in rows:
            h.write("%s\twd_%s.lm2\tMain\\run\t0\texpect %d; %s %s\n" % (case, case, exp, kind, shape))
    with io.open(os.path.join(out, "index.tsv"), "w", encoding="utf-8", newline="\n") as h:
        h.write("case\tword\tshape\texpected\tkind\n")
        for case, shape, word, exp, kind in rows:
            h.write("%s\t%s\t%s\t%d\t%s\n" % (case, word, shape, exp, kind))
    print("programs:", len(rows))


def write(out, case, text):
    with io.open(os.path.join(out, "programs", case + ".lm2"), "w", encoding="utf-8", newline="\n") as h:
        h.write(text)


if __name__ == "__main__":
    main(sys.argv)
