# The waits of the builder on 233M (haiku, 30 December 2026; static, read from refs/opus/233M)

Method `waits` (builder.lm2, lines 591-612) returns 1 for a cell that waits for a name; the three kinds are in the code's own comment (lines 586-590):

| kind | what the cell is | lines (233M) | the return 1 |
| --- | --- | --- | --- |
| (а) head `@` over a block | the head cell reads the word `@` (597) | 596-598 | 598 |
| (б) three cells, last cell `@` in a Frame | `body` has three cells; the last one is the word `@` and its place is a frame (605) | 601-606 | 606 |
| (в) three cells, last cell `0` | `body` has three cells; the last one is the word `0`, and the pointer of the TYPE is found (607-611) | 607-612 | 612 |

Guards that return 0 (the cell waits for nothing): 594 (not a Structure), 600 (not three cells), 604 (the last cell has no name), 608 (the last cell is not `0`).

Method `owed` (lines 613-640 and on): the same idea for a declaration in a method; its C-door check is at 634-640 (a pointer to a TYPE of C `x :@c.FILE 0` holds a bare pointer).

The 18 rewrite sites of BUILDER-REWRITES.tsv (finder, 233D) are at the lines of REWRITES-233M.tsv here. Counts by kind: 7 replaces the storage or length of a root or row; 7 changes the parent of a record put into a structure; 2 writes a new record into a slot already created; 2 shortens a Structure length by one.
