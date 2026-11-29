"""Sources of the K3n part 2 fixtures (the tail of a return: `return: 7 9` supplies the described result fields in
order). The comment header of every fixture is made from one paragraph by `book()` (every line starts with `# `).
Writes NAME.lm3 into OUT_DIR (LF, no BOM). The expected files are taken later from the interpreter of the candidate
after their values were derived by hand (k3n2_take_expected.py).

    python make_k3n2_fixtures.py OUT_DIR [NAME ...]
"""
import io
import os
import sys
import textwrap

E = r'''E:
    int: seen 0
    return: int
    A:
        node\seen := node\seen * 10 + 1
        return: 1
    end: A
    B:
        node\seen := node\seen * 10 + 2
        return: 2
    end: B
end: E
'''
BLOCK_XY = r'''D:
    return:
        int: x
        int: y
    end: return
    C:
'''
BLOCK_XYZ = r'''D:
    return:
        int: x
        int: y
        int: z
    end: return
    C:
'''
MAIN_RESULT = r'''---
Main:
    node\result := D\C()
'''
# name: (the paragraph of the comment, the program after the comment)
FILES = {
    "sc_tail_fields": (
        "Entry Main: the tail of a return supplies the described result fields in order (the book #structure-result; "
        "step 21.7 K3, part 2). D describes `return:` with `int: x`, `int: y`; C returns the tail `7 9`. The call "
        "answers one new Structure: x 7, y 9. observed 79.",
        "@: result 0\nint: observed 0\n" + BLOCK_XY + "        return: 7 9\n    end: C\nend: D\n" + MAIN_RESULT +
        "    node\\observed := node\\result\\x * 10 + node\\result\\y\n"),
    "sc_tail_three": (
        "Entry Main: three fields, three items: the tail `1 2 3` of the book supplies x, y, z in that order. "
        "observed 123.",
        "@: result 0\nint: observed 0\n" + BLOCK_XYZ + "        return: 1 2 3\n    end: C\nend: D\n" + MAIN_RESULT +
        "    node\\observed := node\\result\\x * 100 + node\\result\\y * 10 + node\\result\\z\n"),
    "sc_tail_order": (
        "Entry Main: the items of a tail are evaluated once each, left to right, in the scope of C (the book "
        "#structure-result). `return: E\\A() E\\B()`: A writes 1 into the tens of E\\seen, B writes 2 into its ones. "
        "The result is x 1, y 2 and E\\seen 12: had B run first, E\\seen were 21. observed 12.",
        "@: result 0\nint: observed 0\n" + E + BLOCK_XY + "        return: E\\A() E\\B()\n    end: C\nend: D\n" + MAIN_RESULT +
        "    node\\observed := node\\result\\x * 10 + node\\result\\y\n"),
    "sc_tail_local_name": (
        "Entry Main: a field of the result may be named as a local of C (step 21.7 K3, part 2). C declares "
        "`int: x 5`; the description names a field x. The items are read in the scope of C: x 6, y 7; the local x "
        "stays 5. observed 67.",
        "@: result 0\nint: observed 0\n" + BLOCK_XY + "        int: x 5\n        return: x + 1 x + 2\n    end: C\nend: D\n" +
        MAIN_RESULT + "    node\\observed := node\\result\\x * 10 + node\\result\\y\n"),
    "sc_tail_independent": (
        "Entry Main: two calls answer two Structures: a write into the first does not reach the second, and neither "
        "reaches the description. a\\x 100, b 7, 9: observed 100079.",
        "@: a 0\n@: b 0\nint: observed 0\n" + BLOCK_XY + "        return: 7 9\n    end: C\nend: D\n---\nMain:\n"
        "    node\\a := D\\C()\n    node\\b := D\\C()\n    node\\a\\x := 100\n"
        "    node\\observed := node\\a\\x * 1000 + node\\b\\x * 10 + node\\b\\y\n"),
    "sc_tail_statement": (
        "Entry Main: the call with a tail as a statement discards the result and completes. r 5; the place result "
        "stays 0.",
        "int: r 5\n@: result 0\n" + BLOCK_XY + "        return: 7 9\n    end: C\nend: D\n---\nMain:\n    D\\C()\n"),
    "sc_tail_short": (
        "Entry Main: a tail with fewer items than the described fields is refused before any item is evaluated: 5. "
        "Three fields are described, the tail has two, and its first item is a call that writes E\\seen. The call "
        "answers 5 and E\\seen stays 0.",
        "@: result 0\n" + E + BLOCK_XYZ + "        return: E\\A() 9\n    end: C\nend: D\n" + MAIN_RESULT),
    "sc_tail_extra": (
        "Entry Main: a tail with more items than the described fields is refused before any item is evaluated: 5. "
        "Two fields are described, the tail has three; its first item is a call that writes E\\seen. E\\seen stays 0.",
        "@: result 0\n" + E + BLOCK_XY + "        return: E\\A() 9 11\n    end: C\nend: D\n" + MAIN_RESULT),
    "sc_tail_wrong_type": (
        "Entry Main: an item that the place of its field does not admit is the unsuitable type (4), as at any "
        "receiving place: the first field is an int place and the first item is a Structure. The call answers 4; the "
        "second item is not evaluated: E\\seen stays 0.",
        "@: result 0\n" + E +
        "D:\n    Box:\n        int: first 1\n    end: Box\n    return:\n        int: x\n        int: y\n    end: return\n"
        "    C:\n        return: node\\Box E\\B()\n    end: C\nend: D\n" + MAIN_RESULT),
    "sc_tail_no_description": (
        "Entry Main: the tail belongs to a launch whose result a block describes. D has no `return` part: the answer "
        "is 5 as before any item is evaluated, and the call that writes E\\seen does not run.",
        "@: result 0\n" + E + "D:\n    int: seen 0\n    C:\n        return: E\\A() 9\n    end: C\nend: D\n" + MAIN_RESULT),
    "sc_tail_scalar_description": (
        "Entry Main: under a scalar description a tail is no result either: `return: int` takes one value. The answer "
        "is 5 as before any item is evaluated; E\\seen stays 0.",
        "@: result 0\n" + E + "D:\n    return: int\n    C:\n        return: E\\A() 9\n    end: C\nend: D\n" + MAIN_RESULT),
}


def book(paragraph):
    lines = textwrap.wrap(paragraph, width=112, break_long_words=False, break_on_hyphens=False)
    return "".join(("# " + line + "\n") if line else "#\n" for line in lines)


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or sorted(FILES)
    os.makedirs(out, exist_ok=True)
    for name in names:
        text = book(FILES[name][0]) + FILES[name][1]
        assert "\r" not in text and text.endswith("\n"), name
        body = text.split("\n---\n", 1)[1]
        assert body.startswith("Main:\n"), name
        with io.open(os.path.join(out, name + ".lm3"), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print("%-28s %d lines" % (name, text.count("\n")))


if __name__ == "__main__":
    main()
