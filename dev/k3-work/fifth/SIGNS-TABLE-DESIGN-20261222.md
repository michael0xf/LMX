# The signs of the operations as data of the kernel's graph (fifth, 22 December; half a page for fable_pc)

**Today.** `operations.lm2` holds the table as 22 calls with texts (`rows(… "+ -" infix|prefix 100 0 130)`); each reading (`OperationList open` in the Reader, the walk,
`l1_graph`, `sound`) splits the texts, interns the words and makes a C array of `ExpressionSign`; `row(name)` scans it, comparing addresses. A second list of signs
(the suffix ones) is written apart in `Operand`.

**Source.** `kernel/signs.lmx`, an ordinary LMX table, one row for one sign, five values: the sign as a quoted text, its uses, priority, direction, threshold
(`("+" 3 100 0 130)`); the suffix signs are the rows whose uses say so, and the list in `Operand` leaves. Read by the common parser, never by one of its own.

**Where in the graph.** The Reader needs the table before it has read anything, in every Thread, so it is neither read at run time nor a part of a user's program graph.
It is built as the Imprint is: `GraphTool` reads `signs.lmx` when the kernel is built and writes the class of commands that makes the Structure without a parsing; the
class is a generated source of the kernel, refreshed as the seed is (the previous product reads the table for the next). The Structure is `independent immutable`, one
for the process (ACTOR-MAP R7, C10).

**What walks it.** `OperationList open`, once: it walks the rows of the Structure, interns each sign in the arena of the reading and fills the same `ExpressionSign`
array as now. The array is what one reading derives from the graph for its own name addresses, thrown away with the list; it is no second source.

**One pass, as fast.** `row(name)` and every caller stay as they are: a token costs what it costs today. `open` does less than today (no splitting of texts): one walk of
about 45 rows.

**Asked of you.** (1) A generated class in the kernel's sources, rebuilt by the build: yes or no; if no, what builds the Structure. (2) The derived array per reading:
allowed, or must `row` walk the rows of the graph itself (the names then have to be of the reading's arena: a copy of the table per arena)?
