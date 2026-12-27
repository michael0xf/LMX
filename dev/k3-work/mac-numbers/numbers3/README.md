# A number that is none stops nothing at the reading (opus: the two reds of 225; fable_pc, WALK-NOTES-20261222 section 56; grammar :210, semantics :66)

`apply.py TREE` over release 225 (`reader`, `walk`, `interpreter`). Lays first; `groupval`, `arrow`, `signature` after it.

- `numbers2`'s pass of the Reader over what it read is gone: `value :int 08` is recorded as written, and `length(@Doc)` is 1 again (`book_s0056_01d`, `03b`).
- The words moved to where the number is needed, on both roads: a declaration or an operand in code (as before), a field read by its path (`Doc\value`), a declared value that a method reads where the call gives none. A declared value nobody reads stops nothing.
- What 224 did at those reads (the rows are these): a declared default `a :int 1.5` read by a method answered 1 in silence on both roads; `a :int 0x` answered 0 in the translator; `a :int 08` wrote `08` into the C (a C compiler error); `Doc\value` was refused with words about "one record". No read made 08 into a number without saying anything.
- A whole number too big for its TYPE still keeps its low bits (LMX_semantics :489), the same on both roads.
- Rows: `written_no_number` (now the sister: the field is read), `written_fraction_declared` (refused at the read, exit 11), `written_default_read`, `written_default_fraction`, `written_default_unread`, `written_no_number_interpreted`. On the Mac over 225 with the three mends: generations 2 and 3 equal, 19 of 19 own rows.
