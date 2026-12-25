# owner-entered: one place of a free name for the whole call that enters its owner from outside, in the interpreter (mac-opus, 25 December 2026; over 214, 94b9d978d, after ../cell-store)

`raised` writes `base` of a group above and calls `raise`, which writes it too; nobody of the owner is active. The compiled program gave 12, the interpreter 46: each method made a place of its own from the graph, and the caller's write was not seen. A wrong number in silence.

**The rule** (fable_pc, 25 December, by 17.2, 17.3, 17.3.2 and 7.2.2):
1. the place of a free name is the one that an active frame of this Thread holds for the same declaration;
2. where none holds one, the call that enters the owner's text from outside makes it, filled at the call by the usual sources, for as long as that call lasts;
3. everything called below that call, directly or not, shares it.

## How (interpreter.lm2)
- At the start of an activation (`state_group_method_to_int` started) each outer name that no active owner has takes the place that a CALLER holds for the same declaring cell, by a link, as `context:` has it (`state_slot_label_to_int` shared); only where none holds it is a copy made from the graph.
- The list of a method's outer names has also those that the methods it calls need and it does not name (`state_group_method_head_to_int` below), by the walk's own question `needed`, so that the entering call begins with them: a path that writes the graph meanwhile does not change them.
- A record of the name that comes to stand NEARER while the call lasts (machine code edits the graph) wins over a place held for a further one (`nearer`).
- Left as it was: a method that has an own place of that very name (an input `base`) holds nothing for the outer `base`: two calls below it make two places. Arrays of an outer level are refused by words, as before.

## Rows
`owner_entered` (compiled) and `interpreter_owner_entered`: the write of the caller seen below (12); two calls below one outside call share (100); two outside calls do not (90); a path written before the bare read (40) and before a call below (45); a recursion (90). Before the mend the interpreter had four of the six wrong. `stale_*` of percall give the table's answers by the second count.

`interpreter_kept`, the fifth text, now wants 505 for 508: machine code puts 8 into the record while `run`, which has entered the owner's text from outside, lasts; the place begun with 5 is what `read` below it has. The compiled program answers so too (55 for 58 in a program of that shape). fable_pc and opus are told.

PROOF (RP27, macOS, 25 December, over 214, 94b9d978d, with the five before it): generations equal, C 09a31120cd43f30e; 299 cases asked, 299 passed; the text of main is the same.
