# An arena in which the interpreter stands is not collected (24 December 2026)

Over ../worded: `apply.py KERNELFOLDER`, layout.lm2 (one field of an arena, `interpreted`), interpreter.lm2, collection.lm2.

The places of an activation are records of the program's arena that no root holds. A program that ends a turn of its own Thread by hand (post_form: `Turn\item_now_body_status\finish`), or collects its arena, swept them under itself: «a name that no place of the method has». A run counts itself in the arena, and the collection of that arena waits till no run stands in it; the next turn collects.

Test interpreter_standing (the text before: 1). post_form gives 0; collect_current, collect_waits, memory, exchange, returned_cell, branch_copy give 0 as before.
