# void-value (mac-sonnet, 26 December 2026): for opus, 222

`python3 apply.py KERNELFOLDER` over 221 (18faae8e54). walk.lm2, layout.lm2, interpreter.lm2. One script, by anchors.

The rule (opus, by fable_pc): a called body is CODE; `return: TYPE` there returns, a TYPE word is no number.

- `return: int` in a body whose group describes no result returns and gives no value, what follows does not run. The translator dropped that line as a
  description wherever a statement of the body named a path (`G\n := 9`): any such cell counted as a method the Structure holds. Only a member that is
  a method counts now. The interpreter refused the same statement call («a return: with a value where the group describes no result»).
- A call that gives no value, taken as a value (`return: G\nested()`, an initial value, an assignment, a condition, a method that says
  `return: void`), was written as C and failed there. The translator refuses it by words, 11: «a call that gives no value is used as a value NAME».
- `return: int` in a body whose group describes int: 11 «a return of a TYPE word is no value int» (the translator had it; the interpreter gave a
  number nobody wrote and refuses now). For a result `lmx` the word is the TYPE's description, as before.

Rows: `ACCEPTANCE-ROWS.tsv` (three, exit 0).

`fix.py KERNELFOLDER` goes from the first version (b30612f6f6) to this one; `apply.py` is the whole of this one. Two mends: the method of a call is told
by its name instead of a cleared `state\callee` (that moved the order of the methods in the C), and a call says nothing of its own where the method
called returns a value, so the refusal at that `return:` speaks first, as before (refused_rows_c).

The first version over 221 with type-pointer and one-line-body: generations equal, interpreter_check 0, 38/38, 148 of 150 rows (refused_rows_c by that
version's words, refused_type_pointer_array 15 -> 0 by type-pointer), own count 161/31/20. This version: the translator's cases checked by a tool built
from it (the author's row says the old words again); the three rows and the kernel's C compare were still waiting for a run window.

## Over 222 (80b4601155): `fix2.py`

222 holds the first mark, a flag: the first walk of a node takes it, so a call through a path, walked again, was refused and the translator went round
the refusal (1461 times over the kernel), which moved the order of the methods in the C. `fix2.py` keeps the node of the statement instead, at all four
places that write one. Checked over 222: no refusal while the kernel is translated, return_type_word, refused_no_result,
interpreter_return_type_word and refused_rows_c all pass.

