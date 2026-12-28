"""apply.py (haiku, 27 Dec 2026; opus: the count of `return:` fields is checked at the call, beside the check of `required:`, not in `result`).
Usage: python3 -I -B apply.py TREE   (TREE holds lmx-dev/kernel-3; it is edited in place: run it on a copy, never on the worktree).

Edits, each anchored and asserted to occur exactly once before the write; all of them or none is written:
 1. lmx-dev/kernel-3/kernel/walk.lm2: a new group `state_group_returns_twice` with the method `twice`: the name of the group (or the method called,
    `saved`, where the group has no name) when its DATA holds two or more fields `return`; 0 otherwise.
 2. walk.lm2, `emit` (the call of a method): after the check of `required:` and before the `(` is written, the same three lines with the words
    "a group describes its result once: a second return: stands in its DATA"; the name goes to state\\wanted as the `required:` check does.
 3. lmx-dev/kernel-3/programs/root_own_local.lm2 and lmx-dev/kernel-3/tests/package_file_root.lm2: the second `return: int` of the group is removed
    (never read; with the refusal the file would be refused). The line removed is asserted by content and place.
Not in this script yet: the interpreter (interpreter.lm2, state_holder_to_int_required at the call: the same check and words), to be written after
its call is read.
"""
import sys

ROOT = sys.argv[1].rstrip("/")


def load(rel):
    with open(ROOT + "/" + rel, encoding="utf-8", newline="") as f:
        return f.read()


def save(rel, text):
    with open(ROOT + "/" + rel, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def edit_once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


WALK = "lmx-dev/kernel-3/kernel/walk.lm2"
walk = load(WALK)

GROUP = (
    "        # the name of the group when its DATA holds two or more fields `return:` (one `return:` stands for all its methods, section 74 of\n"
    "        # WALK-NOTES): the method called where the group has no name; 0 otherwise. Asked at each call of a method of the group, before the `(`.\n"
    "        state_group_returns_twice:\n"
    "            state :@WalkState\n"
    "            group :@KernelLmx\n"
    "            saved :@KernelLmx\n"
    "            return: @KernelLmx\n"
    "            twice:\n"
    "                arena :@KernelArena state\\arena\n"
    "                if: group = 0\n"
    "                    return: 0\n"
    "                returned :size_t 0U\n"
    "                counted :size_t 0U\n"
    "                slots :@@ (cast: (@@) group\\storage)\n"
    "                while: counted < length(group)\n"
    "                    if: Printer\\arena_place\\field(arena slots + counted) = Printer\\field\\frame\n"
    "                        tagged :@KernelLmx Names\\arena_slot\\lookup(arena slots + counted)\n"
    "                        if: tagged != 0 && Printer\\arena_name_word\\equals(arena tagged \"return\") != 0\n"
    "                            returned := returned + 1U\n"
    "                    counted := counted + 1U\n"
    "                if: returned < 2U\n"
    "                    return: 0\n"
    "                owner_name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) group))\n"
    "                if: owner_name != 0\n"
    "                    return: owner_name\n"
    "                return: saved\n"
    "        ---\n"
)
walk = edit_once(
    walk,
    "        # the first name in a DATA `required:` of holder that is no place of it, or 0\n"
    "        state_holder_to_ref_lmx_required:\n",
    GROUP + "        # the first name in a DATA `required:` of holder that is no place of it, or 0\n"
    "        state_holder_to_ref_lmx_required:\n",
    WALK + " (group)",
)

CHECK = (
    "                twice :@KernelLmx Walk\\state_group_returns_twice\\twice(state group saved)\n"
    "                if: twice != 0\n"
    "                    state\\wanted := twice\n"
    "                    return: Walk\\state_rule_to_int\\refuse(state \"a group describes its result once: a second return: stands in its DATA\")\n"
)
walk = edit_once(
    walk,
    "                    return: Walk\\state_rule_to_int\\refuse(state \"`required:` names no input of this group\")\n"
    "                if: LowerOut\\text_char_to_int\\put(text '(') != 0\n",
    "                    return: Walk\\state_rule_to_int\\refuse(state \"`required:` names no input of this group\")\n"
    + CHECK +
    "                if: LowerOut\\text_char_to_int\\put(text '(') != 0\n",
    WALK + " (emit)",
)

PROGRAMS = [
    ("lmx-dev/kernel-3/programs/root_own_local.lm2", 30),
    ("lmx-dev/kernel-3/tests/package_file_root.lm2", 10),
]
removed = {}
for rel, line_no in PROGRAMS:
    lines = load(rel).split("\n")
    assert lines[line_no - 1] == "    return: int", "%s: line %d is %r, not the second return" % (rel, line_no, lines[line_no - 1])
    first = [i + 1 for i, s in enumerate(lines) if s == "    return: int"]
    assert len(first) >= 2 and first[0] < line_no, "%s: the first return is not above line %d" % (rel, line_no)
    del lines[line_no - 1]
    removed[rel] = "\n".join(lines)

save(WALK, walk)
for rel, text in removed.items():
    save(rel, text)
print("two-returns applied: walk.lm2 (group twice, check at the call), %d program files (second return removed)" % len(removed))
