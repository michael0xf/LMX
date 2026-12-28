# A join of two arenas walked the whole receiver (230; for 231)

`apply.py KERNEL_FOLDER` (over be5e0b91d, `ownership.lm2` only). `Names\arena_row_to_int\joined` was given the head of the donor's chain after `append_chains` had tied the receiver's chain to the donor's tail, so it put
every name row of the receiver into the tables again: 865 000 rows a join. The walk stops at the head the receiver had.

`make_threads` (mac-haiku: 100 Threads made; `run.sh`, `mend.sh`), callgrind, Linux: 26.37 → 6.80 G instructions; the product exits 0.
Generations equal, 4 of 4; all 357 rows of the table whose program makes a Thread or passes a letter or a Message: PASS (`rows.sh`). The whole table is not run with it.
