# Where the memory of a translation goes, and what writing the graph's text costs (speed, 25 December)

`who.py`, `run.sh` (in WSL): tool of 167b64bda (208), in204b. Instrumented peak 492 MB (plain about 400).

**Live at the greatest:** 414 MB from the library, 380 MB of it (92 %) the arenas' chunks. Inside the arenas, by the bytes
asked (an arena frees no single record):

| MB | asks | what | who asks |
| ---: | ---: | --- | --- |
| 145 | 1.65 M | the rows of the names relation | `Records arena_association row` (a name bound to an address) |
| 101 | 15 | the address table of names | `name_index create` 34, `widen_addresses` 67: the narrower tables stay, asked no more |
| 81 | 458 k | list records of the reader | `Reader state kind_head_level` (whether the builder needs them after is not looked into) |
| 66 | 4.23 M | value records | `Records arena_description_bytes_alignment ...` |

The library's own besides: the printer's text 11 MB, the graph walk's tables 8 + 4, the written text 6. Asked in all
6.35 GB, of which 3.6 GB are the graph walk's two tables taken and given back 213 k times each.

**The text of the graph:** `Writer` is in 6.4 % of the samples (of them its list writing 3.7 %): about 1.4 s of 21.5.

**Correction (the same night):** the table's arena rows are bytes ASKED, not held. The reader's list records are the
stack of open lists in the document's scratch arena, asked by nobody after the read and given back by Document close;
81 MB is their sum over 33 875 documents read one after another. Only the live chunks, 380 MB, were measured as live.
