#!/usr/bin/env python3
# THE ROWS THAT WAITED FOR THE WHOLE-STRUCTURE BRANCH (opus, 29 December: the first red of 233D, interpreter_whole). `A := B` is now the group assignment, so a
# refusal says the group's words and a Model with a nested Structure is copied. Each row by its sentence, the expected value taken from the book:
#   interpreter_whole, case 2: two fields into one - the count is refused before the first store (#group-assign).
#   interpreter_whole, case 3: `int := double` - LMX_semantics 2.7: a primitive conversion takes an allowed path of the actor's conversion table, and where there is
#     none it is refused (2.6: `1.5 -> i32` asks an explicit rule of the numeric profile); float_into_int and store_name_from_double ask the same.
#   assign_nested_words, swap_nested_words: the members are copied into the existing places, nested ones member by member: xs[0]\flat stays 3 (LMX_semantics 11.1,
#     #group-assign).  assign_array_words stays 3; its note only.
# Usage: apply.py TREE   (TREE holds lmx-dev/kernel-3 and, where it has one, tools/lmx_dev/acceptance_cases.tsv)
import pathlib, sys

root = pathlib.Path(sys.argv[1])


def edit(path, pairs, required=True):
    p = root / path
    if not p.exists():
        assert not required, ("missing", path)
        return
    b = p.read_bytes()
    crlf = b"\r\n" in b
    t = b.decode().replace("\r\n", "\n")
    for old, new in pairs:
        assert t.count(old) == 1, (path, old[:100], t.count(old))
        t = t.replace(old, new)
    if crlf:
        t = t.replace("\n", "\r\n")
    p.write_bytes(t.encode())


edit("lmx-dev/kernel-3/tests/interpreter_whole.lm2", [
    ('0 "the two Structures have different numbers of fields") = 0', '0 "the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)") = 0'),
    ('0 "a Structure assigned whole by a path") = 0', '0 "the conversion table has no route from double to int (LMX_semantics 2.6: a loss is written, cast:)") = 0'),
])
for name in ("assign_nested_words", "swap_nested_words"):
    head = {"assign_nested_words": "# `xs[0] := Model` of a Model with a nested Structure stops by words until the grouper writes it (plan 65): never a shared storage\n",
            "swap_nested_words": "# the same where two instances change places\n"}[name]
    edit("lmx-dev/kernel-3/programs/%s.lm2" % name, [(head, {
        "assign_nested_words": "# `xs[0] := Model` of a Model with a nested Structure is the group assignment: every member is copied into its own place, never a shared storage: 3\n",
        "swap_nested_words": "# the same where two instances change places: all values are got before the first store: 3\n"}[name])])

table = root / "tools/lmx_dev/acceptance_cases.tsv"
if table.exists():
    lines = table.read_bytes().split(b"\n")
    new = {
        "assign_nested_words": ("3", "own: `xs[0] := Model` of a Model with a nested Structure is the group assignment, every member copied into its place"),
        "swap_nested_words": ("3", "own: the same where two instances change places, all values got before the first store"),
        "assign_array_words": ("3", "own: a Structure with an Array field is assigned by the group assignment: the field takes the elements"),
        # `Pair\left := Pair\right`, one field and two: the count is checked before the first store (#group-assign); the note stays (mac-haiku's apply_extra mends it)
        "nested_count": ("refused:11 the two sides of a group assignment have different numbers of places (html #group-assign: count is checked before the first store)", None),
    }
    done = set()
    for i, line in enumerate(lines):
        parts = line.split(b"\t")
        key = parts[0].decode(errors="replace")
        if key in new:
            end = b"\r" if line.endswith(b"\r") else b""
            parts[3] = new[key][0].encode()
            if new[key][1] is None:
                lines[i] = b"\t".join(parts)
            else:
                parts[4] = new[key][1].encode() + end
                lines[i] = b"\t".join(parts[:5])
            done.add(key)
    assert done == set(new), (set(new) - done)
    table.write_bytes(b"\n".join(lines))
print("laid: the rows of the whole-Structure branch say the group assignment")
