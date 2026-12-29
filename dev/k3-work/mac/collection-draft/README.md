# A draft of a cheaper collection, step 2 of opus: whose an address is, asked once (mac, 29 December; handed to Astra)

UNPROVEN: the rows that judge a collection (memory, ownership, collect_*, running, the letters) were NOT run. The numbers
below and the equal generations are all there is.

`apply.py KERNELFOLDER` over base232 (232bac907). Changes `collection.lm2` and one field of `CollectionFields` in `layout.lm2`:
the chunk of the last answer is tried first; a push of a record met already returns at once; `scan` does not ask again what `push`
asked; `shallow` asks for the record's chunk once and keeps it. The last answer is forgotten before a table is settled (it may give
a chunk back).

## Measured (M1, macOS; `pingpong.lm2`, 200 against 1200 letters, `/usr/bin/time -l`, three runs)

| | base 232s | with apply.py |
| --- | ---: | ---: |
| instructions a letter there and back | 6.72 M | 5.42 M (−19 %) |
| of it the collections (a letter with none: 1.35 M) | 5.4 M | 4.1 M |
| page probes a collection, sender / receiver | 6 691 / 3 575 | 1 102 / 1 782 |
| chunks freed a collection (bytes of capacity) | 2 (69 600) / 3 (73 696) | the same |
| records marked a collection | 869 / 202 | the same |

Generations equal, C b4b94e508f774914 (base 232s: C 4f9b2ae9015db039).

## What is left, by samples of the 20 000-letter run

`set_value_to_size_t\place` is now the heaviest (the queue, visited and chunks sets: 7 563 and 3 314 calls a collection, 0.7 extra
steps a call, so the price is the number of calls; the drain asks `visited` twice a record, about 2 %), then the name lookup of a
slot, the owned-region lookup, `valid_chain` at each collection and the page index made anew after chunks are freed (about 3 %
each). The name tables are hashed and mostly empty rows: walking only new rows would save about 2 %. There is no write barrier: a
store into a record is a plain C store, so the unwritten part of the sender's 845 root records cannot be known today.
