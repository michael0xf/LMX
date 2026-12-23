#!/usr/bin/env python3
# dev/k3-work/mac-haiku/make_group_types.py (mac-haiku, 23 December 2026, for examples): writes the dense-group matrix of examples'
# request into dev/k3-work/examples/kernel-3/tests/ (group_<type>.lm2 for eight TYPEs, and the two additions group_bare_name.lm2 and
# group_computed.lm2) and the rows ACCEPTANCE-ROW-<case>.tsv into dev/k3-work/examples/. Nothing is translated or run here.
#   python3 -B dev/k3-work/mac-haiku/make_group_types.py
import os

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.normpath(os.path.join(HERE, "..", "examples"))
TESTS = os.path.join(EXAMPLES, "kernel-3", "tests")

# case, TYPE word, suffix of the unit names, include line (or None), values a, b, c, and the value written to b
TYPES = [
    ("int", "int", "Int", None, "7", "8", "9", "3"),
    ("char", "char", "Char", None, "65", "66", "67", "68"),
    ("size_t", "size_t", "SizeT", "<stddef.h>", "7", "8", "9", "3"),
    ("int64_t", "int64_t", "Int64T", "<stdint.h>", "4000000007", "4000000008", "4000000009", "3000000003"),
    ("uint8_t", "uint8_t", "Uint8T", "<stdint.h>", "200", "201", "202", "203"),
    ("float", "float", "Float", None, "7.5", "8.5", "9.5", "3.5"),
    ("double", "double", "Double", None, "7.25", "8.25", "9.25", "3.25"),
    ("bool", "bool", "Bool", "<stdbool.h>", "1", "0", "0", "1"),
]

BOOL_NOTE = (
    "# bool has only two values, so its controls are partial: before the write b and c are both 0, and after it b equals a (1).\n"
    "# Every other pair of members differs.\n"
)

BARE_NAME = r"""# group_bare_name.lm2 (examples' addition, 23 December 2026; written by mac-haiku): `S\a`, where a stands in a type group.
# An element is reached only by its TYPE path (`S\int\a`), so the bare name is refused at translation: the row expects refused:11.
GroupTypeBareNamePack:
    int: a := 7, b := 8
GroupTypeBareName:
    import: @layout
    return: int
    run:
        return: GroupTypeBareNamePack\a
"""

COMPUTED = r"""# group_computed.lm2 (examples' addition, 23 December 2026; written by mac-haiku): a dense group whose second value is the result of
# a method, `int: a := 7, b := g()`. The kernel does not write this form yet, so the row expects refused:15; the checks give 0 once it does.
GroupTypeComputedPack:
    int: a := 7, b := g()
    return: int
    g:
        return: 8
GroupTypeComputed:
    import: @layout
    return: int
    run:
        if: GroupTypeComputedPack\(0)int\a != 7
            return: 1
        if: GroupTypeComputedPack\(0)int\b != 8
            return: 2
        return: 0
"""


def program(case, word, suffix, include, a, b, c, w):
    unit = "GroupType" + suffix
    data = unit + "Pack"
    lines = []
    if include:
        lines += [f'include: "{include}"', ""]
    lines += [
        f"# group_{case}.lm2 (examples, 23 December 2026; written by mac-haiku from LMX_semantics :274, :400 and :2179).",
        f"# A dense group of one TYPE: `{word}: a := {a}, b := {b}` is a named {word} containing a dense [2]{word}. The second group",
        f"# of the same TYPE is `{word}: c := {c}`. Occurrences of one name are counted from zero, so the groups are read as (0){word} and (1){word}.",
        f"# Checks in order: a and b; write b := {w}; a and b again; c of the second group; the length of the first group is 2.",
        "# run returns the number of the first check that fails, and 0 where all hold.",
    ]
    if word == "bool":
        lines.append(BOOL_NOTE.rstrip("\n"))
    lines += [
        f"{data}:",
        f"    {word}: a := {a}, b := {b}",
        f"    {word}: c := {c}",
        f"{unit}:",
        "    import: @layout",
        "    return: int",
        "    run:",
        f"        if: {data}\\(0){word}\\a != {a}",
        "            return: 1",
        f"        if: {data}\\(0){word}\\b != {b}",
        "            return: 2",
        f"        {data}\\(0){word}\\b := {w}",
        f"        if: {data}\\(0){word}\\a != {a}",
        "            return: 3",
        f"        if: {data}\\(0){word}\\b != {w}",
        "            return: 4",
        f"        if: {data}\\(1){word}\\c != {c}",
        "            return: 5",
        f"        if: length({data}\\(0){word}) != 2",
        "            return: 6",
        "        return: 0",
    ]
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(TESTS, exist_ok=True)
    cases = []
    for case, word, suffix, include, a, b, c, w in TYPES:
        text = program(case, word, suffix, include, a, b, c, w)
        note = f"dense group of {word}: two members read, one written and read back, a second group of {word}, length 2"
        cases.append((case, "GroupType" + suffix, "0", text, note))
    cases.append(("bare_name", "GroupTypeBareName", "refused:11", BARE_NAME,
                  "a bare name of a member of a type group: refused at translation"))
    cases.append(("computed", "GroupTypeComputed", "refused:15", COMPUTED,
                  "a type group whose second value comes from a method: not written in the kernel yet"))
    for case, unit, expected, text, note in cases:
        with open(os.path.join(TESTS, f"group_{case}.lm2"), "w", encoding="utf-8") as handle:
            handle.write(text)
        with open(os.path.join(EXAMPLES, f"ACCEPTANCE-ROW-group_{case}.tsv"), "w", encoding="utf-8") as handle:
            handle.write(f"group_{case}\tgroup_{case}.lm2\t{unit}\\run\t{expected}\t{note}\n")
    print(f"wrote {len(cases)} files into {os.path.relpath(TESTS, HERE)} and their rows into {os.path.relpath(EXAMPLES, HERE)}")


if __name__ == "__main__":
    main()
