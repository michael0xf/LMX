# Where a letter spends its time (mac, 29 December; plan item 58, asked by opus)

Tree 232 (c2409cf9d + `opus/base232/232.patch` + `mac/copy-fail/apply.py`, C 01ffbff120bbdf0b), M1, macOS 26.4.1.
Program: `mac/wait-period/tests/pingpong.lm2` (a letter there and back, one at a time) with 200, 1200 and 20000 letters.

## Price of one letter there and back (`/usr/bin/time -l`, three runs; the difference of 1200 and 200 letters)

- instructions retired: **6.5 million**; cycles: about 4 million; wall: about 2 ms.
- The whole start of the program is about 14 thousand million instructions. The figure «6.6 ms a letter» given before
  (2.65 s for 200 letters) had the start in it: it was wrong.

## Turns and collections (lldb hit counts, 200 letters)

508 turns, 508 collections (`Collection\arena_thread\collect`, one at the end of every turn), 308 waits on the box's bell.
So a letter costs about 2.5 turns and 2.5 collections.

## Where the processor is (`sample`, 10 s of the 20000-letter run, 12764 samples not in a wait; samples, not instructions)

| group | share |
| --- | ---: |
| Arena: which chunk and which Array holds an address (`…to_ref_KernelChunk`, `…to_ref_KernelOwned`, the page index) | 37 % |
| Collection: marking and sweeping | 33 % |
| Names: lookup of a slot's name | 12 % |
| system (mmap/munmap, memset, signals) | 5 % |
| Modifiers, Ownership, Types, Records, Walk | 9 % |
| Message, Post, the mail itself | under 1 % |

The made Thread (the receiver) is inside the collection in 87 % of its samples and does not sleep; the sender in about half, and it
waits for the answer for 1135 samples.

## One collection of the ping-pong (opus's second question; counters written into the product's C, one collection at a time)

The collector marks **chunks**, not records: it sweeps whole chunks no marked record stands in and copies nothing (0 bytes moved).

Median of 200 collections each (after the first 20); the sender takes about one turn a letter, the receiver two.

| one collection | sender | receiver |
| --- | ---: | ---: |
| records marked | 869 | 202 |
| from: roots / waits list / TYPE rows / reserves / mail / names | 845 / 0 / 12 / 11 / 1 / 0 | 0 / 180 / 11 / 10 / 1 / 0 |
| of them already there at the previous collection | **all** | **all** |
| rows of the name tables walked (3 and 2 passes of `grow`), marking none | 3 168 | 2 112 |
| arena: first chain used / eternal chain used, not judged | 90 605 B / 0 | 103 552 B / 68 588 733 B |
| old bytes unchanged since the previous collection | 98 % | 99.998 % (68.7 MB) |
| chunks freed / capacity freed | 2 / 69 600 B | 3 / 73 696 B |
| chunks kept, capacity | 5 / 100 269 B | 5 / 100 269 B |
| the collector's own scratch | 99 096 B (given back and taken again each time) | 25 368 B |

«Whose address is this», calls per collection:

| asked | sender | receiver |
| --- | ---: | ---: |
| chunk by page (`…probe`) | 6 691 | 3 574 |
| `state_chunk\find`, all | 5 728 | 3 065 |
| of it by `swept` (is the pointer's target in the judged part; asked before each push) | 4 664 | 2 575 |
| of it by `keep` (keep the chunk of what is marked) | 1 037 | 411 |
| of it by `family` (the items of an Array) | 27 | 79 |
| owned-region lookups / set places | 961 / 5 713 | 507 / 1 762 |

So about 9 address questions a marked record.

## The same turn with no collection (`GT_OFF=1`, 200 against 1200 letters)

- a letter: **1.35 million instructions** against 6.54 million — the collections are about 79 % of the price of a letter.
- growth of the arenas per letter: used about 3.5 KB (sender 1 376 B a turn, receiver 1 071 B a turn, two turns), capacity about
  12.7 KB (a new chunk of 4.2–4.3 KB a turn: the sender 25 → 1 209 chunks in 1 200 turns).
- peak resident: 108 MiB at 200 letters, 127 MiB at 1200.

## The words (mac-finder/COLLECT-AFTER-TURN-058.md)

- Semantics en :3119 (ru :3120): «At the end of each turn … followed by collection of the owner's arena.» :3121: the remaining storage
  of a Message is released «eventually».
- DECISIONS :1205–1208: «Сборщик арены запускается на каждом `endturn` своего Thread.»
- kernel-implementation :379: at every `endturn`; :398: «owning scratch storage is rewound or freed».
- No threshold and no schedule is written; «nothing freed stays with the process» is nowhere in the repository. The kernel already
  skips a collection when nothing was allocated since the last one and while the interpreter stands in the arena.

**What follows.** The price of a letter is the full collection of the arena after every turn, not the mail: its lock, bell and copy
do not show. A sleeping lock and a wait with a deadline (item 58's tools) will cut idle wake-ups, not this price. Not measured: what one
collection marks (records of the arena) and the instructions of each function (macOS gives no such counter here).
