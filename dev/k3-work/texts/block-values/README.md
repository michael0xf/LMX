# block-values: the fields of a block of DATA (mac-opus / texts, 26 December; over 221, 18faae8e54, after ../view-methods; Opus's letter: before everything else, for 222)

`Box: int: a := 5, b := 7`, `Box\b := 9`, then a method of Box called from outside read b = 7: a wrong number in silence (66 for 68). With `b :int 7` it was right.

## Causes
1. The Builder kept the 7 as a bare literal; LMX_semantics :179 and :197 ask for a record of the destination's TYPE. A store of a `double` or a `size_t` went into four bytes.
2. The input that a call leaves out was written as its first text, not read from the graph, where its cell is a line of a block.
3. `p\b` behind a pointer took the number of a cell that is none of the Structure's: the value stands under the block and its line. Now read(read(read(p, block), line), 1).
4. The interpreter did not find such a field by its name, by a path or for a call: refused by words.

## What it does
- `Builder\arena_level_index_to_int\typed`: heads `T:`, `@T:` and `@:` of DATA. The code of a method and the root of a file keep their literals; a literal that the TYPE does not admit stays as written; heads of Arrays (`[3]int:`) are not touched.
- the Writer prints such a value by the TYPE of its record, as after `a :size_t`.
- the walk: `graph_input`, `initial_of_cell`, `occurrence_place`, `pointed_field`.
- the interpreter: `arena_level_name_to_ref_ref\lined`.

## Asked by a kernel of one step
Ten programs compiled and eight in the interpreter, all right.
A local variable of a Structure's own TYPE (`one :Box`) is refused by the language itself (LMX_semantics :408), so «a local Structure» is the pointer row.

## What the generations caught (RP46: 3 and 4 differed in one line of the saved text)
A number kept as its spelling (`18446744073709551616.0`, types.lm2:1373) is a record of the pointer family, and the first form of the Writer's line wrote it as an address. Now a spelling is never taken for one; row block_text asks it by intent. The same row showed that such a number in a block had stayed a spelling, so a store into it would have been lost again: numbers go through the one maker of a declared value (`arena_slots_count_type\value`), strings and 0 at a pointer through Admission, for that maker reads a string at a pointer as a number.

## An Array in a block, `[3]int: a := [1 2 3]`
Asked on this part and on plain 221: read, element by a path, store, behind a pointer: refused by words everywhere, no number in silence.

The kernel's own C changes: places of its own blocks get the TYPE of their block (`size_t lm_d3 = 0U` for `int lm_d3 = 0`).
Generations equal (RP48, C 8f480e0463d31bef). The whole table runs.

## A fault of c9b473806e, found by the front page
A method whose OWN group holds `int: total := 0` was refused by the interpreter, though plain 221 interprets it: the value is a record with no name now, and the evaluation of an input took only a numeral. Mended (interpreter.lm2); four programs more in interpreter_block_values. My first eight had the block in the owner above, none in the method's own group. (RP48 above was made without this edit.)
Open, as on 221: a block headed by `@` or `@char` in the method's own group, in the interpreter: refused by words; ../front-observer does it.
With this edit too: generations equal (RP49, macOS, C 1e314d51a94007b1). The whole table runs.
