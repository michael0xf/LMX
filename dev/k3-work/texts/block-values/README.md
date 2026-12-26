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
