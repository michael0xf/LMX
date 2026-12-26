# Section 7.7, form 3: rows written before the code (opus, 25 December)

Astra s1242/05a, 05b, 06a, 06b, the iterator of 7.7.1 (demo 12, position 3 -> 123), the recursion of fable_pc condition 1 (12), the twin with the declaration written where step() stood, and the refusal of condition 3 (a declaration of another name than the receiver reads). Not to be laid in the acceptance until the form is written.

## The interpreter (way B): `apply_b.py`, over 05ae3c39d2

A held declaration that a method runs declares its place in that method's frame (its value computed where it is written); a second run writes the same place; the pieces the method runs see it (the body of 7.7.1); `parent` of the held declaration is the Structure where it is written; `step :@` takes a held declaration as `@: step` does. `interpreter_deferred.lm2` asks all seven programs of this folder: 2, 1, 4, 1, 123, 12, 1. Checked on macOS: generations 2 and 3 equal, the case and 72 rows of the interpreter and the pieces pass. Linux not run.

The translator (way A) is not written yet; its rows are `ACCEPTANCE-ROWS.tsv`.

## The translator, step 1: `apply_a.py`, over 219 (7c4fa9e4ae)

`step :@` is the input `@: step` declares and takes a held declaration, when it is called too. With it the translator gives the iterator of 7.7.1 123, `06a` 4, `06b` 1, the twin 1 (rows `ACCEPTANCE-ROWS-POINTER.tsv`); 77 rows pass, generations equal, macOS. Still refused: `parent(step)` of a held declaration (`05a`, `05b`), and a receiver that reads the declared name (the recursion, the refusal of condition 3): that is the variant of the method, not written. The iterator keeps `item` in the frame of the method that writes the call, not of the receiver (condition 5): the answers are the same, the place is mended with the variant.

## The translator, step 2: `apply_held.py`, over 220 (700447ced0), for 221

A receiver that reads a name its call declares, and that it does not see otherwise, is written once for each such name and TYPE (key in the list of the reached: byte 1, TYPE word, byte 1, name; C name `lmh_<TYPE>_<name>_`); the place stands in the caller's frame and its address is the last actual `@lm_it<N>`, so each activation of the receiver has its own (the caller declares it where the call stands). Translator: recursion 12, `05a` and `05b` without the check of `parent(step)` 2 and 1, iterator 123, `06a` 4, `06b` 1, twin 1. `parent` of what an `@:` input holds is refused by words (it gave no C before: `step->parent` of a `void *`). Rows: `ACCEPTANCE-ROWS-HELD.tsv`; they replace the rows of `ACCEPTANCE-ROWS.tsv` for `deferred_recursion`, `deferred_read`, `deferred_read_once`, `deferred_other_name`. The tests `deferred_read*.lm2` here differ from those in `lmx-dev/kernel-3/tests/`: `import: @layout` stands in `Keep`, and two twins `*_held.lm2` are new.

Checked on macOS: generations 2 and 3 equal, 118 rows pass, the C of the unpatched kernel differs only by the mark. Linux not run.

Not written: `parent(step)` of a held declaration (`05a`, `05b`); the call through a reference with a signature (form 4); a receiver that passes `step` on to a method that reads the name; (the refusal of another name is mended, below).

### The refusal at the call (opus, 26 December), and over the join of 221

A declaration of another name handed to a method that reads an undeclared one is refused as a rule (11): «The call of read hands a declaration of other, and the method reads a name that is declared nowhere: item in run». `apply_held.py` is laid the same over 220 and over `opus/join221/kernel.patch` with mac-sonnet's three parts (one anchor of the call step moved there). Over 220: 118 rows, generations equal. Over the join: `deferred_*`, `piece_call`, `interpreter_deferred`, `interpreter_throws` and the rows of the three parts, 16 of 16 (one row has no words and is right by its number), generations equal. The row `interpreter_throws` stands in `mac-sonnet/books-throws/`, not yet in the table. macOS; Linux not run.

## `parent` of a held declaration, and of any piece: `apply_parent.py`, over 18faae8e54 and `apply_held.py`

The record of a piece carries `home`, the Structure the piece is written in (the interpreter's: the call, or the pair `label := piece`), where the receiver names the input as a value; the words of the refusal at the call are cleared at each method. Rows `ACCEPTANCE-ROWS-PARENT.tsv` (05a → 2, 05b → 1, length 1, with a label 2, a piece of code 1, a sibling called by its bare name 1). Probes by both roads pass; the full check is queued. Not yet: `step` handed on to a method that reads its name.
