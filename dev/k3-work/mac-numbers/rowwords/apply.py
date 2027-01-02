"""The refusals that said «not interpreted yet» or «not written yet» where the book has a rule (opus, 2 January), over the 234 tree.

1. The interpreter: an index that needs an unwritten extent says the translator's words (ARRAY_STORAGE.en.md: no factorization is chosen).
2. The interpreter: a written list given to one element of an Array of pointers is refused as for any Array (a single index is linear,
   LMX_semantics :2189): the test of a pointer element is gone from the condition of listlinks.
3. The translator: the same refusal for an Array of one axis whose element is a number or a pointer (listlinks asked it of several axes
   only), so `u[1] := [...]` no longer falls to the walk of a scalar («A square that is not an index…»).
4. The translator: a written list is no longer typed as one value when a declaration asks its route (a note left there hid the rule).

    python3 apply.py <tree>          (tree/lmx-dev/kernel-3/kernel; over base234/234dm, which has listlinks)
"""

import pathlib
import sys

kernel = pathlib.Path(sys.argv[1]) / "lmx-dev" / "kernel-3" / "kernel"


def edit(path, old, new, count=1):
    text = path.read_text()
    if text.count(old) == 0 and text.count(new) >= count:
        return  # the tree says it already (234hn has both of the interpreter's)
    assert text.count(old) == count, (path.name, text.count(old), old)
    path.write_text(text.replace(old, new))


interp = kernel / "interpreter.lm2"
RULE = ('An index of this Array needs an extent that its TYPE does not write, and its length cannot tell it: write the extent, or take '
        "the Array by a pointer (@[][]T), whose strides are the target's (LMX_semantics :2189).")
edit(interp, 'refuse(state "an index of an Array whose inner extent is open is not interpreted yet")', 'refuse(state "' + RULE + '")', 3)
edit(interp, ' && Interpreter\\state_type_to_ref_lmx\\element(state of_record) = 0 && Interpreter\\state_type_to_int\\pointered(state of_record) = 0\n',
     ' && Interpreter\\state_type_to_ref_lmx\\element(state of_record) = 0\n')

walk = kernel / "walk.lm2"
old = "several := (cast: (int) (length((cast: (@KernelLmx) (one_fields\\axes)@)) > 1U))\n"
text = walk.read_text()
assert text.count(old) == 1, text.count(old)
indent = text.index(old) - (text.rfind("\n", 0, text.index(old)) + 1)
new = ("one_element :@KernelLmx (cast: (@KernelLmx) (one_fields\\target)@)\n" + " " * indent +
       "several := (cast: (int) (length((cast: (@KernelLmx) (one_fields\\axes)@)) > 1U || Walk\\arena_type_to_int\\number(arena one_element) != 0 "
       "|| Walk\\arena_type_to_int\\pointer(arena one_element) != 0 || one_element = Types\\arena_to_ref_lmx\\lmx_pointer(arena)))\n")
text = text.replace(old, new)

# 4. a written list typed as a scalar leaves a note «not written» behind, which then stands in place of a later refusal by a rule (the
# first one met is kept): `t :[][3]@ [[@A …]]` with a later `t[1] := [...]` said «A square that is not an index…» with 15
typed = "                shown :@WalkType Walk\\state_to_ref_type\\cell(state)\n                if: shown = 0\n                    return: 1\n"
start = text.index("            routed_into:\n", text.index("        state_route_into_to_int:\n"))
at = text.index(typed, start)
assert at < text.index("\n        state_", start), "not in routed_into"
text = text[:at] + ("                # a written list is not typed as one value: its writer asks its items itself\n"
                    "                if: Printer\\arena_place\\field(arena value) = Printer\\field\\square\n"
                    "                    list_head :@KernelLmx Names\\arena_slot\\lookup(arena value)\n"
                    "                    if: list_head = 0 || length(list_head) < 2U\n"
                    "                        return: 1\n") + text[at:]
walk.write_text(text)
print("the three «not yet» refusals of one index and of an open axis say the rule")
