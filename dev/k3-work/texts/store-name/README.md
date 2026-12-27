# A store into a field found by name, `p\n := value` (mac-opus, 27 December 2026)

For kernel 227, over `../bare-local`. The rule of `fable_pc`: WALK-NOTES-20261222.md, the end. Before, such a store gave C that does not build.

- The value is computed into a local of its own TYPE; the field is found as for a read, with the same kept find; the field TAKES the value by the route of the table of the arena that runs, from the TYPE of the value to the TYPE of the field. 9 into a double is 9.0. No route: the program stops by words, with both TYPEs.
- A field of an address takes a written 0; a bare one any address; `:@int` the address of an int.
- A field that is a Structure or an Array takes no value by name: words.
- Only `:=`. `p\n += 1`, `++p\n` and the group form are refused at translation.
- Where the TYPE of the field is that of the value it is kept beside the find, and the next store is a comparison and a copy. A store by a route asks the table each time: a program may change it.

`kernel/names.lm2` `slot_bytes_count_spelled_value_kept_to_int\stored`, `kernel/walk.lm2` `state_slot_indent_text_to_int_named\stored`; the list of carried methods takes the number 37.

- `immutable`: the Structure the field was found in is asked, with those above it, once for each Structure a store meets. The first form wrote there in silence (mac-haiku). `const` on the path does not forbid (LMX_semantics :2453).

Rows: `ACCEPTANCE-ROWS.tsv`, thirteen. The matrix of mac-haiku, 71 programs on both roads: `dev/k3-work/mac-haiku/store-by-name-227`.

## Known, not this part

The interpreter refuses by words a store of an address by a path into a field that never had a value, `H: p :@`, `H\p := @a` (coder, 27 December): the record in the slot is that of an absent value and has no bytes; with `p :@ 0` it is right. Mine, a small one, after the paths with a call and an index (`../graph-field`).

## Owed by the translator after 227

By the matrix of mac-haiku (`dev/k3-work/mac-haiku/store-by-name-227`, 71 rows, no silent answer) the interpreter is right and the translator refuses by words:

- `o\n += 1` and `++o\n` (W9a, W9b: 33 and 33), and a group, `(o\a o\b) := (1 2)` (W9c: 12). The book, 14.2: a compound operation takes the old value of the place and stores to the same place by the rules of `:=`, so a field found by name is no exception.
- W4d and W8c (27 and 9).

## For 228 without `../bare-local`, 27 December

Numbers 38 and 39 of `size_t_to_ref_char_group`. The thirteen rows of ACCEPTANCE-ROWS.tsv store through a LOCAL of no known model, which only `../bare-local` lets in: without it all thirteen are refused by words, as 227 does. They come with it.

ACCEPTANCE-ROWS-228.tsv has the two that stand alone, an input `d :@` and `d\\field := address`: 226 and 227 write C that does not compile, with the part both answer 1.
