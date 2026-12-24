# An arena in which the interpreter stands is not collected (24 December 2026)

Over ../worded: `apply.py KERNELFOLDER`, layout.lm2 (one field of an arena, `interpreted`), interpreter.lm2, collection.lm2.

The places of an activation are records of the program's arena that no root holds. A program that ends a turn of its own Thread by hand (post_form: `Turn\item_now_body_status\finish`), or collects its arena, swept them under itself: «a name that no place of the method has». A run counts itself in the arena, and the collection of that arena waits till no run stands in it; the next turn collects.

Test interpreter_standing (the text before: 1). post_form gives 0; collect_current, collect_waits, memory, exchange, returned_cell, branch_copy give 0 as before.

**The end of a turn from interpreted code** (the condition of fable_pc and opus). `sys.endturn()` in interpreted text is an ordinary way out through every call: the run ends, gives its memory back and counts itself out; the end of the turn comes after it and collects. Test interpreter_turns_hold: a Thread whose algorithm is a text makes 60 Arrays in every turn and ends it by `sys.endturn()`. The bytes in the chunks that a collection judges: 42276 after 2 turns, 42276 after 40. A control in which a run is never counted out: 56912 and 232012, the test gives 4.

**Owed, not now** (fable_pc): an activation suspended by `yield` across the end of a turn needs its state as a record of the arena, reachable from the value that holds the producer, its places hanging on it: a root through the graph, never a list that the collector reads from the interpreter.
