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
