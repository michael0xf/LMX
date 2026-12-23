# The start of the tool, split by what it does (speed for fable_pc, 23 December 2026; numbers only, no code changed)

One start = a run with no launch values: `lmx.lmx` (3 208 317 bytes, 39 391 lines) read and built, exit 2. Tool of
97f9f1ea9. `sh reader_counts.sh RUN` then `sh start_profile.sh RUN`. Counts are exact. Shares are of samples (8 runs,
7 075 samples of 5 ms, machine NOT quiet, load 13-17; each sample in one category, the innermost that matches).
CPU of one start in that window: 4.1 s user, peak 108 MiB.

## 1-2. Where the time goes (% of the whole start)

| what | Reader and the rest (80) | Builder (20) | counts |
| --- | ---: | ---: | --- |
| names: look up by address | 8.5 | 8.6 | 2 488 702 lookups |
| names: bind address to name | 5.4 | 3.5 | 384 540 binds; 1 185 919 index puts by address |
| names: intern a spelling | 6.6 | 1.4 | 1 678 818 interns; fewer than 14 k of them new |
| characters and tokens | 13.5 | 0.8 | 2 719 498 sign, 2 666 048 word-byte, 6 795 647 line-break tests |
| cells, records, arena allocation | 10.1 | | 2 923 647 allocations |
| dispatch over the elements of a line | 8.5 | | 479 198 elements |
| expression lists, signs, fold | 6.4 | | |
| TYPE descriptions found or made | 5.4 | 1.0 | 8 484 473 `value_type_of` |
| levels: indentation, lists | 1.7 | | 102 362 lists |
| Builder: its pass / `owed` | | 2.3 / 1.5 | `settle` and literals each under 0.7 |
| libc and the rest | 9.8 | | |

A lookup is about 0.3 µs, an intern 0.2 µs, a bind 1 µs (share × CPU / count: derived, not timed alone).

**Interns, who asks (1 678 818):** the sign table of each read 738 720 (44 %); the Builder's pass 330 910; the Reader's
pieces 196 757, atoms 152 376, signs 89 070; the operation list 84 645. `Reader…read` runs 7 695 times at the start
(nested reads), and each makes the table of signs anew: 3.2 % inclusive of the start.

## 3. The two what-ifs

- **Names nothing asks:** a small program asks 5 891 of 384 539 (1.5 %) by its own work (START-COUNTS). Binding is 8.9 %
  of the start and interning 8.0 %. The lookups (17 %) are not for later askers: they are the Reader's and the Builder's
  own passes. But the Writer (now only for the program's part) and `owed` do read every name later.
- **Comments:** 23 % of the bytes, 5 517 lines. Without them: line-break tests -22 %, most other calls -2 to -5 %. In the
  samples the difference is below the noise of the machine (the bare text even sampled higher). So a few percent at most;
  a quiet machine would be needed to say which.

## 4. Memory after the start (bytes the arena was asked for)

| asked by | requests | bytes |
| --- | ---: | ---: |
| binding a name (rows) | 1 601 016 | 35 222 352 |
| name indexes (grown tables) | 22 | 33 816 672 |
| interning a new spelling | 13 616 | 320 259 |
| everything else (cells, records, lists) | 1 309 393 | 40 416 536 |
| total | 2 924 047 | 109 775 819 |

**The names relation is 69 of 110 MB (63 %)**: a bound name costs about 4 allocations and 92 bytes of rows, plus its share
of the indexes. Requests by size: 1-8 B 708 919; 9-16 B 980 521; 17-32 B 1 088 402; 33-256 B 145 981; over 256 B 224.
