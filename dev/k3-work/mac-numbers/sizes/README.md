# sizes: `[](sizes)T` and `[]([2 3])T`

The sizes of an Array of sizes, or of a square written in place, are the extents: `sizes :[]int [2 2 3 3]`, `a :[](sizes)int` is `[2][2][3][3]int` (ARRAY_STORAGE.en.md :70-73).
The count of axes is that of the written list; a count only the running program knows is not written. The sizes are read once, at the declaration.

    python3 -B sizes/apply.py TREE        (after compindex/; walk.lm2, interpreter.lm2, arrays.lm2)
