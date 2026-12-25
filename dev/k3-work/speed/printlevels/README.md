# printlevels (speed, 25 December): the interpreter does not read a method's whole code again after machine code returns

**NOT FINISHED, not to be laid in yet** (shared before the stop of pushes).

After a return from machine code a method's list of outer names is checked by the levels above the method alone (their
cells as addresses; their names where something was bound); the method's own code is read when the list is made and after
a drop of what the arena derived (new `forgets`). fable_pc's design.

Done: generations equal; with the variant that compared names on `renames`, 257 of 257 cases; a trial with both checks
side by side: parser_random 1 197 328 asks, 0 where the old says «changed» and the new «unchanged»; the second trial
(the shipping check): fold_random_gen 57 731 asks 0, one ask in interpreter_kept (its third text, a name in the method's
own code renamed within the turn; the row passes, mac-opus asks whether by a second look or by luck).

Open: the cases of this last variant; walk_check (cut at 1800 s: 1359 asks, 0) and float_printer; haiku's three cases;
parser_random before and after; fable_pc's word on mac-opus's note about the third text.

**The one difference (fable_pc's and mine, by reading).** A name newly written into the method's code within a turn is read
by the ordinary look-up (`state_slot_to_int computed`: selected, visible, declared_in_graph; the bare write the same), and
nothing kept points into the method's code. Where an outer level holds that word under `context:`: **same turn: the lexical
place; from the next turn: the caller's.** A fourth case across the boundary is with haiku.
