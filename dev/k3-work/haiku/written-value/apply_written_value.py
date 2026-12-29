r"""apply_written_value.py (haiku, 28 Dec 2026, v4; opus: the written value of a declaration is ONE method's answer: the cells of `name :T value`
from the third on, without marks, comments and skips; exactly one value cell is the value, any other count is 0. A mark behind the value stays in
the declaration (LMX_grammar 2.8.1). The builder keeps the record in the place of the written literal, inside the declaration (its own change, in
builder.lm2 settled and its count); the walk and the interpreter then find that record through this one method and go on as with `a := v`
(the place is the value), with no branch by TYPE and no text written by the walk.

Usage: python3 -I -B apply_written_value.py TREE
  TREE is a COPY of the join229 tree that already has apply_decl_value.py applied (its interpreter.lm2). Never run it on a worktree.
Both files are edited in memory first; nothing is written unless every anchor occurs exactly once.

1. walk.lm2: group arena_declared_value_to_ref_lmx (method value:), before state_cell_to_ref_char_unfit.
2. walk.lm2 graph_place, the declaration branch: where the one value cell is a record, the owner becomes the declaration and the leaf its record
   (the same moves as the `:=` branch above it); any other value keeps the refusal `the field is a declaration that is not one record`.
3. interpreter.lm2: the value case of apply_decl_value.py asks the method; a literal or a record is the operand.
"""
import sys

ROOT = sys.argv[1].rstrip("/")
WALK = ROOT + "/lmx-dev/kernel-3/kernel/walk.lm2"
INTERP = ROOT + "/lmx-dev/kernel-3/kernel/interpreter.lm2"


def once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


GROUP = (
    "        # THE WRITTEN VALUE OF A DECLARATION (opus, 28 December): the cells of `name :T value` from the third on, without marks, comments and skips, are\n"
    "        # the value; exactly one value cell is the value (its address), any other count is 0. A mark behind the value stays in the declaration\n"
    "        # (LMX_grammar 2.8.1). The walk and the interpreter ask this one method.\n"
    "        arena_declared_value_to_ref_lmx:\n"
    "            arena :@KernelArena\n"
    "            declared :@KernelLmx\n"
    "            return: @@\n"
    "            value:\n"
    "                if: declared = 0 || length(declared) < 3U\n"
    "                    return: 0\n"
    "                cells :@@ (cast: (@@) declared\\storage)\n"
    "                found :@@ 0\n"
    "                count :size_t 0U\n"
    "                at :size_t 2U\n"
    "                while: at < length(declared)\n"
    "                    field :int Printer\\arena_place\\field(arena cells + at)\n"
    "                    if: field != Printer\\field\\comment && field != Printer\\field\\skip && field != Printer\\field\\mark && field != Printer\\field\\disabled_mark\n"
    "                        found := cells + at\n"
    "                        count := count + 1U\n"
    "                    at := at + 1U\n"
    "                if: count != 1U\n"
    "                    return: 0\n"
    "                return: found\n"
    "        ---\n"
)

WALK_DECL_REFUSAL = (
    "                    return: Walk\\state_form_to_int\\note(state \"the field is a declaration that is not one record\" 0)\n"
    "                if: place_type = 0 && place_text = 0\n"
)
WALK_DECL_RECORD = (
    "                    # the one value cell of the declaration is a record where the builder kept it in the place of the written literal (opus, 28 December):\n"
    "                    # the place is that record, as with `a := v` above: the owner is the declaration, the leaf its record; no text is written here\n"
    "                    written :@@ Walk\\arena_declared_value_to_ref_lmx\\value(arena (cast: (@KernelLmx) leaf@))\n"
    "                    if: written = 0 || Printer\\arena_place\\field(arena written) != Printer\\field\\record || Records\\value\\type_of((cast: (@byte) written@)) = Types\\arena_to_ref_lmx\\structure(arena)\n"
    "                        return: Walk\\state_form_to_int\\note(state \"the field is a declaration that is not one record\" 0)\n"
    "                    owner := (cast: (@KernelLmx) leaf@)\n"
    "                    leaf := written\n"
    "                if: place_type = 0 && place_text = 0\n"
)

OLD_LITERAL = (
    "                    declared :int Interpreter\\state_declaration_block_to_int\\is_value(state within)\n"
    "                    if: declared != 0 && Printer\\arena_place\\field(arena cells + 2U) = Printer\\field\\literal\n"
    "                        one := cells + 2U\n"
    "                        return: one\n"
)
NEW_VALUE = (
    "                    declared :int Interpreter\\state_declaration_block_to_int\\is_value(state within)\n"
    "                    if: declared != 0\n"
    "                        written :@@ Walk\\arena_declared_value_to_ref_lmx\\value(arena within)\n"
    "                        if: written != 0 && (Printer\\arena_place\\field(arena written) = Printer\\field\\literal || Printer\\arena_place\\field(arena written) = Printer\\field\\record)\n"
    "                            return: written\n"
)


def main():
    with open(WALK, encoding="utf-8", newline="") as f:
        walk = f.read()
    with open(INTERP, encoding="utf-8", newline="") as f:
        interp = f.read()
    walk = once(walk, "        state_cell_to_ref_char_unfit:\n", GROUP + "        state_cell_to_ref_char_unfit:\n", "walk: group before state_cell_to_ref_char_unfit")
    walk = once(walk, WALK_DECL_REFUSAL, WALK_DECL_RECORD, "walk: the declaration branch takes the record of its one value cell")
    interp = once(interp, OLD_LITERAL, NEW_VALUE, "interpreter: the value case asks the method")
    with open(WALK, "w", encoding="utf-8", newline="") as f:
        f.write(walk)
    with open(INTERP, "w", encoding="utf-8", newline="") as f:
        f.write(interp)
    print("written-value v4 applied: walk (group arena_declared_value_to_ref_lmx; the declaration's record is the place, as with a := v), interpreter (the value case asks it)")


main()
