# strides: `m[i][j]` through a pointer (228/229)

Ruling: `fable_pc`, D, 27 December (last section of `dev/k3-actors/fable/ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md`): the strides are those of the TYPE of the Array that is indexed: the formal's for an Array held by its place, the target's for a pointer, read as the program runs.

    python3 -B inputtype/apply.py TREE && python3 -B arrayq/apply.py TREE && python3 -B strides/apply.py TREE

Base: release 227 (`7098bae00`); it needs `arrayq/` for its helper.

| Indexed | Extent the TYPE does not write |
| --- | --- |
| a pointer (`@[][]T`, an input or a local), two axes or more, read or write | read at run from the target's TYPE, or the one its length fixes; neither: the failure `interpreter` |
| an Array held by its place (`[][]T`) with two unwritten | the diagnostic at translation, in new words |
| one sole unwritten extent (`[2][]T`) | the length gives it, as before; the interpreter does the same now (it failed on it, by a letter, on 227 too) |

**A trap for letter rows.** A method that fails while a letter runs it ends the Thread, and the program ends **0**. A row by a letter that expects 0 passes when it failed; the rows here and in `arrayq/` expect 77.

**Not done:** `m[i, j]` (the axis list form) through a pointer was not tried.

Proved on macOS, 27 December: generations 2 = 3; 164 of 164 rows (13 of the three folders, 4 of `start:`, 67 with two indices or more, 80 with Arrays). The full table was not run.

**Over release 228** (`6a9eb0ed1`): `condplace/`, `condinterp/`, `inputtype/` are in it; apply `arrayq/`, `strides/`, `autoarray/`, `mathlinear/` in this order. Proved over 228 on macOS, 28 December: generations 2 = 3; 214 of 214 rows (20 of the four folders). The full table was not run.
