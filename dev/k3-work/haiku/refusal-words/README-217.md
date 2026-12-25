# 217: the parted sentences (apply v4)

Origins: list 220, list (key) 7, list particular 10, own 3, sentence key 178, variable 5.

## Rows changed

- test_expression: `a form is not written yet: (rule word)` -> `(the head goes; the form is printed)`
- test_unreadable: `a form is not written yet: (rule word)` -> `(the head goes; the form is printed)`
- root_block_length: `a form is not written yet: a block of a TYPE as a value` -> `a block of a TYPE as a value`
- refused_path_address_record: `a form is not written yet: path_from_address_of_pointer` -> `A path that starts at the address of a pointer is not written yet.`
- refused_path_address_structure: `a form is not written yet: path_from_address_of_pointer` -> `A path that starts at the address of a pointer is not written yet.`
- refused_code_address: `a form is not written yet: an operation whose operands only a conversion joins` -> `an operation whose operands only a conversion joins`
- pointer_path_other_refused: `a form is not written yet: a pointer place takes a target of its Model's own layout: this one is not told to be one` -> `a pointer place takes a target of its Model's own layout: this one is not told to be one`
- refused_computed_after_call: `a form is not written yet: a computed step after a step that runs` -> `a computed step after a step that runs`
- context_by_address: `a form is not written yet: context_address` -> `The address of a place of the caller's context is not written yet.`
- refused_named_block_several: `a form is not written yet: a named block of several expressions in an operation` -> `a named block of several expressions in an operation`
- refused_named_block_place: `a form is not written yet: a named block with a name that is seen otherwise from the method` -> `a named block with a name that is seen otherwise from the method`
- refused_block_path: `a form is not written yet: a named block with a name that is seen otherwise from the method` -> `a named block with a name that is seen otherwise from the method`
- refused_callback_hidden: `a form is not written yet: method_ref_hidden` -> `A reference to a method that is hidden here is not written yet.`
- nil_explicit: `a form is not written yet: name` -> `A name that is not declared here is not written yet.`
- refused_address_kept: `a form is not written yet: the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:` -> `the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:`
- refused_address_to_c: `a form is not written yet: the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:` -> `the address of a method that needs a place of an owner above is kept, called or given to C, and not handed to a call of a method:`

## Ask arguments changed

- refused_rows_a.lm2: 7
- refused_rows_b.lm2: 4
- refused_rows_c.lm2: 3
- refused_rows_d.lm2: 7
- refused_rows_e.lm2: 1
- refused_rows_f.lm2: 3

## Warnings

- key depth prints 3 texts (its rows are not changed here)
- key square prints 13 texts (its rows are not changed here)
- key declaration prints 2 texts (its rows are not changed here)
- key group_of_many prints 2 texts (its rows are not changed here)
- key sign prints 2 texts (its rows are not changed here)
- key array prints 2 texts (its rows are not changed here)
- refused_rows_c.lm2: 1 ask lines keep the head (not changed here)
- refused_rows_d.lm2: 1 ask lines keep the head (not changed here)

## Problems


## Update 2 (haiku, 25 December 2026, about 15:45): apply v5, the particular sentences

Opus's ruling: no two places say the same with different meaning, and none says only «this operation». apply.py (v5) now gives the ten places below their particular sentence. A place is found by the marker of its condition in the 12 lines above its note, and the closest marker decides (no line numbers, so the rule holds on a later base).

| key | place (condition above the note) | sentence |
|---|---|---|
| square | empty block, `if: length(block) = 0U` | An empty square block [] is not written in this form. |
| square | the block's kind, `if: kind = 0 \|\| status != 0` | The TYPE of this Array is not one the translator writes yet, so its square block is not written in this form. |
| square | the named item's name, `if: declared = 0` | A named item of this square block has no plain name the translator reads (name := [...]); it is not written in this form. |
| square | the single item that is a Structure value | A square block whose item is a Structure value is written only as the reference @Name with one value; this item is not written in this form. |
| square | the item that is not a named pair | Each item of this square block must be a named pair name := [...]; this item is not one such pair. |
| square | the value of a named item that is not a square | The value of each named item of this square block must itself be a square block [...]; this value is not one. |
| square | the square field that is not an index (the TYPE, the extent `[2]`) | A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in this position yet. |
| square | the index whose base names no place, `if: base = 0` | The base of this index base[i] names no place here, so the index is not written yet. |
| square | the axis list whose extent is not a size | An axis list [i, j] needs the extent of each axis as a size; this extent is not one here. |
| array | the suffix operator on a whole Array (`p@`, increment) | A suffix operator (the dereference p@ or an increment) applied to a whole Array is not written yet. |

The two `square [` asks (refused_rows_b:54, refused_rows_c:70) quote the TYPE sentence, the printed line the 217 tool gives for `xs :[2]Model [0 0]` (probe, 25 December, 15:3x).

Not changed (reviewed): declaration, depth, group_of_many, sign, and the other two `array` places (`An operator applied to a whole Array is not written yet.`, x3: their own operator positions; their condition was not re-read in this update, so they keep the sentence they had).

Build: the v5 tree is built in WSL (`/tmp/k3-haiku-217`, generations and then the 125 cases in the background, logs in scratchpad as `gen-217b.log` and `acc-217b.log`). Result to be appended here when the run ends; NOT yet run at the time of this update.

## Result of the v5 run (haiku, 25 December 2026, about 16:09)

Tree: kernel 215 (`fd4d6a9c3`) with apply v5 (main `2d67d29e7`), built in WSL as `/tmp/k3-haiku-217`: the changed kernel files (walk, unit, layout), the refused-rows tests a..g and the table copied from the scratch build of apply v5. Product 2: `/tmp/k3-haiku-217-gen/b/3/lmx`.

- Generations: `GENERATIONS EQUAL` (products 2 and 3 byte-equal). Product 1 (the 215 tool) differs in 2 C lines, as before.
- Acceptance: `125 of 125 PASS`, 0 ran with another exit, 0 known red, 0 refused by the tool. This covers the 105 refused rows (including the 16 table rows set by the script), `refused_rows_a..g` (the 25 ask lines, including the two `square [` lines set to the TYPE sentence), the 13 `context_*` cases, and `walk_check`.
- Logs (scratchpad, WSL run folder `/tmp/k3-coder-haiku-217b`): `gen-217b.log`, `acc-217b.log`, `run-217b.log`.

This closes the 217 item of 25 December for the parted form with the particular sentences. The result is for lay-over over 216 (Opus lays 217 last): the 216 base still has to take apply v5 (and the table, tests and kernel files it writes).

## Result over 216 (haiku, 25 December 2026, about 16:46)

Base: kernel 216 on main, `db1799ad2` (the walk has grown by about 330 lines of others). Patch: apply v5 over that base, `PATCH-216-v5-20261225.diff` in this folder (10 files, repository paths; it applies cleanly to `db1799ad2`, checked through a temporary index). sha256 `b7d6d46f427249bf2846516db4dd5274cf3b07b5a032b08b87972cbae3f7c8e9`; shared as commit `8c6595f74`.

Checks, on the tool 216 (`/home/mtk/k3-tool/lmx`), product 2 of the patched tree:
- Generations: `GENERATIONS EQUAL`.
- Acceptance: `127 of 127 PASS`: the 125 cases of 217, and the two new refusal rows of 216 (`root_scope`, `root_kept`; expected `refused:15`, no words).
- Speed's four interpreter cases (`interpreter_slot_replaced`, `interpreter_method_replaced`, `interpreter_cell_next_turn`, `interpreter_context_next_turn`), their rows in `kernel-3/acceptance-rows-speed-interpreter.tsv`: `4 of 4 PASS`.
- New form notes on 216: none. The `note(state …)` calls are 456 on 215 and on 216; the walk's form notes stay at 423 (apply v5 gives each its sentence). The calls in `reader.lm2` (`Reader\state_list_event_to_int`) and `unit.lm2` (`Unit\arena_refused_word_node_to_int`) are other helpers and do not print the form head.

Logs (scratchpad, `v216/`): `gen-216.log`, `acc-216.log`, `speed-216.log`, `chain-216.log`.
