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

**What follows.** The price of a letter is the full collection of the arena after every turn, not the mail: its lock, bell and copy
do not show. A sleeping lock and a wait with a deadline (item 58's tools) will cut idle wake-ups, not this price. Not measured: what one
collection marks (records of the arena) and the instructions of each function (macOS gives no such counter here).
