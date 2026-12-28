"""apply_08.py (haiku, 28 Dec 2026; opus: `value :int 08` in a field that nobody reads is taken; it must stop the build with the same words, as
a method's number does (LMX_semantics :64: an error that prevents recording a final primitive stops the build).
Usage: python3 -I -B apply_08.py TREE   (edits lmx-dev/kernel-3/kernel/walk.lm2 in place: run it on a copy, never on a worktree).

The change, one anchored replacement (asserted to occur once):
  walk.lm2, the call that leaves an input out (state_..._formal, `if: refused_read != 0`): today the words are said only when the method reads the
  input (read_at_all); an unread input is passed as 0 and the program runs. Now the words are said whenever the left-out input is a field whose written
  number is no number. The read-side question (state_cell_to_ref_char_unfit) is the same; only the condition on the read goes.
"""
import sys

ROOT = sys.argv[1].rstrip("/")
REL = "lmx-dev/kernel-3/kernel/walk.lm2"
PATH = ROOT + "/" + REL

OLD = (
    "                            if: refused_read != 0\n"
    "                                kept_reads_group :@KernelLmx state\\group\n"
    "                                state\\group := group\n"
    "                                refused_spelling :@KernelLmx state\\wanted\n"
    "                                read_at_all :int Walk\\state_method_reads_to_int\\method(state saved formal_name)\n"
    "                                state\\group := kept_reads_group\n"
    "                                if: read_at_all != 0\n"
    "                                    state\\wanted := refused_spelling\n"
    "                                    return: Walk\\state_rule_to_int\\refuse(state refused_read)\n"
    "                                if: LowerOut\\text_char_to_int\\put(text '0') != 0\n"
    "                                    return: 2\n"
    "                                at := at + 1U\n"
    "                                continue\n"
)
NEW = (
    "                            if: refused_read != 0\n"
    "                                # the written number of a left-out input is no number whether the method reads it or not: the builder records the\n"
    "                                # leaf of a field (LMX_semantics :64), so the build stops with the words of the read (opus, 28 December)\n"
    "                                return: Walk\\state_rule_to_int\\refuse(state refused_read)\n"
)

with open(PATH, encoding="utf-8", newline="") as f:
    text = f.read()
n = text.count(OLD)
assert n == 1, "anchor occurs %d times, must be once" % n
text = text.replace(OLD, NEW)
with open(PATH, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("value-08 applied: walk.lm2 left-out input refused whether read or not (1 replacement)")
