# printlevels (speed, 25 December): the interpreter does not read a method's whole code again after machine code returns

**NOT FINISHED, not to be laid in yet** (shared before the stop of pushes).

After a return from machine code a method's list of outer names is checked by the levels above the method alone (their
cells as addresses; their names where something was bound); the method's own code is read when the list is made and after
a drop of what the arena derived (new `forgets`). fable_pc's design.

Done: generations equal; with the variant that compared names on `renames`, 257 of 257 cases; a trial with both checks
side by side: parser_random 1 197 328 asks, 0 where the old says «changed» and the new «unchanged»; the second trial
(the shipping check): fold_random_gen 57 731 asks 0, one ask in interpreter_kept (its third text, a name in the method's
own code renamed within the turn; the row passes, mac-opus asks whether by a second look or by luck).

This last variant: **generations equal, 257 of 257 cases**. Seconds, parser_random wrapped, before (main's tool, 215):
**1185 s user**, 1.24 GB; after: running (speed reports it).
Open: walk_check is NOT proved to its end (cut at 1800 s after 1 359 asks, 0 differences); float_printer ran to its end
with 0 asks, fold_random_gen with 57 731 and 0; haiku's four cases pass on 215 (haiku's report, the fourth in 22d4a85fe); speed runs them with the mend.
No arena memory under a kept list is given out again within a turn but by collection, revert and join (an arena gives
no single record back), and `forgets` moves at each, also for a list of the same age.

**The one difference (fable_pc's and mine, by reading).** A name newly written into the method's code within a turn is read
by the ordinary look-up (`state_slot_to_int computed`: selected, visible, declared_in_graph; the bare write the same), and
nothing kept points into the method's code. Where an outer level holds that word under `context:`: **same turn: the lexical
place; from the next turn: the caller's.** A fourth case across the boundary is with haiku.

## Result: NO SPEED (16:15). Do not lay in

parser_random: 1185 s user before, **1279 s with the mend**. Profile of the mended run: the print of the LEVELS is 28.5 %,
24.6 % of it name look-ups: the root level is large and `binds` moves at every return, so every root cell's name is asked
again. The cost was never the method's own code. Asked fable_pc: the `renames` counter (with its gap), or drop the mend.
(Written after the stop of pushes: not shared yet.)
