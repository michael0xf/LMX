# Names that are system TYPE words (long, short, signed), 24 December 2026

Helper, for the lead. Proof base: main `a7bdfaeef` (BASE). Between it and main `94a68c2e2` no file of `lmx-dev/kernel-3/kernel` changed, so the proof holds for that head.

## The rule applied

A name that C spells as a system TYPE (`long`, `short`, `signed`, `int`, …) is written by the walk as a name where it names a place, in backquotes, because L1 reads an unquoted system TYPE word as a TYPE. The printer spells such a name by the C99 rule (`lmw_` prefix). Where no place of the scope declares the word, it is the TYPE it spells, as before (`sizeof(int)`, casts, `[]int`).

## What changed

- `lower_text.lm2`: `text_name_to_int` writes a name in backquotes when `L1Text\ctype` takes it as a system TYPE; `text_name_bytes_to_int` is the bytes form.
- `walk.lm2`: the writes of declared places and declarations use it (about fifty sites); the header line of a method input writes a TYPE-word name in backquotes (`state_holder_text_to_int\own`); a TYPE literal that a place of the scope declares is written as that place (`spelled`, through `named`); a formal of a method in the flat route is written by its name in backquotes at step zero (`spot`); a local with a literal value, `long :int 3`, is written with its name in backquotes (`statement_once`, the record branch). The refusals `state_label_to_int\word` (four blocks) and that method are removed.
- `l1_text.lm2`, `l1_emit_decl.lm2`, `l1_emit_expr.lm2`, `l1_emit_stmt.lm2`: the printer takes the C99 rule for a backquoted name (`lmw_long`), and the operand and head writers strip the backquotes.
- Already on main from `420db3690` (not repeated here): the first-byte checks in `text.lm2`, `l1_text.lm2` and `native_thunks.lm2`.

## Proof on `a7bdfaeef`

- Generations: the base's and the new tool's generations are `GENERATIONS EQUAL`.
- Kernel: the new tool translates `lmx-dev/kernel-3` byte for byte as the base tool does: `lmx.c` 3862451 bytes for both, `lmx.lmx` and `lmx.build` equal.
- Ten programs of the acceptance set (`base`, `physical`, `names`, `lexer`, `literal_typed`, `printer`, `arrays`, `places`, `forms`, `l1_text`): the program parts are identical in 10 of 10.
- Thirteen cases with the new tool: 12 PASS. The base tool on `037234a66` (the same kernel) passes 2 of the ten (`type_array_element`, `v_longer`) and refuses the rest with the rules of the TYPE words.

| case | new tool | base tool |
| --- | --- | --- |
| book_example_103 (`short` as an Array name) | PASS | refused (reserved word of C99) |
| type_word_names (input `long`, local `signed`, Array `short`, named actual) | PASS | refused (no TYPE text for an input) |
| type_body_reads (`long` read in a body) | PASS | refused |
| type_return_and_named (local `long`, named input `signed`) | PASS | refused |
| type_array_element | PASS | PASS |
| type_array_formal (formal `signed` Array) | PASS | refused |
| type_formal_condition, _argument, _local (three new) | PASS | not run |
| v_long, v_short, v_longer (variants) | PASS | refused, refused, PASS |
| type_method_name (a method named `long`) | refused: form not written yet (`call_method long`) | refused |

## Not done

- A method named as a TYPE word (`type_method_name`): the walk refuses it with `call_method`. It is not in the cases the lead listed. It stays a refusal.
- Writes that stay raw on purpose: a name that no declaration has (a TYPE in `sizeof`, casts, `[]int`), prefixed names (`lm_…`, `lm_in_…`), C names and string literals.

## Share

- Changed: `kernel-3/kernel/walk.lm2`, `l1_text.lm2`, `l1_emit_decl.lm2`, `l1_emit_expr.lm2`, `l1_emit_stmt.lm2`, `lower_text.lm2`.
- Tests: `book_example_103`, `type_word_names`, `type_body_reads`, `type_array_element`, `type_array_formal`, `type_return_and_named`, `type_formal_condition`, `type_formal_argument`, `type_formal_local`, and `type_method_name` (a known refusal, kept on purpose).
- Removed from this folder: the 18 stale copies under `kernel-3/lmx-dev/`, and `kernel-3/kernel/text.lm2` and `native_thunks.lm2` (both equal to main).
- The draft `NOT-COMPARED-35-20261222.md` is moved to `run/hold/` (it is not part of the share).
