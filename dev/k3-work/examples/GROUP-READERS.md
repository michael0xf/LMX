# Readers of a type group: examples' judgement of mac-finder's catalogue (23 December 2026)

The catalogue: [mac-finder/GROUP-READERS.md](../mac-finder/GROUP-READERS.md) (by grep, main; its limits are in its part 4).
Read beside it; where the two differ, this page is what I checked in the code.

## Two corrections

1. **`coloned` is not the mark of a group.** `Builder arena_name_to_int coloned` (builder.lm2:1013) tells a name that begins with `:`,
   the head of the SINGLE declaration `name :T value`; `arena_slot_to_int declaring` (:942) asks the same. A type group is a Frame
   headed by the TYPE word itself (the graph text of `S: int: a := 7, b := 8` is `S: int(a := 7, b := 8)`). So the catalogue's common
   premises 1 and 7 do not hold, and its rows that rest on `coloned` (writer `colon_headed` among them) are about single declarations.
2. **«No reader in ownership and GraphTransfer» means no SYNTACTIC reader.** Both walk the cells of a record: `ownership.lm2`
   (the walk at a join, about :240-263) takes every cell of a Structure for a pointer. A dense group must be a record of the Array
   family of its TYPE, not a Structure, or its values are followed as addresses (opus's warning).

## The predicates that DO decide a group (to change or to check in the slice)

| where | method | what decides |
|---|---|---|
| builder.lm2 `arena_structure` `settle` (:156) | the last branch: a group stays the tree as written | the place where the Array record is to be made |
| walk.lm2 `state_slot_kind_to_int declaring` (:2640) | a block that declares, from the slot alone | TYPE words, `@` runs |
| walk.lm2 `state_slot_limit_to_int headed` (:3416) | the same, for the name index | the same list of words; `lmx` among them |
| walk.lm2 `block_declares` (:4358), `state_places_names_collect` (:3052) | the places of a DATA | the names are atoms or `:=` Frames of the body |
| unit.lm2 `declaring` (:1513), `declares` (:983) | what is no method | the same |

The quick lists of TYPE words stand in three copies (walk twice, unit): one method for the question would serve the slice.

## Not yet read, to be read before the slice

- walk.lm2 `state_slot_indent_text_to_int`, `state_slot_out_to_int`, `state_slot_text_to_int`, `state_owner_leaf_text_to_int`
  (the large consumers), and how a formal of a group member is written in a header.
- graph.lm2 (the fill): how the cells of a group reach the graph and `lmx.lmx`.
- Printer and Writer: the text of an Array record with element names must come back as `int: a := 7, b := 8`, or `lmx.lmx` is not
  byte for byte the same (step 2's condition).
- interpreter.lm2: it reads the cells of a group as declarations one by one (catalogue rows :1610-1946).
