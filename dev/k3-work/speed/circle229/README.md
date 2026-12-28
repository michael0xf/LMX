# The circle for 229: what is slowest now (27 December, candidate of 228, /tmp/k3-coder-fast-j228b, gcc -O1; machine load about 14, so seconds are rough)

Scripts: `translate_profile.sh`, `callers.sh` (with `who.py`), `probes.sh`, `runs.sh`. Programs that are run: `../../finder/RUN-PROGRAMS-20261227.md`.

| # | What | G instructions | Seconds | Where it goes |
| --- | --- | --- | --- | --- |
| 1 | translation of the kernel unit | 155 | 98 | `Names\arena_slot\lookup` 26 % of time (14 % of instructions), `Printer\arena_place\field` 11–14 %; spread |
| 2 | the acceptance, all rows | about 2700 × 9.4 | 2801 for 1145 rows (26 December) | per row: translation 8.1 G or more, preparation 1.29 G, then TinyCC and the run |
| 3 | translation of Commander | 43.0 | 31 | lookup 33 %; **`declared_anywhere` with its callees 33 %** |
| 4 | translation of Mix's forms | 24.3 | 27 | lookup 55 %; **57–63 % of its asks come from `declared_else`** (the words of a refused call) |
| 5 | translation of astra_mcp | 13.8 | 10 | lookup 35 %; `Stub load_graph` 36 % |
| 6 | translation of an empty program (every row pays it) | 8.1 | 5.2 | **`Stub load_graph` 62 %** (Reader 43 %); lookup 20 %, `record_bind` 11 % |
| 7 | preparation of one row (`prepare.lm2`, built by TinyCC) | 1.29 | 0.6 | not profiled |
| 8 | `check_docs.lm3` in LM3 (not in the regular gate) | not measured | 283–308 (README of `tools/lm3`) | interpreted |
| 9 | `docs_spec_manifest.lm3`, `own_judge.lm3` | not measured | 4–30 (same README) | interpreted |
| 10 | the rules server while it serves | not measured | not written anywhere | |

First five by self time: unit: lookup, `arena_place field`, `place_named_declared`, `state_name` inline, `strchr`; Mix: lookup, `arena_place field`, `record_bind`, `malloc`, `level_name_slot declared_else`;
Commander: lookup, `GraphWalk walk_address met`, `arena_place field`, `place_named_declared`, `Splice`; astra_mcp: lookup, `record_bind`, `root_from_graph`, `arena_place field`, `walk_address met`.
The lookup itself is 1.0–1.7 tables and 1.2–2.5 probes a call (216 M calls on the unit, 75 M on Mix): its cost is the number of asks and the cache misses, not the table.

## Chosen first
The walks of the whole graph for one name (rows 3 and 4): one walk that gathers the declared names, then each question is one find; and the words of a refused `call_method` computed once, not twice.
After it row 6 (the graph read at every start): it is what 2700 rows of every night pay, and it wants a design (fable_pc).

## The declared names, tried (28 December)
Keyed by the arena's binds and collections the tables were gathered anew at 14 of 15 questions and it was a loss: Mix 24.3 → 26.7 G, Commander 41.7 → 46.4 G. The old walks are few (Commander 15, astra 3, unit 14, Mix 4 and 168 of `declared_else`) and stop early.
Keyed by the collections only it pays (Commander 41.7 → 35.6, Mix 24.3 → 22.9, astra_mcp 13.46 → 13.74, the unit 150.4 → 150.4); it is shared only when the whole table by the check build says no answer differs (`../declared/`).
