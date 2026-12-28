# All live arena memory after the start of the tool (j231b, no arguments; 28 December; `run.sh`, full list `run-j231b.txt`)

Live: **152.6 MB asked in 3 510 814 allocations**; padding 0.6 MB; owner entries 34 799 = 0.8 MB. Resident 207 MB (the Reader's 47 MB, given back to the heap, are in it). Chunks' unused room 31 MB (reserved, not asked).

| kind | allocations | MB | what the contract asks | what is over |
| --- | --- | --- | --- | --- |
| name rows, 88 B each (type word, header 24, key/value/next 24, two boxed type words) | 876 160 | 77.1 | nothing: a name is one entry of the table | **77 MB** |
| name tables of pairs (one reserve of 2^21 places of 16 B) | ~17 | 34.1 | 16 B a name: 14.0 | ~20 MB |
| Structures: header (8 + 24 B) and storage of 8 B a field (`Graph arena_parent_count create`) | 1 018 767 | 24.6 | type + header + 8 a field | not split yet |
| **fillers: every new field gets its own 8-byte `absent` record** (the loop of `Graph create`), mostly overwritten and left dead | 990 408 | 7.9 | none for a field that is filled at once | ~8 MB |
| values, literal texts and their type records (Reader's atoms, Literal, negative magnitude) | ~572 000 | ~8 | {type value}, a distinct spelling once | not split yet |
| Builder's root rows | 25 442 | 0.8 | | |
| kernel tables (Tables, NativeRows) and the rest | ~10 000 | ~0.5 | | |

Of the names (coder, `BUILDER-RECORDS-20261228.md`): 714 220 are of records that cells hold, 13 092 of the strings themselves, 137 802 of dead drafts of declarations (~12 MB of rows).
Binds: 876 219 at the start; a small translation adds 18 050; no checkpoint mark, revert or collect in either.

**Spellings held twice** (the owned byte records of the live arenas, `run-j231b-spellings.txt`): 34 799 records, 26 007 distinct in their arena, **8 792 held again** (104 kB of 1.6 MB of payload; with a header and an owner entry each about 0.6 MB). The most repeated: `\n`, 256 times. Across the arenas of Threads: not counted yet.
**The reading's scratch**: 4 094 arenas given back, 40.4 MB, of which one is 37.4 MB (the largest text); peak asked 187 MB for 154 live: giving back per text saves nothing.
**The guard**: `run.sh TOOLFOLDER [small|unit TREE]` prints the table of kinds.

## The kernel translating itself, at the greatest live moment (28 December, `peaks.sh`; outputs `peak-j231b.txt`, `peak-jg1.txt`)

| | j231b | jg1 (names in the table, fillers gone) |
| --- | --- | --- |
| live at peak | 551 MB in 12.2 M asks | 388 MB in 7.0 M |
| process resident, greatest | 667 MB | 497 MB |
| name rows | 212 | 0 |
| name tables | 35 (+ one 67 MB widening, in "other") | **168: of it about 84 MB are old copies left by doubling** (`RowTable table_width grow` 134 MB in 12 asks, `kind_parent_next` 34 MB in 8) |
| Structures | 73-77 | 78 |
| text records (literals, the printed C) | 52 | 53 |
| Reader's lists alive at the peak | 42 | 45 |
| absent fillers | 23 | 0 |

Next largest after the names in jg1: the name tables' dead copies (84 MB), Structures, printed text records.
