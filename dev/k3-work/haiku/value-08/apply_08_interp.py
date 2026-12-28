"""apply_08_interp.py (haiku, 28 Dec 2026; opus: an input LEFT OUT at a call whose written value is no number is refused at that call on both roads,
also where the method never reads it: the written value is the call's data (section 56, addendum)).
Usage: python3 -I -B apply_08_interp.py TREE   (edits lmx-dev/kernel-3/kernel/interpreter.lm2 in place: run it on a copy, never on a worktree).

One anchored insertion (asserted to occur once), at the start of described (state_group_same_from_count_to_int), inside `if: state\\frame\\rooted = 0`,
before any other check: for every declaration of the group that is an input left out by the call (its index is at or past count, or its present byte
is 0), the walk's question Walk\\state_cell_to_ref_char_unfit\\words is asked; a non-zero answer is the refusal with those words.
The anchor is the line with its newline and exactly 16 spaces, the same line in main and in join229.
"""
import sys

ROOT = sys.argv[1].rstrip("/")
PATH = ROOT + "/lmx-dev/kernel-3/kernel/interpreter.lm2"

ANCHOR = "\n                if: state\\frame\\rooted = 0\n"
BLOCK = (
    "                    # an input left out at the call whose written value is no number is refused whether the method reads it or not: the written value\n"
    "                    # is the call's data (LMX section 56, addendum; the walk asks the same question at the call)\n"
    "                    unfit_walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)\n"
    "                    if: unfit_walking != 0\n"
    "                        unfit_at :size_t 0U\n"
    "                        unfit_input :size_t 0U\n"
    "                        unfit_cells :@@ (cast: (@@) group\\storage)\n"
    "                        while: unfit_at < length(group)\n"
    "                            if: Printer\\arena_place\\field(arena unfit_cells + unfit_at) = Printer\\field\\declaration\n"
    "                                left_out :int (cast: (int) (unfit_input >= count || (present != 0 && present[unfit_input] = 0)))\n"
    "                                if: left_out != 0\n"
    "                                    unfit_words :@char Walk\\state_cell_to_ref_char_unfit\\words(unfit_walking unfit_cells + unfit_at)\n"
    "                                    if: unfit_words != 0\n"
    "                                        return: Interpreter\\state_rule_to_int\\refuse(state unfit_words)\n"
    "                                unfit_input := unfit_input + 1U\n"
    "                            unfit_at := unfit_at + 1U\n"
)

with open(PATH, encoding="utf-8", newline="") as f:
    text = f.read()
n = text.count(ANCHOR)
assert n == 1, "anchor occurs %d times, must be once" % n
text = text.replace(ANCHOR, ANCHOR + BLOCK)
with open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("value-08 interpreter applied: left-out inputs asked at the call, same words (1 insertion, %d lines)" % BLOCK.count("\n"))
