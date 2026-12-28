"""apply_interp.py (haiku, 27 Dec 2026; opus: in the interpreter, the same question and the same words beside the check of `required:` at the call).
Usage: python3 -I -B apply_interp.py TREE   (edits lmx-dev/kernel-3/kernel/interpreter.lm2 in place: run it on a copy, never on the worktree).

Edits, each anchored and asserted to occur exactly once before the write; all of them or none is written:
 1. a new group state_group_returns_twice_to_int with the method twice: 1 where two or more `return:` fields stand in the DATA of the group, else 0.
    It is placed before state_holder_to_int_required (the group of the check of `required:`).
 2. state_group_same_from_count_to_int, method described: inside `if: state\\frame\\rooted = 0` and before the filling of the group's inputs
    (the question asked at the call), the refusal with the words of walk's emit: "a group describes its result once: a second return: stands in its DATA".
"""
import sys

ROOT = sys.argv[1].rstrip("/")
REL = "lmx-dev/kernel-3/kernel/interpreter.lm2"
PATH = ROOT + "/" + REL
WORDS = "a group describes its result once: a second return: stands in its DATA"


def edit_once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


with open(PATH, encoding="utf-8", newline="") as f:
    text = f.read()

GROUP = (
    "        # two or more `return:` fields in the DATA of a group: 1, else 0; one `return:` stands for all the methods of its group (section 74 of\n"
    "        # WALK-NOTES; the same question as walk.lm2 state_group_returns_twice, asked at the call by described)\n"
    "        state_group_returns_twice_to_int:\n"
    "            state :@InterpreterState\n"
    "            group :@KernelLmx\n"
    "            return: int\n"
    "            twice:\n"
    "                cells :@@ (cast: (@@) group\\storage)\n"
    "                counted :size_t 0U\n"
    "                returned :size_t 0U\n"
    "                while: counted < length(group)\n"
    "                    if: Builder\\list_place_to_int\\cell(state\\list cells + counted) = Builder\\cells\\word_return\n"
    "                        returned := returned + 1U\n"
    "                    counted := counted + 1U\n"
    "                return: (cast: (int) (returned >= 2U))\n"
    "        ---\n"
)
ANCHOR_GROUP = (
    "        # `required:` in the DATA of a group: an actual of this call supplied each input of the block, asked at the call, before the body\n"
    "        state_holder_to_int_required:\n"
)
text = edit_once(text, ANCHOR_GROUP, GROUP + ANCHOR_GROUP, "group before state_holder_to_int_required")

ANCHOR_CALL = (
    "                if: state\\frame\\rooted = 0\n"
    "                    stands := Interpreter\\state_group_holder_same_from_count_present_taken_result_to_int\\filled(state group group same from count present @taken @described_result)\n"
)
NEW_CALL = (
    "                if: state\\frame\\rooted = 0\n"
    "                    if: Interpreter\\state_group_returns_twice_to_int\\twice(state group) != 0\n"
    "                        return: Interpreter\\state_rule_to_int\\refuse(state \"" + WORDS + "\")\n"
    "                    stands := Interpreter\\state_group_holder_same_from_count_present_taken_result_to_int\\filled(state group group same from count present @taken @described_result)\n"
)
text = edit_once(text, ANCHOR_CALL, NEW_CALL, "the filling call in described")

with open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("two-returns interpreter applied: group twice (1 added), check in described before the filling (1 added)")
