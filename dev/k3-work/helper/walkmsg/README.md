# walkmsg: the message of `p := x` names the place (helper, 23 December 2026)

Change: lmx-dev/kernel-3/kernel/walk.lm2, in the `:=` route refusal of statement_once (base 2716ce893, lines 5876-5879): before the refusal,
if the place has an atom name (place_word), state\wanted takes that name, so the message says `place p` and no longer copies the last literal
(`0`) left in state\wanted. A path place keeps its own name (S\link). Patch: walkmsg.patch (3 added lines).

Test expectation: refused_rows_b.lm2 line 66 (the refused_assign_route row) says `the TYPE of the place p`; patch: refused_rows_b_line66.patch.

Checks (tree of 2716ce893 with the change, its own third generation: GENERATIONS EQUAL):
- the kernel's C: the only difference from the base tree is the three new statements and the text-size line (the kernel's source changed by those lines).
- refused_rows_b, every differing row named (variant with each print unconditional): with the change the rows that differ are pointer_field_other
  and refused_same_fields_field; on the base (no change) they are pointer_field_other, refused_assign_route and refused_same_fields_field.
  So the change removes exactly refused_assign_route and adds none.
- pointer_field_other: its expectation is the old `place 0`; the kernel says S\link (the lead corrected this on main).
- refused_same_fields_field: fails on the base too (its expectation is `the conversion table has no route from the TYPE of the initial value to the declared TYPE pa...`); not caused by this change; not yet looked into.
- refused_rows_a, c, e: PASS with the change. refused_rows_f, g: refused by the older prepare_case in the 2716 tree (the Touch closure), not by this change.
