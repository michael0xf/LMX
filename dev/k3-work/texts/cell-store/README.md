# cell-store: a cell of a Structure by its number (mac-opus, 25 December 2026; over 214, 94b9d978d, after ../entries-handed)

`box[1]` with `box :lmx @Box`, and `Box[1]` by the Structure's name, are the SLOT: the read gives the address it holds, the store puts one. A step by NAME reaches the record, its value; a step by INDEX reaches the slot.

**Why** (fable_pc, 25 December, by the author's words of 1 and 25 December and the book): 13.7 «`struct[5] := @newField` replaces the address stored in a slot»; 15.1.1 «A Structure serves as a sequence of `@` entries through ordinary length and indexing»; 14.1.1. The parent of what is stored stays, and no name moves. A value is read through a typed place: `second :@int (cast: (@int) g[1])`, `second@`.

**Before**: the translator wrote C that did not build for the first and refused the second («name Box»); the interpreter, since 211, gave the field's VALUE, and `box[1] := @Item` did not change the slot, in silence.

## How
- walk.lm2: `Walk\state_base_text_to_int_cells\written(state base text)` writes `((cast: (@@) holder\storage))` before `[k]`, one text for the read and the store; the TYPE is `@` (`index` in state_slot_out_to_int).
- interpreter.lm2: `Interpreter\state_whole_to_int\slot(state whole)`, the number in `state\answer`, the place in `state\target`, of TYPE `@`. Past the length it is an operation error, as for an Array; the compiled program checks nothing, as for an Array.
- mac-sonnet stands beside it with an element of an Array of Structures, `xs[1] := @Model`.

## Rows
`cell_store` (new): stores by both forms, an address, an address from a cell, a 0; reads into an `lmx` place; comparisons; the parent unchanged. `root_group_next` and `root_group_twice`: their TEXT changes to a typed place (fable_pc: they were written under the other reading); they were refused:15 and give 0 now. All three by both ways.

Who read the value by `x[i]` of a Structure: the 26 rows of the table whose text has a place of TYPE lmx were run compiled: none but these two changes. By the interpreter those of them that gave the table's answer give it still.

PROOF (RP26, macOS, 25 December, over 214, 94b9d978d, by the short way; block-path, entries, own-name, entries-handed and cell-store together): generations equal, C db6d74ada03bc328; 289 cases asked, 289 passed. The text of main is the same; its C differs by the field `address` of the rows (../entries) and by the hidden inputs that ../own-name takes away.
