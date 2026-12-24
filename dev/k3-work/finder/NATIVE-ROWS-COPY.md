# Native rows in the copier: what scans, who binds, what the copier writes (fifth's request, join200)

Base: C:/Nyasha_Planet/worktrees/join200 (commit 9cfe2b026), read only. Line numbers are of that base.

## 1. What finds a row's method by a SCAN today

- graph_transfer.lm2:500 and :543 — `NativeRows\source_destination_from_to_to_int\carried` is asked for each copied Structure (per copy, inside `copy:` at :377).
- native_rows.lm2:181–201 `carried` — finds the row by `Tables\arena_key\native(source old)` (tables.lm2:47–51, a list lookup `head\lookup(roots\native)`), then reads the row by its number in `c.lm_native_rows` (:191–199). No scan there.
- tables.lm2:52–70 `Tables\arena_key\native_row` — a name index by address (`roots\native_index`), built once; falls back to a walk of the rows when no table could be made (comment :54–56).
- native_rows.lm2:92–170 `arena_root_from_to_to_int\bound` — SCAN: for each row, a linear loop over the module names (`while: each < past_module … if: names[each] = first`, :150–160).
- native_rows.lm2:60–91 `arena_base_from_to_word_names_modules_count_to_int\listed` and :119–130 — SCAN of the root's cells for the modules.
- native_rows.lm2:43–55, :161, :249 `arena_base_bytes_count_from_to_found_met\reached` — walk over the modules by path to reach a method.

## 2. Who BINDS rows anew in a made Thread

- stub.lm2:380 (in `begin:`, stub.lm2:296): `NativeRows\arena_root_from_to_to_int\bound(arena root bound_already length(root) system_items)` — at the start of a made Thread, after `Thread\item_to_int\enter(thread)` (stub.lm2:368); the comment says the rows are bound "now that the graph is here".
- stub.lm2:212 (in `program_to_ref_lmx:`, stub.lm2:167): binds the kernel's rows at the reading of the kernel text; the comment says the program's rows are bound at `begin`.
- native_rows.lm2:223 `arena_root_bytes_count_number\installed` — binds one row by its path; who calls it was not traced.
- thread.lm2: no direct binding line found (grep for native/bound/row).

## 3. What the copier writes into the destination today

- graph_transfer.lm2:507 — `copied :@byte Records\arena_description_source\write(destination carried_type source)`: the copied Structure's record, written into the destination arena.
- graph_transfer.lm2:500 and :543 — when `carried` returns non-zero for a copied method, the copier fails (`(fields\error)@ := 3`); otherwise the row is kept.
- native_rows.lm2:201 and :203–221 `arena_method_number\kept` — writes a `{size_t number}` record of the row into the destination arena (`Records\arena_description_source\write(arena sized …)`, :209) and then `Tables\arena_key_value\native(arena method row)` (:221), which stores it in the destination's native table (tables.lm2:84–101).
- Not traced here: whether the copier writes the bodies (`GraphTransfer\context_copied_body\carry`, graph_transfer.lm2:496–506 and :543–550) before or after the row.

Caveat: fifth asked for the copier's writes; this lists the calls found by reading, not a run.
