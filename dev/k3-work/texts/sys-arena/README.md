# `sys.translate(S)` and `sys.thread(S)` in the interpreter (24 December 2026)

Over the files of 203 (509167264) after ../lent, ../own-count, ../forms, ../told: `apply.py KERNELFOLDER`, interpreter.lm2 and two lines of walk.lm2.

1. Written with the Structure alone, both are handed the arena of the current Thread for their first input; the translator writes it so (walk.lm2, own_arena). The interpreter put S into the place of the arena and then refused "a read of a place that holds no value". Thirteen programs of haiku's count stopped there.
2. walk.lm2 wrote `@state\owner_index_slot` and `@state\owner_above_slot` for the address of a field. By the book a prefix `@` binds before a path, and the address of what a path reaches is `@(state\owner_index_slot)` (LMX_grammar). The translator lets the first pass for a record of C and gives the address; the interpreter refuses it. The two lines are written by the book now; the C is the same. The test index_paths has a third such line, `@b\call_from[…]`, not touched here.

Test interpreter_sys, two cases (the kernel before: 1). platforms_asked, run by the count with the translator itself interpreted, gives the right 0.
