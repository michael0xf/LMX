# 217: the parted sentences (apply v4)

Origins: list 230, list (key) 7, own 3, sentence key 178, variable 5.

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
- refused_rows_b.lm2: 3
- refused_rows_c.lm2: 2
- refused_rows_d.lm2: 7
- refused_rows_e.lm2: 1
- refused_rows_f.lm2: 3

## Warnings

- key depth prints 3 texts (its rows are not changed here)
- key square prints 7 texts (its rows are not changed here)
- key declaration prints 2 texts (its rows are not changed here)
- key group_of_many prints 2 texts (its rows are not changed here)
- key sign prints 2 texts (its rows are not changed here)
- key array prints 2 texts (its rows are not changed here)
- refused_rows_b.lm2: 1 ask lines keep the head (not changed here)
- refused_rows_c.lm2: 2 ask lines keep the head (not changed here)
- refused_rows_d.lm2: 1 ask lines keep the head (not changed here)

## Problems


## Result of the 217 run (haiku, 25 December 2026, about 15:30)

Tree: kernel 215 (`fd4d6a9c3`) with apply v4 (main `6433f2329`), built in WSL as `/tmp/k3-haiku-217`; product 2 = `/tmp/k3-haiku-217-gen/b/3/lmx`.

- Generations: `GENERATIONS EQUAL` (products 2 and 3 byte-equal). Product 1 (the 215 tool) differs in 2 C lines, expected: the translator writes new text for the changed notes.
- Acceptance: 125 cases (105 refused rows, `refused_rows_a..g` (7 cases), `context_*` (13), `walk_check`): 123 PASS, 2 FAIL.
  - All 105 refused rows PASS, including the 16 table rows changed by this script (14 by the printed text, 2 rule-word rows: `test_expression`, `test_unreadable`).
  - All 13 `context_*` PASS; `walk_check` PASS.
  - FAIL `refused_rows_b` (first row that differs: `refused_structure_zeros`, ask at line 54, expected `a form is not written yet: square [`).
  - FAIL `refused_rows_c` (first row that differs: `refused_structure_array`, ask at line 70, same expectation).

Open (not changed, as Opus asked): the two expectations quote the key `square`, which prints one of seven texts. Both embedded programs are the same shape, `xs :[2]Model [0 0]` (an Array of Structures with a square block of numbers). Their path is `state_slot_indent_text_to_int > array_block`. Two candidate texts there:
- A `An Array written as a square block is not written in this form.` (the `kind = 0 || status != 0` branch, before the item loop);
- B `A square region used to construct an Array is not written in this form.` (the item loop: the first item is not a `name := value` frame).
Which one fires depends on what `classify` gives for the head `[2]Model` (walk.lm2 classify, line about 4563). To be decided by a probe with each candidate, then the two ask lines take the sentence that the probe prints.

Known limits of this script (kept for 216):
- Keys with two or more texts (depth 3, square 7, declaration 2, group_of_many 2, sign 2, array 2) are not changed by the script; their table rows are reported, and their ask lines are left as they are (only `square` has ask lines of its own: the two above).
- The warnings count the head in comment prose too; the real count of ask lines that keep the head is the two `square` lines.
- Kernel text growth: walk +25 lines (2 in the note definition: the parameter and the body; 23 bookkeeping lines for saves, restores and resets of form_sentence), unit +5 (4 resets and 1 more line in the print), layout +2 (comment and field).
