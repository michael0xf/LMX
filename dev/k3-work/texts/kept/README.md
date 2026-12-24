# The outer names of a method are kept over a call of machine code (24 December 2026)

Over ../through: `apply.py KERNELFOLDER`, layout.lm2 and interpreter.lm2.

The interpreter keeps for each method the names of its code that a record of an outer level bears. The list was thrown away after every call of machine code, which may change the graph, and read anew: 87 to 90 % of the time of three slow programs, about 10 ms a reading (2052 readings in const_table_call).

- A list is read faster: each word of the code is searched for once; one that no outer level bears stands in the list with no slot.
- A list is kept while the graph stands: a print of the cells (the code at any depth, every level above it, with the TYPE of what each holds), and, where names have been bound in the arena since, a print of the names of those very cells.

**Seconds of the processor, a whole case** (about 5 of them are its preparation; macOS, c81693b3d): l1_emit_expr 97 to 26, walk_random_gen 43 to 11, const_table_call 28 to 15, parser_parallel 23.5 to 17, recipe 5.7 to 5.4.

**Proof.** 38 515 kept lists over the 56 programs of the count, each beside one read anew: 0 differ. This says little by itself: a control that notices no change at all differed nowhere either, for no machine code there changes these cells. So the test interpreter_kept changes them: a nearer record of a name, another name deep in the code, a new name above, another value. The control fails at the first of these, the kernel of before and this one pass all.

`profile.py SAMPLE...`: the shares of the methods in a picture taken by `sample`.
