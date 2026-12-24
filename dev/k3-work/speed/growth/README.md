# The growth of a collection with each interpreter run (kept.lm2 of mac-opus), 24 December, main 0437c5044

Cause, measured: the program's name rows (Names program_to_size_t rows) grow ~8 a step, 1 206 -> 4 687 over 540 steps, while the records
alive stay the same and owned entries stay 21 (kinds 0, 1). A step with its collection: 7-11 ms -> 26-38 ms. Per collection the chunk lookups go
from 48 000 to 258 000 (about 1.07 probe steps each: no long chains).

Why: a row is pruned only when the CHUNK of its key dies (collection.lm2 state_address live = the chunk is in the set of live chunks). The chunks
stay (they hold live things), so the rows of records that died stay, and every collection walks them and rebuilds the index over them.
Also: bytes used grow ~1 KB a step and are never given back (the same chunk-level rule); that one is not measured as a cost.

Ways (not chosen, not written): (a) rows weak by RECORD: after marking, a row whose key record was not reached is dropped (the marking must not
keep a value through such a row: repeat until nothing new is reached); (b) a row dies with its chunk only, but a collection does not walk rows of
older turns (a second chain for what is new). (a) is by the turn's own garbage; (b) leaves the growth of the index.
