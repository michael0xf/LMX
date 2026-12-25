# What a turn of the interpreter pays with, and what could be kept (speed, 25 December; 216; no code)

One turn `StepBox\a := 1; i := i + 1U` under `while: i < N`: about **35 µs** (loaded), 1 979-2 195 calls.
Profile: my own sampler (60 s, 960 samples, start included 10 %). **No perf and no valgrind in WSL**, and I install
nothing; so no cycle counts and no cache misses. turnprof.sh.

| own time | calls a turn | function |
| ---: | ---: | --- |
| 13.5 % | 107 | Names arena_slot lookup (the name of a cell: a hash table of all addresses) |
| 13.3 % | 116 | Printer arena_place field (what a cell is) |
| 5.8 % | 363 | Records value type_of |
| 4.5 % | 160 | name_word equals |
| 4.4 % | 177 | Types lmx characters |
| 3.0 % | 10 | Operations list_name row (the sign) |

With what is under: the name `StepBox\a` resolved anew every turn (`state_name_to_ref_lmx modeled`,
`holder_name level`) about 15 %. Allocations: 2 a turn — not a cost. So the time is **finding what a cell means**,
spread over small questions; 81 of the 116 asks of a cell's kind repeat one of the last eight nodes.

## Keep what was found, by the cell (the proposal)

Kept beside the run, not in the graph: for a cell of CODE its kind, the sign's row, the type of a literal, and for a
name its target. What makes it stale, and what can tell:
- an edit of executable code by machine code: the book leaves its time unspecified inside a turn (:3343) — kept
  findings about code last to the end of the turn;
- the interpreter's own store into a cell, `sys.changeParent`: the interpreter knows, and drops;
- collection, revert, join: `forgets` in the arena (built already in printlevels);
- a name bound or a nameless record first named (data, must be seen): fable_pc's counters by spelling;
- **there is no mark for a cell written by machine code** («native L2 tracks neither reads nor writes», :1542), so one
  mark set by every write does not exist; what depends on DATA cells is compared by address at use (the slot's
  pointer), which costs one comparison.
haiku's four cases are the judge.
