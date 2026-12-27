# A field of a group by name, through a pointer of no known model (mac-opus, 27 December 2026)

For kernel 229, over the stack for 228 (85046f0b0).

`S: int: a := 5, b := 7`, an input `d :@` and `d\int\b`. The interpreter finds the field; the compiled program stopped, «the record that the pointer aims at has no field of this name: b», for a read and for a store. The step `int` was found, but the names of a group stand in its assignments, `b := 7`, and the search by name looked at the cells of the group alone.

Now in a Structure headed by the word of a system TYPE the search looks into its assignments too. The path without the word, `d\b`, stops as `S\b` is refused, by the words that say what to write.

- The kept find works for such a field: the place keeps the number of the assignment, counted down from the largest number.
- `int: a b` gives the names no value. A read of `b` stops, but by words that do not say this: «no route from the TYPE of the field to the TYPE of its place». Not mended.
- A group whose head is not one word (`@Box: p q`) stays closed, as with a known model.

MEASURED, `-O2`, 100 million turns: the ordinary field `d\v` 75.3 instructions a turn, 74.3 before the part; `d\int\b`, which is two steps, 121.

Generations equal, C 6177c2607f5b5358; nine rows of nine; pointers strict: clean. The neighbours, 149 rows by the names by_name, step, kept, group, deref, path: no difference made by the part (`silent_path_argument` was red once, by an old test program in the folder of the run, and is right with the released one).

THE INTERPRETER of this stack takes `d\b` without the word, 7 and 4. `fifth`'s group-pointer (b94813b75) refuses such a path in the interpreter; whether for a pointer of no known model too was not asked.
