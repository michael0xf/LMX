# `yield` in the body of `each:`, and references across a `yield` (mac-sonnet, 28 December 2026): fable_pc's choice B, for 230

`python3 -I apply.py KERNELFOLDER` (kernel-3/kernel), **over 229** (96304a03b). It patches turn.lm2, walk.lm2 and
interpreter.lm2 and copies its tests. The share 0472386ed (records for every place) is withdrawn: COUNT.md keeps its count, COUNT-B.md has this one.

**Written** (both roads). `yield:` in the body of `each:`. A place that holds an address of the arena is kept across a `yield` of any method: an
Array and a pointer (`@`, `@T`, `lmx`, `bigint`). Compiled code keeps the numbers in the words as released; a reference goes into its cell of one
Structure on the link, made once for an occurrence, as wide as the method's names and the flags its loops can keep, and each cell is emptied as its value is
taken back. The interpreter keeps its whole activation as before; it keeps the source Array and the round of its `each:` in two places of it.

**Fixed in passing:** `for:` in the interpreter raised the level of the block again after a `yield`, so a local of the body could stay seen after the loop.

**The flags of the loops** are counted from the method's text (no fixed 32; fable_pc), and the stack of open flags grows. Deeper than about 16
levels a `yield` is refused by L1 already, in words ("no reconstructible lexical context": `l1_graph.lm2` walks at most 64 lists up); no row
can reach a 33rd flag, and that ceiling is L1's, not this share's. A `for:` flag past the 32nd was dropped without a word before this.

**Owed, for speed:** an Array costs 200 instructions a pair because the link is looked up twice a side; once a side and kept in the frame.

**Rows** ACCEPTANCE-ROWS.tsv (10 new: with `packages: number` for yield_bigint_kept); CHANGES.tsv: DROP yield_loop_refused and
yield_reference_refused (what they refused is written).

**fable_pc's three conditions** (SUSPENSION-20261226.md, its end): the count, COUNT-B.md; a collection between two resumptions keeps the Array of
an `each:` and the method's own, yield_each_gc (and yield_bigint_kept for a `bigint`); the shape that grew, yield_each_bounded (two `yield` of one
loop that see other places, ten million calls, under the acceptance's `ulimit -v`).

**Proven over the released 229** (96304a03b), yield-each and root-finally laid together: generations equal, interpreter check failed 0, MAIN
SAME, 48 prototypes with the graph; 347 rows of yield, finally, each, for, until, loop, catch, redo and root programs: all new ones as expected;
10 others are not as expected the same way on plain 229 (my way of matching refusal words and of compiling C). Both also lay over 229 with
texts' seven parts of 230 (anchors only, not built).
