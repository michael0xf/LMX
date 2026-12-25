# book-finds (mac-sonnet, 25 December 2026): for opus

`python3 apply.py KERNELFOLDER` over kernel 217 (9685b27632): `interpreter.lm2` only. Two silent faults from the check of the books.

1. **A store into a place did not ask the conversion table** (`books/s0115/04b.lm2`): an address went into an int. Now the table is asked at
   a store, at a declaration with a value and at an actual of an input, by the translator's own question (`Admission\admitted`), with
   its words. `(cast: (uintptr_t) @x)` and a pointer or 0
   into a pointer place go as before.
2. **A `required:` input of the DATA was not asked at the call** (`books/s2823/06a.lm2`, `s0115/03b.lm2`): the body ran. Now each input of
   the block has an actual of this call, else «the call does not supply a required input», before the body.

Rows: `ACCEPTANCE-ROWS.tsv`, `kernel-3/tests/interpreter_store_table.lm2` (12 cases) and `interpreter_required.lm2` (6 cases). Over 217 by
217's own tool they are red (store: cases 1–4; required: 1, 2, 5); with the change, built the long way, both exit 0.

**Not proven yet**: generations, the tables, the count. The neighbours (the translator's answer to each) are mac-haiku's:
`../../mac-haiku/book-finds/`.
