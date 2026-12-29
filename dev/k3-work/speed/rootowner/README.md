# root_owner_write translates for minutes (231, 29 December; `run.sh`, `who.sh`; perf, gcc -O1)

85-126 s native, 280 MB, 260+ G instructions for a 15-line program.

* 92 % inclusive: `Walk state_owner_to_int_hidden taken` → `doubtful brought` → `gathered` → `node_kind_mark_to_int_active` (the closure of readers of a root owner).
* self: `Names arena_slot lookup` 126 G, `Printer arena_place field` 65 G, `Builder arena_place named_declared` 23 G, `reach` 18 G.
* 66 % of the lookups come from `Graph cell_asked_fill` under `place_field`, and 89 % of the `place_field` samples from the `reach` recursion: the field answers of the cells are filled again and again while reach walks the same groups.
