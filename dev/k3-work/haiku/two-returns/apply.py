"""apply.py (haiku, 27 Dec 2026; opus's task: one `return:` per group, the count over all the group's DATA fields, one refusal per group).
Usage: python3 -I -B apply.py TREE   (TREE holds lmx-dev/kernel-3; it is edited in place, so run it on a copy only, never on the worktree).

Edits, each anchored and asserted to occur exactly once before the write; all of them or none is written:
 1. lmx-dev/kernel-3/kernel/layout.lm2: WalkState gets the field `returns_of` (the last group whose `return:` fields were counted).
 2. lmx-dev/kernel-3/kernel/walk.lm2: state_group_to_ref_lmx\\result counts ALL the group's DATA fields named `return` (it used to stop at the first);
    two or more, and the group is not the one counted last: the refusal `Walk\\state_rule_to_int\\refuse` once for the group, with its name in
    state\\wanted. The result still reads the first field as before.
 3. lmx-dev/kernel-3/programs/root_own_local.lm2 and lmx-dev/kernel-3/tests/package_file_root.lm2: the second `return: int` of the group is
    removed (it was never read; with the refusal the file would be refused). The line removed is asserted to be the one named here.
The interpreter's words (the same refusal in interpreter.lm2) are NOT in this script yet: opus to name the reader there.
"""
import sys

ROOT = sys.argv[1].rstrip("/")


def edit_once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


def load(rel):
    with open(ROOT + "/" + rel, encoding="utf-8", newline="") as f:
        return f.read()


def save(rel, text):
    with open(ROOT + "/" + rel, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# 1. the field in WalkState (layout.lm2)
LAYOUT = "lmx-dev/kernel-3/kernel/layout.lm2"
layout = load(LAYOUT)
layout = edit_once(
    layout,
    "            # the Structure whose field a name of a `copy(@A)` body names, the last found; 0 none\n"
    "            copy_owner :@KernelLmx\n",
    "            # the Structure whose field a name of a `copy(@A)` body names, the last found; 0 none\n"
    "            copy_owner :@KernelLmx\n"
    "            # the group whose `return:` fields the result reader counted last: one refusal per group; 0 none\n"
    "            returns_of :@KernelLmx\n",
    LAYOUT,
)

# 2. the count and the refusal in the group's result reader (walk.lm2)
WALK = "lmx-dev/kernel-3/kernel/walk.lm2"
walk = load(WALK)
walk = edit_once(
    walk,
    "                slots :@@ (cast: (@@) group\\storage)\n"
    "                at :size_t 0U\n"
    "                while: at < length(group)\n"
    "                    if: Printer\\arena_place\\field(arena slots + at) = Printer\\field\\frame\n"
    "                        label :@KernelLmx Names\\arena_slot\\lookup(arena slots + at)\n",
    "                slots :@@ (cast: (@@) group\\storage)\n"
    "                # every `return:` field of the group is counted (one `return:` stands for all its methods): two or more are refused once\n"
    "                returned :size_t 0U\n"
    "                counted :size_t 0U\n"
    "                while: counted < length(group)\n"
    "                    if: Printer\\arena_place\\field(arena slots + counted) = Printer\\field\\frame\n"
    "                        tagged :@KernelLmx Names\\arena_slot\\lookup(arena slots + counted)\n"
    "                        if: tagged != 0 && Printer\\arena_name_word\\equals(arena tagged \"return\") != 0\n"
    "                            returned := returned + 1U\n"
    "                    counted := counted + 1U\n"
    "                if: returned >= 2U && state\\returns_of != group\n"
    "                    state\\returns_of := group\n"
    "                    state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) group))\n"
    "                    refused_twice :int Walk\\state_rule_to_int\\refuse(state \"a group describes its result once: a second return: stands in its DATA\")\n"
    "                at :size_t 0U\n"
    "                while: at < length(group)\n"
    "                    if: Printer\\arena_place\\field(arena slots + at) = Printer\\field\\frame\n"
    "                        label :@KernelLmx Names\\arena_slot\\lookup(arena slots + at)\n",
    WALK,
)

# 3. the two kernel files lose their second line (asserted by content and place)
PROGRAMS = [
    ("lmx-dev/kernel-3/programs/root_own_local.lm2", 30),
    ("lmx-dev/kernel-3/tests/package_file_root.lm2", 10),
]
removed = {}
for rel, line_no in PROGRAMS:
    text = load(rel)
    lines = text.split("\n")
    assert lines[line_no - 1] == "    return: int", "%s: line %d is %r, not the second return" % (rel, line_no, lines[line_no - 1])
    first = [i + 1 for i, s in enumerate(lines) if s == "    return: int"]
    assert len(first) >= 2 and first[0] < line_no, "%s: the first return is not above line %d" % (rel, line_no)
    del lines[line_no - 1]
    removed[rel] = "\n".join(lines)

# all checks passed: write
save(LAYOUT, layout)
save(WALK, walk)
for rel, text in removed.items():
    save(rel, text)
print("two-returns applied: layout.lm2 (field), walk.lm2 (count and refusal), %d program files (second return removed)" % len(removed))
