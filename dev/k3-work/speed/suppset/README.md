# suppset (speed, 25 December): «is this cell an actual of a call in the statement?» asked of a set, not by walking the statement

`Walk state_slot_to_int_supplied`: at the first ask for a statement one walk collects the qualifying cells into a set
of addresses; later asks look in it; another `piece_root` collects anew, so a save and restore around a nested piece
cannot leave a stale set. Its room is kept from statement to statement and peaks at 512 places (4 KB).
`walk.lm2` and `layout.lm2` (the four fields); the old walk-down stays as the way where memory is short.

Proof: **385 398 asks**, both answers compared at each, **0 mismatches**. Entries of the walk-down **8.64 million →
0.63 million** (13.8 times fewer). Generations equal, the tool's C and lmx.lmx byte-equal, 265 of 265 cases.
Seconds: not measured under load.
