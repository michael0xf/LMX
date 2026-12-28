# A step by name through a local whose Structure is known at run alone (mac-opus, 27 December 2026; plan item 37)

For kernel 227, over `../owner-record`. 51 names of the author's library read so: `outcome :@ FxTry\attempt(operation args)`, then `outcome\ok`.

- **The place.** The walk took a bare `@` for unknown only where it had no written value: an input, `p :@`. A written value of no known model, the answer of a call or `0`, was refused before the search by name was asked. Now it is unknown too. A place with a model, `p :@X`, is as before.
- **A field that is a pointer.** `p\link\n` goes on through what the pointer holds; `p\link` in a place that takes an address gives what it holds, 0 too. Such a find is not kept, it is made anew at each read (about 190 ns against 12).
- **What the place may hold.** 0 and the address of something that is no Structure stop at run, by words, on both roads.

Not written, refused by words: a bare condition `if: p\ok`, `!p\ok`, `p\a && p\b` (nothing states the TYPE; the library writes `!= 0`). A store, `p\ok := 9`, gives C that does not build: next.

## What the written value proves (fable_pc, WALK-NOTES «Section 57, the assumption withdrawn», 27 December)

`o :@ @RecA`, then `o := @RecB`: `o\n` read the slot of RecA in RecB, 1 for 5, with no word; so did an input `o :@ @RecA` given another Structure. Found by mac-haiku. The written value tells what a bare place holds only where the text of the method proves it; else the step goes by name.

- A local: proved where no value of another or of no known model is assigned to it in the method and its address is not taken. An assignment of 0 changes nothing. A name declared twice in one method counts as one: the slower way, never a wrong one.
- An input: never proved, whatever default is written.
- A field of the graph, `left :@ @SharedValue`: as before, a slice of its own after the count of mac-finder. KNOWN SILENT until then.
- A TYPE written at the place, `o :@RecA`: the direct step, no cost.

`state_cell_model_to_int_told\unsure`, asked by the two functions that tell the model of a written value; WalkState\told_depth ends `o := q`, `q := o`.

Mended by its own proof: `h = k`, two bare places, was taken for a path by name, and the translator fell (`field_call_same`); an input did so in 225 too. A path is one whose sign is `\`.

Proof, over the owner record and the parts of 226: generations equal; 298 neighbours, 292 as before: `bare_other` and `bare_none` change (`ACCEPTANCE-CHANGED.tsv`), `field_call_same` is mended since, three are known of the parts of 226; the rows of the owner record 21 of 21; cost 1.02 and 1.02 for all of it.

## Mended on the way: `length` of an Array field by name

`o :@ 0`, `o := @Rec`, `length(o\arr)` with `arr :[]int [1 2 3]` (mac-haiku, A_length_Z of `array-by-name-227`): the released 226 writes C that does not compile («member reference base type 'void'»). With this part the C compiles and the program stops by words, «a value read through a step by name is not written yet: arr»; the interpreter gives 3. The number itself belongs to 228, the Array fields by name.

## Two halves, 27 December, the evening

`apply.py` is the whole part; `apply_value.py` and then `apply_unsure.py` give the same kernel byte for byte.

- `apply_value.py`: a place whose written value has no known model is stepped through by name.
- `apply_unsure.py`: the written value tells the model only where the text of the method proves it.

THE PRICE, one translation of the forms of Mix by itself, thousand million instructions: 70.5 without the part, 158.0 with the first half, 174.7 with both. So the first half is the dear one. All of the difference is in `state_method_name_number_to_ref_lmx\\carried` (counted by a profile): as many gatherings of the values of failures, 393 where there were 390, each three times as dear. WHY is a guess, not measured: the TYPE of a value of `throw:` read through such a place is not known, and the search does not stop at the first one found. To be measured over the part of `speed` that remembers the answers of `carried`.

NOT for 228 until then. `lmx-operator` of `examples` lies over the whole part and waits with it.

## Over `speed`'s carried (dacc65a62), 27 December, the evening: for 229

The forms of Mix, thousand million instructions: 25.24 with the parts of 228 and carried, 27.98 with this part on top; it was 174.7 before carried, and the clean 227 takes 68.7. Generations equal, 20 rows of 20, store-name 13 of 13, the run answers 0. So the dear thing was the search of the TYPE of a failure's value, asked again and again. The neighbours, 470 rows: 463 right; `bare_none` and `bare_other` as ACCEPTANCE-CHANGED.tsv says; the five others the runner of this folder cannot ask (`kw_bare`, `kw_bare_compound`, `bare_thread_path`, `include_bare`, `graph_copy_bytes`).
