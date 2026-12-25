# Head places and hidden inputs: facts (fifth's request; finder; read only)

Bases: main 7a5685e3b; join205 worktree, committed HEAD 105aabc86, with UNCOMMITTED edits in lmx-dev/kernel-3/kernel/walk.lm2 (+90/-4) and layout.lm2. Lines are given as HEAD / WT (working tree). store_bare.lm2 is on main (dev/k3-work/fifth/store/tests/store_bare.lm2), not in 105aabc86.

## (1) Does coder's list know which places a body writes?
- layout.lm2:1079 (HEAD 1073) `HeadPlaces`: fields names, sources, occurrences, kinds, count, room; a row is a name, its occurrence number, its source, its kind.
- layout.lm2:1080–1081 (comment): kind 0 = the value of the place; kind 1 = the address of the source's record.
- layout.lm2:1108 `head_places :@HeadPlaces` is the walk's state field.
- HeadPlaces has no field for read or write: a row cannot say that a body writes a place.
- walk.lm2:16283–16299 (WT; `held`) answers 1 where a row of this name and occurrence stands.
- walk.lm2:16300 (WT; HEAD 16297) `state_head_place_source_kind_to_int\added` appends a row once, and answers 2 when memory is short.
- Callers of `added`: walk.lm2:15828 (in `advance`, a call through a variable of the root, kind 0); walk.lm2:16446 (in `spot`, copy-merge name, kind 2); walk.lm2:16452 and 16458 (in `spot`, kind 0).
- walk.lm2:16347 (WT; HEAD 16344) `state_root_places_to_int\opened` fills the head with `lm_w_<name>` for rows that are kind 2 (reads `kinds[row] = 2` at 16391–16392).
- The read/write split is made only in the writer `spot` (walk.lm2:16443–16456 WT): `lm_c_` (copy), `lm_w_` (written place), using `state\reading` (`Walk\state_reading_to_int\note`); it is written as text, not stored in HeadPlaces.
- walk.lm2:9511–9535 (WT; HEAD 9508) `state_node_text_size_to_int\writes` is the one store check of a body: it scans cells of a node, recurses into frames and groups, and returns 1 on a statement whose head is one of `:= += -= … ++ --` with left atom equal to the name (depth limit 4096).

## (2) Where a callee's hidden input is read in the caller
- walk.lm2:18268 (WT; HEAD 18245) `hidden:` (in the writer of calls): passes the address of each owner's place above the callee's group as a hidden actual, or writes a head local when the place is foreign to the caller.
- walk.lm2:18373 (WT; HEAD 18350) writes the head line `    lm_h<serial> :` into `state\heads`, which is the head of the method being written (layout.lm2:1394–1395 comment: "the locals at the head of the method being written (lm_h1 ...)") — that is the body that holds the call.
- walk.lm2:18385 (WT; HEAD 18362) `held_value :int Walk\state_slot_text_to_int\graph_input(...)` is the read; if it answers -1 the initial value is used (18388 WT).
- walk.lm2:18138 (WT; HEAD 18115) `graph_input`: answers -1 when the input is a `const` place or the cell is not a record (WT 18141–18146); answers -1 when `input_named() = 0` (WT 18147).
- walk.lm2:18065 (WT; HEAD 18042) `input_named`: looks at the names of the callee body (state\bind_callee) for state\want_name; its comment says it checks names, not stores; it answers 1 where it cannot tell.
- walk.lm2:18162–18166 (WT; HEAD 18139–18143): sets `state\graph_type`, `state\graph_text`, `state\graph_soft := 1`, calls `graph_place`, then clears graph_soft.
- walk.lm2:19870 (WT; HEAD 19800) reads `state\graph_soft` in `graph_place` (heading at WT 19792; HEAD 19754) so that a read that finds no program graph leaves the declared value.
- Does anything at the head read look at stores in the body? Only `state_node_text_size_to_int\writes` (WT 9511) is called from the hidden path, at walk.lm2:18329 (HEAD 18306), and only when the place is declared with `context:` (`declared_context`), it is owned above the callee, and it is not contextual. Nothing else on this path looks at stores.

## (3) store_bare.lm2 (dev/k3-work/fifth/store/tests/store_bare.lm2)
- The caller `StoreBare\run` writes `Shared\p := @(Shared\cell)` (line 16 of the case).
- The callee `Shared\use\one` reads `p@` (line 10 of the case: `return: p@`); `Shared` declares `p :@int` with no value (line 6).
- The read goes through `graph_input` (WT 18138) with `input_named` = 1, because `one` names `p`.
- No `context:` on `p`, so `state_node_text_size_to_int\writes` (WT 9511) is not reached: the store `Shared\p := …` in the caller is not looked at by the head read.
- Facts only; the run result was not checked (no WSL, no build).
