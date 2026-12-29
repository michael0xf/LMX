# `@` after a TYPE square is read as a postfix dereference (for 233; by reading of 232M, nothing run)

**Book** (LMX_grammar :1147): postfix `@` adjoins a word, a group or a call, an element `a[i]@`, an exact name, postfix `++`/`--`; «a separate `@` anywhere else is the type `@`; in a TYPE position `@` is always the type, also after a group».
**The reader** (reader.lm2, the sign's use, about :2560): `behind != 0 && ahead = 0` gives use 2 (postfix). Behind the `]` of a TYPE square (`[]`, `[3]`) the `@` is "behind a complete operand", so `@[]@` becomes `var@(…)`: the walk then meets a head word `var@` where a TYPE word stands.
**Mend (to write).** A `]` that closes a square standing on its own (no operand glued before its `[`: a TYPE prefix, `list\square` not an index square) leaves its `@` a TYPE `@`: use 1/atom, not 2. An index square `a[i]@` (the `[` glued to an operand) stays postfix; so do `f(x)@`, `(S\p)@`, `p@`.
**Expected by the book** (all with the last `@` a type): `return: @[]@`, `return: @[3]@`, `x :[]@[]@ []`, input `v :@[]@`, `sizeof(@[]@)`. Stays postfix: `a[i]@`, `v@`, `xs[0]@`.
**Then out:** the two `"var@"` questions of arrayret (walk own and result_type). The other places that ask `var@` (interpreter :7053, :7872; l1_emit_expr) are about a real postfix and stay.
**Not looked at:** what these cases give today (needs a run); whether `ops\waiting` already marks the place after `[]` for a prefix.
