#!/usr/bin/env python3
"""apply_guarded.py TREE  (haiku, 28 December 2026; sonnet's request: the dead guarded mode n[4] = 1 of sljit_emit.lm2 is taken out).

Edits TREE/lmx-dev/kernel-3/tests/sljit_emit.lm2 in place. Base: the working copy in join230 (sonnet's staged change, 5870 lines, CRLF).
What it does, and why each step keeps the machine code of every row:
  n[4] takes the values 0 (the plain ABI) and 2 (the unit of sys.translate); its only writes are `n[4] := 0U` and `n[4] := 2U`
  (no write through a variable index in this file). So every test `n[4] = 1U` is false and every `n[4] != 1U` is true.
  - a condition with a false term is shortened (the term is dropped); a block that needs `n[4] = 1U` is deleted;
  - an `if:` that is always true is replaced by its block (dedented), and the lines after it that only the other branch reached
    are deleted (each such tail is dead because the block ends in a return on every path);
  - a `shift\\check` branch `guarded = 1U` (the same flag, value 1) is deleted; the parameter stays: its value 2 selects a live branch.
  - the comment words of the guarded ABI, of S4 and of the coordinates n[7] and n[8] are deleted (comments only).
Every replacement asserts the exact text it replaces. Block operations run from the bottom up on the original numbering; the
text replacements run after them, by content. Writes the file back with CRLF. Prints the counts.
"""
import io
import os
import sys

PATH = os.path.join("lmx-dev", "kernel-3", "tests", "sljit_emit.lm2")


def dedent(block, n):
    out = []
    for line in block:
        if line.strip() == "":
            out.append(line)
            continue
        assert line.startswith(" " * n), ("cannot dedent", n, line[:80])
        out.append(line[n:])
    return out


def check(lines, number, expected):
    got = lines[number - 1].rstrip()
    assert got == expected.rstrip(), ("line %d is not as expected" % number, got[:120], expected[:120])


def check_start(lines, number, prefix):
    got = lines[number - 1].rstrip()
    assert got.startswith(prefix), ("line %d does not start as expected" % number, got[:120], prefix[:120])


def block_ops(lines):
    # (start, end, replacement) on the original 1-based numbering; the checks use the same numbering
    ops = []
    # 834-840: the second dead block of a=5 && b=4 && n[4] = 1U
    check_start(lines, 834, "            if: a = 5 && b = 4 && n[4] = 1U")
    check(lines, 841, "            kind :int SljitEmit\\kind\\held(common)")
    ops.append((834, 840, []))
    # 827-833: the first dead block of a=4 && b=5 && n[4] = 1U
    check_start(lines, 827, "            if: a = 4 && b = 5 && n[4] = 1U")
    check_start(lines, 834, "            if: a = 5 && b = 4 && n[4] = 1U")
    ops.append((827, 833, []))
    # 957-972: the dead branch guarded = 1U of shift check; its else-block becomes the body
    check(lines, 957, "            if: guarded = 1U")
    check(lines, 964, "            else:")
    check_start(lines, 972, "                    return: 15")
    check(lines, 973, "            if: value_kind = 1 && count_kind = 2")
    ops.append((957, 972, dedent(lines[964:972], 4)))
    # 1277-1323: `if: n[4] != 1U` always holds and its block returns on every path; the rest of that level is dead
    check(lines, 1277, "                if: n[4] != 1U")
    check(lines, 1313, "                    return: 0")
    check_start(lines, 1314, "                if: Printer\\arena_place\\field(arena left) = Printer\\field\\atom")
    check(lines, 1323, "                return: 0")
    check_start(lines, 1324, "            if: operands = 2U && Printer\\arena_name_word\\equals(arena name \"cast\")")
    ops.append((1277, 1323, dedent(lines[1277:1313], 4)))
    # 1348-1351: the always-true test returns 15; the two lines after it are dead
    check_start(lines, 1348, "                    if: n[4] != 1U ||")
    check(lines, 1351, "                    return: 0")
    check_start(lines, 1352, "                return: SljitEmit\\turn\\made")
    ops.append((1348, 1351, ["                    return: 15"]))
    # 1623-1629: `if: n[4] != 1U || s[203] = 0` always holds; the tail of the method is dead
    check_start(lines, 1623, "            if: n[4] != 1U || s[203] = 0")
    check(lines, 1629, "            return: status")
    check(lines, 1630, "    ---")
    ops.append((1623, 1629, ["            return: SljitEmit\\expression\\written(s n cell depth out)"]))
    # 1647-1662: the dead block of n[4] = 1U && kind = 7
    check_start(lines, 1647, "                if: n[4] = 1U && SljitEmit\\kind\\held(type) = 7")
    check_start(lines, 1662, "                    return: SljitEmit\\place\\store(s n here c.SLJIT_R0)")
    check_start(lines, 1663, "                sized :int SljitEmit\\admitted\\kind(n type)")
    ops.append((1647, 1662, []))
    # 1734-1743: `if: n[4] = 1U && ...` is false; its else-block becomes the code
    check_start(lines, 1734, "            if: n[4] = 1U && type_of_it = 0")
    check(lines, 1738, "            else:")
    check_start(lines, 1744, "            written :int SljitValues\\transfer\\emit")
    ops.append((1734, 1743, dedent(lines[1738:1743], 4)))
    # 1780-1781: the dead block of n[4] = 1U (fuel check)
    check(lines, 1780, "            if: n[4] = 1U")
    check_start(lines, 1781, "                SljitEmit\\fuel\\check(s)")
    check_start(lines, 1782, "            type :@KernelLmx 0")
    ops.append((1780, 1781, []))
    # 2141-2144: `if: n[4] != 1U || ...` always holds: return 15; the two lines after it are dead
    check_start(lines, 2141, "                if: n[4] != 1U || depth != 0")
    check(lines, 2142, "                    return: 15")
    check(lines, 2145, "            if: kind = 0")
    ops.append((2141, 2144, ["                return: 15"]))
    # 3179-3236: `if: n[4] != 1U || chain = 0 ...` always holds: the method returns 15
    check_start(lines, 3179, "            if: n[4] != 1U || chain = 0")
    check(lines, 3236, "            return: 15")
    check(lines, 3237, "end: SljitStructures")
    ops.append((3179, 3236, ["            return: 15"]))
    # 3435-3441: `if: n[4] != 1U || ...` always holds: return -1
    check_start(lines, 3435, "            if: n[4] != 1U || s[203] = 0")
    check(lines, 3441, "            return: linked")
    check(lines, 3442, "    ---")
    ops.append((3435, 3441, ["            return: -1"]))
    # 3851-3868: `if: n[4] != 1U || (...)` always holds: return 15
    check_start(lines, 3851, "            if: n[4] != 1U || (length(node)")
    check(lines, 3868, "            return: 0")
    check(lines, 3869, "    ---")
    ops.append((3851, 3868, ["            return: 15"]))
    # 3955-4031: `if: n[4] != 1U` always holds: the method returns -1 (its coordinates n[7] and n[8] are only in the dead rest)
    check(lines, 3955, "            if: n[4] != 1U")
    check(lines, 3956, "                return: -1")
    check(lines, 4031, "            return: 0")
    check(lines, 4032, "    ---")
    ops.append((3955, 4031, ["            return: -1"]))
    return ops


TEXT_EDITS = [
    # (old, new, count): the conditions with a term that is false or true for n[4] in {0, 2}
    ("if: n[4] != 1U && n[9] = 1U && (cast: (size_t) place) < n[1]",
     "if: n[9] = 1U && (cast: (size_t) place) < n[1]", 2),
    ("if: n[4] = 1U || (n[4] = 2U && (held = 4 || held = 5))",
     "if: n[4] = 2U && (held = 4 || held = 5)", 1),
    ("if: (divide != 0 && n[4] = 0U) || (power != 0 && n[4] != 1U)",
     "if: (divide != 0 && n[4] = 0U) || power != 0", 1),
    ("if: count@ >= 32U || (n[4] = 1U && count@ >= 4U) || SljitEmit\\admitted\\kind(n formal) = 0",
     "if: count@ >= 32U || SljitEmit\\admitted\\kind(n formal) = 0", 1),
    ("if: n[4] != 1U && (many != 0 || SljitEscapes\\address\\taken(body 0) != 0)",
     "if: (many != 0 || SljitEscapes\\address\\taken(body 0) != 0)", 1),
    ("if: s[203] = 0 || n[4] = 1U",
     "if: s[203] = 0", 1),
    ("if: n[4] = 1U || SljitRecords\\place\\counted(",
     "if: SljitRecords\\place\\counted(", 1),
    # the comment words of the guarded ABI, of S4 and of the coordinates
    ("# In the guarded ABI, S4 points to the remaining loop-test budget. Negative values\n"
     "# report exhaustion or an error to the caller before it can use a result. This\n"
     "# permits integer division, remainder, power, variable shifts and pointer offsets.\n",
     "", 1),
    ("# bounds and lifetime of any pointer. The loop budget is separate from the running\n"
     "# flag required for kernel integration.\n",
     "# bounds and lifetime of any pointer.\n", 1),
    ("the guarded ABI flag (4), ", "the mode flag (4), ", 1),
    ("# n[6] counts leading CODE cells consumed by import. S4 holds the loop,\n"
     "# depth, total call and snapshot budgets shared by the call chain.\n",
     "# n[6] counts leading CODE cells consumed by import.\n", 1),
    ("# n[7] counts live coordinates in 64 words, n[8] holds their frame offset.\n", "", 1),
]


def main():
    tree = sys.argv[1]
    path = os.path.join(tree, PATH)
    raw = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    lines = text.split("\n")
    before = len(lines)
    before_n4 = text.count("n[4]")
    before_n4_one = text.count("n[4] = 1U") + text.count("n[4] != 1U")
    assert text.count("n[7]") == 4 and text.count("n[8]") == 2, "the coordinates are not as in the base"

    ops = block_ops(lines)
    ops.sort(key=lambda op: op[0], reverse=True)
    for start, end, new in ops:
        lines[start - 1:end] = new
    text = "\n".join(lines)

    for old, new, count in TEXT_EDITS:
        found = text.count(old)
        assert found == count, ("text edit found %d times, expected %d" % (found, count), old[:90])
        text = text.replace(old, new)

    if crlf:
        text = text.replace("\n", "\r\n")
    io.open(path, "w", encoding="utf-8", newline="").write(text)

    lines_after = text.replace("\r\n", "\n").split("\n")
    after_n4_one = text.count("n[4] = 1U") + text.count("n[4] != 1U")
    print("lines before %d, after %d, removed %d" % (before, len(lines_after), before - len(lines_after)))
    print("block operations %d, text edits %d" % (len(ops), len(TEXT_EDITS)))
    print("n[4] tests with 1U before %d, after %d" % (before_n4_one, after_n4_one))
    print("n[4] mentions before %d, after %d" % (before_n4, text.count("n[4]")))
    print("n[7] and n[8] after: %d and %d" % (text.count("n[7]"), text.count("n[8]")))
    print("wrote", path)


if __name__ == "__main__":
    main()
