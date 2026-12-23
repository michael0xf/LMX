#!/usr/bin/env python3
# dev/k3-work/mac-haiku/tools/strip_check.py (mac-haiku, 23 December 2026, for mac-opus's check of the recipe proof): takes the check out of the
# C that the new recipe (`program:`) gives, and compares what is left with the C of the old recipe (`components:`), byte for byte.
# The check is what the new recipe puts into the cases with a `while`: the declaration `int lm_work = 10000;`; in each loop the block
# `lm_work = (lm_work - 12);` / `if (lm_work < 0) {` / `lm_work = l_Thread_work_to_int_again_...();` / `}`; and the prototypes and the
# definitions of l_Thread_work_to_int_again_ and l_Thread_turn_to_int_end_ (each definition with its closing brace). Nothing else is taken
# out, and every step asserts the shape it removes. Prints what was taken out and IDENTICAL, or the first differing lines.
#   python3 -B dev/k3-work/mac-haiku/tools/strip_check.py <the C of the old recipe> <the C of the new recipe>
import difflib
import re
import sys

NAMES = r"l_Thread_(?:work_to_int_again|turn_to_int_end)_[0-9a-f]+"
PROTO_C = re.compile(r"^/\*@ prototype (" + NAMES + r")\*/$")
PROTO_D = re.compile(r"^static int (" + NAMES + r")\(void\);$")
DEF_C = re.compile(r"^/\*@ definition (" + NAMES + r")\*/$")
DEF_H = re.compile(r"^static int (" + NAMES + r")\(void\)$")
LM_DECL = "int lm_work = 10000;"
LM_STEP = re.compile(r"^lm_work = \(lm_work - [0-9]+\);$")
LM_IF = re.compile(r"^if \(lm_work < 0\) \{$")
LM_CALL = re.compile(r"^lm_work = l_Thread_work_to_int_again_[0-9a-f]+\(\);$")


def indent(line):
    return len(line) - len(line.lstrip(" "))


def strip(lines):
    out = []
    taken = {"prototypes": 0, "definitions": 0, "lm_work declaration": 0, "loop checks": 0}
    i = 0
    while i < len(lines):
        line = lines[i]
        m = PROTO_C.match(line)
        if m:
            d = PROTO_D.match(lines[i + 1])
            assert d and d.group(1) == m.group(1), (i + 2, lines[i + 1])
            taken["prototypes"] += 2
            i += 2
            continue
        m = DEF_C.match(line)
        if m:
            h = DEF_H.match(lines[i + 1])
            assert h and h.group(1) == m.group(1), (i + 2, lines[i + 1])
            assert lines[i + 2] == "{", (i + 3, lines[i + 2])
            j = i + 3
            while lines[j] != "}":
                j += 1
            taken["definitions"] += j - i + 1
            i = j + 1
            continue
        if line.strip() == LM_DECL:
            taken["lm_work declaration"] += 1
            i += 1
            continue
        if LM_STEP.match(line.strip()):
            assert LM_IF.match(lines[i + 1].strip()), (i + 2, lines[i + 1])
            assert LM_CALL.match(lines[i + 2].strip()), (i + 3, lines[i + 2])
            assert lines[i + 3].strip() == "}" and indent(lines[i + 3]) == indent(lines[i + 1]), (i + 4, lines[i + 3])
            taken["loop checks"] += 4
            i += 4
            continue
        out.append(line)
        i += 1
    return out, taken


def main(old_path, new_path):
    with open(old_path, encoding="utf-8") as handle:
        old = handle.read().split("\n")
    with open(new_path, encoding="utf-8") as handle:
        new = handle.read().split("\n")
    stripped, taken = strip(new)
    left = [line for line in stripped if "lm_work" in line or re.search(NAMES, line)]
    print("taken out: " + ", ".join(f"{k} {v}" for k, v in taken.items()) + f"; lines {len(new)} -> {len(stripped)}")
    print(f"left with lm_work or the two names: {len(left)}")
    if stripped == old:
        print("IDENTICAL: without the check the new C is the old C, line for line")
    else:
        diff = list(difflib.unified_diff(old, stripped, "old", "new without the check", lineterm="", n=1))
        print(f"NOT identical; {sum(1 for d in diff if d.startswith('-') and not d.startswith('---'))} lines only in old, "
              f"{sum(1 for d in diff if d.startswith('+') and not d.startswith('+++'))} lines only without the check; first lines:")
        print("\n".join(diff[:40]))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
