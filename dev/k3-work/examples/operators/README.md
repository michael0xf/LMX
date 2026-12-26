# User operations (opus, 26 December; astra s0618), for 223 or 224

The plan opus approved, in this order: registrations, then two-sided forms, then the attached unary form.

- Step 1, `apply_1.py` over 18faae8e54: the block `sys.operators:` is a description for the translator, nothing of it runs (before, its records were calls of the code of the root). Both roads. Not run yet. `programs/op_registered_call.lm2`: 84.
- Registration by the address of the method (LMX_semantics :623), read by the same walk over the graph before bodies are grouped; the block may stand below the use.
- The operation is known by the address a name or a path leads to, one way for every spelling. First rows: `200 Percent\addPercent 5 * 2` = 420, `Percent\addPercent(200 5)` = 210, `200 Percent\addPercent (5 * 2)` = 220; `-8 P 2` is `-(8 P 2)`.
- `a P b Q c` is `(a P b) Q c`, left to right (fable_pc, WALK-NOTES section 62; LMX_semantics :540, :551, :621): a registered row takes `rightward` 0 in `operations.lm2`. No temporary refusal. A library line: `tests/generic_operations.lmx:54` `start then literal(xs) then end`.
- A form of a side that is not registered is refused by words; an omitted side is `nil` and unsupplied for `required` (:648).
- Step 3 edits `reader.lm2` at the separator checks; mac-sonnet has an edit of `[]@[]char` there, not started: who comes first writes the other.
- Not decided, ask when a row needs it: a unary own form beside a two-sided one (`` `p`a Q b ``); `->`, both a built-in row (priority 100) and the library's first registration.

Note for step 2: the Reader groups the built-in operations before any registration is known, so `200 P 5 * 2` arrives as the neighbour fields `200`, `P`, `*(5 2)`. The grouper of the walk and of the interpreter has to take the nearest operand out of a built-in tree beside `P` (through binary and prefix operations, not through parentheses, `@`, `x@`, a call, an index or a path), without rewriting the source graph.

## State, 26 December

Step 1 does not pass: with a method with inputs held by address in DATA the translator says «every method is walked» (the Writer has no text of the graph to compare) and then writes a shape of a library method whose TYPE `Calls_Host` the unit does not declare: refusal 11 at `lm_shape_30`. Not about `sys.operators`: `programs/address_of_method_in_data.lm2` (a plain block) does the same, on both roads. `template :lmx` alone passes (84).
