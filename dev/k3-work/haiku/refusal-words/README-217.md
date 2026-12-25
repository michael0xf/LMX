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
- refused_rows_b.lm2: 4
- refused_rows_c.lm2: 3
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
- refused_rows_c.lm2: 1 ask lines keep the head (not changed here)
- refused_rows_d.lm2: 1 ask lines keep the head (not changed here)

## Problems


## Update (haiku, 25 December 2026, about 15:35): the two `square [` lines, and the look over the sentences

1. The two `square [` acceptance lines (refused_rows_b:54, refused_rows_c:70) are now set by apply.py to the line that the 217 tool prints for the program `xs :[2]Model [0 0]` (checked by the tool alone, product 2, at 15:3x):
   `A square operation (indexing or an axis list) in this position is not written yet. [` then `in RefusedStructureZeros\run`.
   That line is the sentence of the TYPE place: the walk's square field that is not an index (walk, the note of `state_slot_out_to_int`, the square field branch; the wanted name does not end with `[`). The two programs therefore do not reach the array-block sentences A and B at all.
   Consequence: the 125-case result of the run (123 PASS, two FAIL) is expected to become 125 PASS on a rebuilt tree, because only these two expectations differed. NOT yet run: the rebuild and the acceptance follow after 16:00.

2. The look over the keys with several sentences (the printed texts in REPORT-217-notes.tsv):
   - declaration (2): `This single declaration is not written yet in this position.` / `A declaration written as a value in this position is not written yet.` — each names its own place. Kept.
   - depth (3): `Internal limit: ... has no room here`, `The depth modifier (depth:) of a path is not written in this position.`, `A depth or index path that names no place of the graph is not written yet.` — each is particular. Kept.
   - group_of_many (2): `A group that holds several values here is not written yet.` / `A group of several parts used where one operand is expected is not written yet.` — distinct; kept.
   - sign (2): `... in an expression ...` / `... in a prefix or suffix position ...` — the position is what differs; kept.
   - array (2): `An operator applied to a whole Array is not written yet.` (x3) and `This Array operation is not written yet.` (line 13091) — the last is generic: PROPOSAL, read its condition at 13091 before the text is chosen. Not applied.
   - square (7): PROPOSALS, not applied (each draft needs the condition read above the call and a rebuild):
     * the TYPE place (the line above): `A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in this position yet.`
     * A, the empty block (`length(block) = 0`): `An empty square block [] is not written as a value here yet.`
     * A, the kind branch (`kind = 0 || status != 0`): `The TYPE of this Array is not one the translator writes yet, so its square block is not written in this form.`
     * B, the item loop (an item that is not a `name := value` pair): `A square block whose items are not named pairs (name := value) is not written as an Array's value yet.`
     Opus's example «an Array of Structures cannot be filled from a list of numbers yet: write the Structures one by one» belongs to the Array-of-Structures case AFTER the TYPE is accepted; the program `xs :[2]Model [0 0]` is refused at the TYPE first, so this example is not the text of its place.

3. Not done before 16:00: the proposals of (2) are not applied (their rebuild and acceptance are after 16:00); apply.py changes the two asks only.
