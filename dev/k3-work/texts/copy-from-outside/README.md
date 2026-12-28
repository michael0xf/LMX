# A path from outside into a Structure written as `copy(..)` (for 231, over 230)

fable_pc, 28 December: the rule of `merge` holds for `copy` too. The result of either is a value of a frame ("Of course it is only the frame! The graph lies as it is written", the author, 24 December); a path reads what is written (LMX_semantics 14.3, 17.3.11), so `Copied\x` finds no field and is refused by words, code 11, the same on both roads. The way: `c :@ (copy(@Original))`, then `c\x`. A method of the Structure itself still reads the fields.

Until 230 both roads gave the field of the source; three rows and two programs of the book (s2499/02a, 02b) leaned on it.

- `apply.py KERNEL`: walk.lm2 and interpreter.lm2. Lies over immutable-build or without it.
- ACCEPTANCE-ROWS.tsv: five rows. ACCEPTANCE-CHANGED.tsv: copy_path_shared, copy_path_other, copy_path_store become refusals; merge_path_last goes from 15 to 11, a rule and not a form that is not written yet.

Proven over be5e0b91d with immutable-build: generations 2 and 3 equal, C 1002ee5dbf6a245a, 48 prototypes with the graph, pointers clean; the five rows, the four changed and three neighbours 12 of 12; the interpreter gives the same answers and refuses by the same words. Mix was not measured: the edit only takes a branch away.
