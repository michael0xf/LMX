# The 380 `define:` lines move to L2 — the migration plan (CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Helper, 5 Dec 2026. READ-ONLY on the WSL clone `/opt/apps/LMX` at HEAD `e91aa40ee96a7ec4c042163918b6c10745f01639`; accepted stage `build2/opus-lw/stage-linux-s5-15`. No edits, no builds, no commits. Scratch: `/tmp/l2forms/constants/` (the worked first batch, the probes); scripts `C:\Users\mtkra\AppData\Local\Temp\lmx_census\constants\s1.sh … s6.sh`. Receipt: this file. Inputs: the shape census `l1-live-headers-shape.md` (per-header counts, §1), the L2-forms probes `l2-forms-probes.md` (P3c/P3d: `define:` in a machine module; `--header` → generated header → C `#define`), the design `design/l1-to-l2/DESIGN-L1-TO-L2.md` (decision 3: constants move now; consumers read the generated header).

---

## 0. The mechanics every batch rides on (all verified)

1. **The authored source of every hand-written header is a fputs string in `selfbuild/tools/build.lm2`.** `bld_decls` writes the 36 l2src headers (`names[0..35]`, build.lm2:2260-2296, the write loop :2314-2334, dispatch `decl_write` :2089-2223) and the l1src ones via kinds 39-50; `decl_arena_blocks` (:1283-1292) is lmx_arena_blocks' text — the two defines live in the fputs at **build.lm2:1284**. The tracked `seed/linux/base/src/**/*.h.lm1` are snapshots of that output (seed/README: made by `tools/seed_refresh.sh` from an accepted stage). So *a define migration edits `selfbuild/tools/build.lm2` + the owner `.lm2` unit*, never the seed by hand; the seed refreshes after acceptance.
2. **A unit's defines reach C only through `--header`.** With `header=1`, `bld_machine_module_parts` passes `--header src/l2src/STEM.h.lm1` (build.lm2:1204-1205) and l2trans puts the unit's `define:` lines into that generated header (P3c); the emitted body predefs it (`predef: "STEM.h.lm1"`, seen on the scratch body). With `header=0` the defines would stay inline in the body only — unreadable by other TUs. The flag per unit: build.lm2:3538-3636 (lmx_arena_blocks is `0` at **:3544**; lmx_pool/list_owned/value_owned/graph/walk_values/p0_parser/p0_own/p0_text/p0_scan are already `1`).
3. **Name collision forces the abi rename.** A hand-written header `X.h.lm1` and a generated header of unit `X.lm2` are the SAME path (`src/l2src/X.h.lm1`); with header=1 the unit's output would overwrite the hand-written text. The live precedent is the abi-twin shape: `l2_machine_types.lm2` → generated `l2_machine_types.h.lm1` beside the hand-written `l2_machine_types_abi.h.lm1` (census §3a). Hence **pattern R** below for the 21 headers whose stem has a same-name unit.
4. **`l1trans` refuses import cycles; the L2 frontend tolerates them.** Probe: abi header predefing the generated header that predefs the abi back → l2trans exits 0, l1trans fails `import cycle l2src/lmx_arena_blocks_abi.h.lm1`. Therefore the frozen headers of pattern F must NOT gain a predef of their owner's generated header (the owner predefs them back); the consumers gain it instead.
5. **`define:` accepts flat L1 tokens only.** `define: LM_UNUSED(x) ((void)(x))` and `define: A (1 + 2)` are refused: `define accepts flat L1 tokens` (probe, frame=define). Flat single tokens pass and land verbatim (`0xFFFFFFFFU`, `256U` probe). Over all 380 defines exactly **2** carry non-flat text: `LM_UNUSED(x) ((void)(x))` (p0.h.lm1:3) and `LMX_DEC_TEXT_MIN (DECNUMDIGITS + 14)` (lmx_dec.h.lm1) — the second is a removal rider; the first stays with p0.h (§2, the bound rule).
6. **A pure constants unit does not translate today.** A unit with only `define:` lines, `--library` and no `--machine` export → `l2_eternal_driver: exit 1` (probe `probe_codes.lm2`). So there is no constants-unit-without-functions form; each header's defines go to a unit that already has (or gains) machine exports.
7. **Predef resolution is by file name, so most consumers need no edit.** Consumers predef the plain name (`predef: "l2src/lmx_arena_blocks.h.lm1"`; hand-written headers use the short form, `lmx_arena.h.lm1:2`). After pattern R the plain name IS the generated header, which predefs the abi header — types, fnptrs, prototypes and the defines all arrive through the same path. Verified: `lmx_post.lm2:656` reads `c.LMX_ARENA_BLOCKS_OK` through the chain `lmx_post.lm1` → `lmx_graph.lm1.h` (lmx_graph.lm2:33 predefs the arena header) → `lmx_arena.lm1.h` → `lmx_arena_blocks.lm1.h` → abi; no line of `lmx_post.lm2` changes.
8. **The C runtime is one TU** (`driver.c`, 6.9 MB): the generated C headers are included inline at each unit's region (e.g. `#include "l2src/lmx_arena.lm1.h"` at driver.c:879, which transitively includes the arena_blocks C header), and bodies follow later (first macro uses at driver.c:85634, 90198). The include position of a header is the position of its `predef:` line in the including text — textual order is preserved end to end.

---

## 1. THE TABLE — the 31 headers that carry the 380 defines

Owner = the selfbuild unit whose machinery the codes belong to (implementer first, readers listed when no implementer exists). "Lands" = where the `define:` line is after the batch. "Consumer edits" = `.lm2` units that must add a predef of the owner's generated header (pattern F only; pattern R consumers are edit-free by fact 7). Counts from `l1-live-headers-shape.md` §1; consumers from scratch `name_users.tsv` (word-grep over `selfbuild/src`, `*.lm2`).

### Pattern R — stem collides with an existing unit (21 headers, 157 defines): rename hand-written → `X_abi.h.lm1`, owner unit predefs the abi name, defines move into the unit, build flag 0→1, generated header takes the plain name; NO consumer edits.

| header | df | owner unit (exists, file) | lands | consumers read after |
|---|---|---|---|---|
| l2src/lmx_arena_blocks.h.lm1 | 2 | lmx_arena_blocks.lm2 (selfbuild/src/l2src/, 5813 B; defines all 5 listed fns + tail, :44-:116) | unit → generated `lmx_arena_blocks.h.lm1` (plain) | lmx_post.lm2:656 (c.), lmx_arena.lm2:31 (body predef), lmx_pool.lm2, lmx_gc_graph.lm2:16 — all unchanged |
| l2src/lmx_child.h.lm1 | 2 | lmx_child.lm2 | unit → gen header | lmx_root, lmx_settle, lmx_turn, lmx_child — unchanged |
| l2src/lmx_ids.h.lm1 | 22 | lmx_ids.lm2 (build.lm2:3576) | unit → gen header | lmx_ids, l2_driver, lmx_walk_values — unchanged |
| l2src/lmx_implements.h.lm1 | 33 | lmx_implements.lm2 (78 exports, build.lm2:3585) | unit → gen header | 25 reader units (l2_frontend_*, lmx_*, l2_driver) — unchanged |
| l2src/lmx_manager.h.lm1 | 3 | lmx_manager.lm2 | unit → gen header | lmx_manager_running, lmx_orphan, lmx_root, lmx_settle, lmx_thread — unchanged |
| l2src/lmx_orphan.h.lm1 | 5 | lmx_orphan.lm2 | unit → gen header | lmx_orphan, lmx_root — unchanged |
| l2src/lmx_post.h.lm1 | 9 | lmx_post.lm2 | unit → gen header | l2_driver, l2_frontend_lower, lmx_gc, lmx_orphan, lmx_post, lmx_root, lmx_service, lmx_settle, lmx_thread — unchanged |
| l2src/lmx_reparent.h.lm1 | 4 | lmx_reparent.lm2 | unit → gen header | lmx_orphan, lmx_reparent, lmx_thread — unchanged |
| l2src/lmx_root.h.lm1 | 11 | lmx_root.lm2 | unit → gen header | l2_driver, l2_graph_tool, lmx_root — unchanged |
| l2src/lmx_schedule.h.lm1 | 5 | lmx_schedule.lm2 | unit → gen header | l2_driver, lmx_manager_running, lmx_orphan, lmx_root, lmx_schedule, lmx_thread — unchanged |
| l2src/lmx_scratch.h.lm1 | 5 | lmx_scratch.lm2 | unit → gen header | lmx_graph_run, lmx_implements, lmx_scratch, lmx_walk_values — unchanged |
| l2src/lmx_service.h.lm1 | 5 | lmx_service.lm2 | unit → gen header | 8 reader units — unchanged |
| l2src/lmx_settle.h.lm1 | 5 | lmx_settle.lm2 | unit → gen header | lmx_root, lmx_settle — unchanged |
| l2src/lmx_source_names.h.lm1 | 1 | lmx_source_names.lm2 (build.lm2:3581) | unit → gen header | the 46 predef readers of the header — unchanged (`LMX_SOURCE_SEPARATOR_PORT` itself has no .lm2 reader: 5 Dec addition, moves as-is) |
| l2src/lmx_thread.h.lm1 | 7 | lmx_thread.lm2 | unit → gen header | 8 reader units — unchanged |
| l2src/lmx_turn.h.lm1 | 5 | lmx_turn.lm2 | unit → gen header | l2_graph_tool, lmx_thread, lmx_turn — unchanged |
| l2src/lmx_call.h.lm1 | 9 | lmx_call.lm2 | unit → gen header | lmx_call, lmx_thread, lmx_walk_values — unchanged |
| l2src/lmx_gc.h.lm1 | 4 | lmx_gc.lm2 | unit → gen header | lmx_gc, lmx_gc_graph, lmx_turn — unchanged |
| l2src/lmx_graph_copy_owned.h.lm1 | 7 | lmx_graph_copy_owned.lm2 | unit → gen header | 8 reader units — unchanged |
| l2src/lmx_merge_owned.h.lm1 | 4 | lmx_merge_owned.lm2 | unit → gen header | l2_driver, lmx_merge_owned — unchanged |
| l2src/lmx_types.h.lm1 | 9 | lmx_types.lm2 (build.lm2:3579) | unit → gen header | lmx_types (sole name user; 46 units read the header's types) — unchanged |

### Pattern F — frozen header whose owner predefs it back, or no same-stem unit (6 headers, 206 defines): the hand-written header keeps its name and its text loses the defines (except the one bound define of p0.h); the owner unit (existing or flag-flipped, no stem collision) gains them; every unit whose text reads a moved name adds `predef: "l2src/<owner>.h.lm1"`.

| header | df | owner unit | lands | consumer edits (units adding the owner predef) |
|---|---|---|---|---|
| l1src/p0.h.lm1 | 87 (86 move; 1 stays) | p0_parser.lm2 (already header=1; owns `lm_p0_layout_scan_*`: 2 fns; the P0 family's core; p0_scan/p0_text/p0_own read its header) | unit → generated `l2src/p0_parser.h.lm1` | 20 units (list: l1_backend_emit, l1_backend_state_helpers, l1_backend_text, l2_frontend_{context,coords,core,emit,helpers,intern,lower,resolve,types,useplan,values,views}, l2_graph_build, l2_graph_retype, l2_graph_tool, l2_receiving_source, p0_parser-exempt) |
| l2src/lmx_walk.h.lm1 | 97 | lmx_walk_values.lm2 (already header=1; `fn: lmx_walk_run` at :4751 — the walker's implementer) | unit → generated `l2src/lmx_walk_values.h.lm1` | 18 units (l2_consumer_uses, l2_driver, l2_frontend_{core,emit,lower,useplan,values}, l2_graph_tool, l2_receiving_source, lmx_call, lmx_graph, lmx_graph_copy_owned, lmx_graph_run, lmx_ids, lmx_implements, lmx_merge_owned, lmx_root, lmx_thread) |
| l2src/lmx_value.h.lm1 | 6 | lmx_value_owned.lm2 (already header=1, build.lm2:3560) | unit → generated `l2src/lmx_value_owned.h.lm1` | 10 units (l2_driver, l2_frontend_core, l2_frontend_lower, lmx_arena, lmx_gc_graph, lmx_graph, lmx_graph_copy_owned, lmx_graph_run, lmx_implements, lmx_walk_values) |
| l2src/lmx.h.lm1 | 6 | lmx_pool.lm2 (already header=1, build.lm2:3538) — the pool-role codes | unit → generated `l2src/lmx_pool.h.lm1` | 11 units (readers of `LMX_POOL_ROLE_*`: lmx_arena, lmx_graph_copy_owned, lmx_value_owned, l2_driver, l2_frontend_emit, l2_graph_tool, lmx_arena_refs, lmx_graph, lmx_graph_run, lmx_implements, lmx_walk_values). `LMX_ARRAY_NOMEM/INVALID`, `LMX_POOL_ROLE_DENSE` have no .lm2 reader — move as-is (their removal is a separate question to the author) |
| l2src/lmx_win32_api.h.lm1 | 3 | lmx_platform.lm2 (exists; currently header=0 → flip) | unit → generated `l2src/lmx_platform.h.lm1` | 2 units (lmx_manager_running, lmx_manager_running_lane). `INFINITE 0xFFFFFFFFU` has no .lm2 reader. Deferring this header to the Windows-line catch-up is acceptable (it is the win32 door, byte-identical in both seeds) |
| l2src/lmx_primitive.h.lm1 | 7 | lmx_thread.lm2 (nearest owner: reads OK/FAIL/THROWN at :450-:470; the registry fns have no L2 implementer) | unit → generated `l2src/lmx_thread.h.lm1` (exists after B4) | 2 units (l2_frontend_core, lmx_walk_values). Fallback if the author prefers: defer with the registry's owner decision. Order note: after B4 (thread's rename) |

### No L2 owner — removal riders (4 headers, 17 defines), design decision 2 (per-file author confirmation), NOT migrated:

| header | df | note |
|---|---|---|
| l2src/lmx_interp.h.lm1 | 8 | zero-predef header; legacy L3 interpreter route |
| l2src/lmx_deliver.h.lm1 | 6 | zero-predef header; all 6 codes unread by the line |
| l2src/lmx_dec.h.lm1 | 2 | zero-predef header; `LMX_DEC_TEXT_MIN (DECNUMDIGITS + 14)` is non-flat (fact 5) and would be refused in L2 today |
| l2src/lmx_dec_config.h.lm1 | 1 | `DECNUMDIGITS 34`, read only by lmx_dec.h.lm1's own defines (cross-header macro use) |

Totals: 157 (R) + 206 (F) + 17 (riders) = 380 (s1/s3 outputs; census total confirmed).

---

## 2. C-side preservation (the `#define` must stay, and must precede its uses)

- **Where the C `#define` comes from after the migration**: the owner unit's generated `.h.lm1`, lowered by l1trans into `headers/l2src/<stem>.lm1.h` (pattern R: the SAME C path as today's hand-written header; pattern F: a new/existing `headers/l2src/<owner>.lm1.h`). Worked proof in §4: `#define LMX_ARENA_BLOCKS_OK 0` / `#define LMX_ARENA_BLOCKS_INVALID 1` verbatim, with the abi include line placed ABOVE them (the predef precedes the defines in the unit, l1trans preserves textual order).
- **Array bounds / sizeof — the full line scan (scratch s4)**: the ONLY macro used in a bound position on the whole line is `LM_P0_LAYOUT_DELIMITER_STACK_LIMIT` (defined p0.h.lm1:66, used p0.h.lm1:303-305 as three fixed-array bounds in the frozen record `LmP0LayoutScan`; emitted at `headers/l1src/p0.lm1.h:293-295` as `size_t delimiter_indent_stack[LM_P0_LAYOUT_DELIMITER_STACK_LIMIT];` etc.). All other `[...]` bounds in the line sources are runtime expressions (`[c.lm_compiler_ml_find(...)]` — l2_frontend_emit.lm2:5056 etc.), and every `c.sizeof(...)` takes a TYPE, never a macro. **Consequence**: that one define does NOT move in B10 — it stays in p0.h.lm1 with the frozen record it bounds (an L1-only piece of the record text, released with the kernel stage). No include-order edit is needed anywhere else: no C header carries a macro bound, and no TU reads a moved macro before the owner's header include (driver.c's include of the arena chain at :879 precedes the first uses at :85634/:90198).
- **Duplication guard**: after pattern R the abi header carries NO defines and the generated header carries them — exactly one defining header per name. The per-batch diff (§5) checks `grep -rl '^#define NAME' headers/ | wc -l` = 1.
- **The old C content that does not move** (struct/fnptr/enum/prototypes) stays in the abi header (R) or the frozen header (F) — untouched by these batches, per design decisions 4-5.

---

## 3. THE BATCHES (candidates; each = one helper patch → coder review → WSL candidate → products equal → commit → seed refresh)

Sizes follow ownership, not a fixed count; the three giants run alone (a batch touches one mechanism at a time).

| batch | headers (df) | pattern | owner units touched | notes |
|---|---|---|---|---|
| B1 pilot | lmx_arena_blocks (2) | R | lmx_arena_blocks.lm2 | worked end-to-end here (§4) |
| B2 | lmx_child (2), lmx_turn (5), lmx_settle (5), lmx_orphan (5) | R | the 4 units | small state modules |
| B3 | lmx_schedule (5), lmx_service (5), lmx_manager (3), lmx_source_names (1) | R | the 4 units | |
| B4 | lmx_call (9), lmx_thread (7), lmx_reparent (4), lmx_scratch (5) | R | the 4 units | thread's rename must precede B7 |
| B5 | lmx_gc (4), lmx_merge_owned (4), lmx_graph_copy_owned (7), lmx_root (11) | R | the 4 units | |
| B6 | lmx_post (9), lmx_types (9), lmx_win32_api (3) | R + F | lmx_post.lm2, lmx_types.lm2, lmx_platform.lm2 (flip) | win32 may defer to the Windows catch-up |
| B7 | lmx_ids (22), lmx_value.h (6), lmx.h (6), lmx_primitive.h (7) | R + F | lmx_ids.lm2; consumers of value/lmx.h/primitive codes (+10/+11/+2 predef edits) | value/lmx.h owners already header=1 (lmx_value_owned, lmx_pool); lmx_primitive's owner is lmx_thread — its generated header exists after B4, so B4 must land first |
| B8 | lmx_implements (33) | R | lmx_implements.lm2 | alone: 33 codes, 25 readers |
| B9 | lmx_walk.h (97) | F | lmx_walk_values.lm2 + 18 consumer predef edits | alone: the largest macro set |
| B10 | p0.h (86 move + 1 bound stays) | F | p0_parser.lm2 + 20 consumer predef edits | alone: the P0 surface; the bound define stays with `LmP0LayoutScan` (§2) |
| riders | lmx_interp (8), lmx_deliver (6), lmx_dec (2), lmx_dec_config (1) | — | none | decision 2 removals; author confirms per file |

Header counts: B1-B10 cover the 27 migrated headers (1+4+4+4+4+3+4+1+1+1); 4 headers ride the removal list.

The per-header edit checklist (R): (a) build.lm2 `decl_*` fputs loses the `define:` lines; (b) build.lm2 `bld_decls` `names[k]` entry renamed to `X_abi` (both the src and the headers path derive from it, build.lm2:2316-2334); (c) owner unit's own `predef:` → `"l2src/X_abi.h.lm1"`; (d) defines added at the unit's top; (e) build call flag 0→1. (F): (a) decl_* fputs loses the defines (p0: all but the bound one); (b) owner unit gains them; (c) the name-level consumer units gain `predef: "l2src/<owner>.h.lm1"`; (d) flag flip only when the owner is header=0 (platform).

---

## 4. THE FIRST BATCH, worked end-to-end (scratch; every artifact shown)

State emulated in `/tmp/l2forms/constants/root/` (the post-batch files): `l2src/lmx_arena_blocks_abi.h.lm1` = the hand-written header minus the two defines; `l2src/lmx_arena_blocks_batch1.lm2` = the owner unit with `predef: "l2src/lmx_arena_blocks_abi.h.lm1"` + `define: LMX_ARENA_BLOCKS_OK 0` + `define: LMX_ARENA_BLOCKS_INVALID 1`.

1. **The current hand-written header's defines** — `seed/linux/base/src/l2src/lmx_arena_blocks.h.lm1:3-4` (identical text in build.lm2:1284, the true source).
2. **The new define: lines in the owner unit** — scratch `root/l2src/lmx_arena_blocks_batch1.lm2:17-18`, after the predef:
   `define: LMX_ARENA_BLOCKS_OK 0` / `define: LMX_ARENA_BLOCKS_INVALID 1`
3. **Translate the owner unit with the build's exact words + --header** (the stage frontend, cwd = the unit root):
   `l2trans.exe 0 entry 0 -- --library --machine lmx_arena_blocks_tail --machine lmx_arena_blocks_push --machine lmx_arena_blocks_remove --machine lmx_arena_blocks_can_move --machine lmx_arena_blocks_move_all --machine lmx_arena_blocks_dispose_all --header l2src/…h.lm1 l2src/…lm2 l2src/convert.lm2 l2src/primitive.lm2 l2src/…lm1`
   → `l2_eternal_driver: 42 checks, 0 roots`, exit 0. Emitted `l2src/lmx_arena_blocks_batch1.h.lm1:6-7`:
   `define: LMX_ARENA_BLOCKS_OK 0` / `define: LMX_ARENA_BLOCKS_INVALID 1` (the header also carries `predef: "l2src/lmx_arena_blocks_abi.h.lm1"` at :3 and the six export prototypes). The emitted body predefs its own generated header (`predef: "lmx_arena_blocks_batch1.h.lm1"`, body :2) — so `lmx_arena.lm2:31`'s predef of the arena_blocks BODY keeps resolving after the flag flip.
4. **The C `#define` via l1trans** — `l1trans.exe l2src/lmx_arena_blocks_batch1.h.lm1 l2src/lmx_arena_blocks_batch1.lm1.h` → exit 0; the C header, verbatim:
   ```
   /* generated by l1trans from l2src/lmx_arena_blocks_batch1.h.lm1 */
   #ifndef LM_H_l2src_2Flmx_5Farena_5Fblocks_5Fbatch1_2Eh_2Elm1
   #define LM_H_l2src_2Flmx_5Farena_5Fblocks_5Fbatch1_2Eh_2Elm1
   #include <stddef.h>
   #include "l2src/lmx_arena_blocks_abi.lm1.h"
   #include <stdlib.h>
   #define LMX_ARENA_BLOCKS_OK 0
   #define LMX_ARENA_BLOCKS_INVALID 1
   ...
   int lmx_arena_blocks_push(LmxArenaBlock ** l2_p1_0_head, LmxArenaBlock * l2_p1_1_block);
   ```
   And `l1trans` on the abi header gives the abi C header: `typedef struct LmxArenaBlock LmxArenaBlock;`, `typedef void (*LmxArenaBlockDisposer)(void * base, size_t n);`, the struct, the five prototypes — no defines.
5. **What the consumers read after** — the plain C path `headers/l2src/lmx_arena_blocks.lm1.h` is now the GENERATED header's C (defines at its top, abi included above them). Chains verified: `lmx_post.lm2:656` reaches the macro via lmx_graph → lmx_arena → arena_blocks (fact 7); `lmx_gc_graph.lm2:16` and the hand-written `lmx_arena.h.lm1:2` predef the plain name → gen header → abi → struct + disposer; `lmx_pool.lm2` needs only the struct (no constant use); `lmx_arena.lm2:31` predefs the body, which predefs the gen header. **No consumer line changes.** Today's single C header (defines+fnptr+struct+protos in one file, stage `headers/l2src/lmx_arena_blocks.lm1.h`) becomes two: abi (fnptr+struct+protos) + generated (defines+protos); the define SET over `headers/` is unchanged.
6. **Live-consumer check of the task's simplification hint** — lmx_arena_blocks is NOT one of the nine zero-predef headers: the header has 5 predef consumers (census §2) and its two defines have live readers (`lmx_post.lm2:656`; the rest are the owner's own ~25 reads, e.g. :31, :37, :46). The "no consumers to verify" shortcut does not apply — but the consumer verification still costs nothing (fact 7).

## 5. Per-batch verification (the candidate on WSL)

1. Build the candidate: commit the batch, then `bash dev/leaf_writer/opus/l1/start_pf_s5.sh NEW_LABEL --quick FULL_BASE` (AGENTS.md, short s5 build; FULL_BASE = the accepted full build label).
2. **The `#define` set**: `cat headers/l1src/*.lm1.h headers/l2src/*.lm1.h | grep '^#define ' | sort` identical before/after; per name `grep -rl '^#define NAME' headers/ | wc -l` = 1 (no duplicate definitions, none lost).
3. **The twelve products equal** the accepted build (the pipeline's product compare; seed/README `PRODUCTS.tsv`), the parser set shows the nine known refusals, the wide set keeps its verdicts (fixture_diff.py / verdict_status_diff.py / green_count.py toolkit).
4. Suites green; l1trans green over ALL headers (an accidental predef cycle fails loudly here: `import cycle …`, proven above).
5. After acceptance: `tools/seed_refresh.sh` — the seed's base set changes (renamed abi headers, new generated headers); `MANIFEST.tsv`/`EXTRAS.sha256` refresh with it.

## 6. Boundaries discovered (recorded, not worked around)

- `define accepts flat L1 tokens` — function-like and parenthesized defines are refused in L2 units (probes §0.5). One migrating define would hit it if moved: `LM_UNUSED(x) ((void)(x))` — it stays in p0.h with the frozen record text (it is also a C silencer, a C-side concern).
- A constants-only unit (no machine export) does not translate (`l2_eternal_driver: exit 1`, probe) — no dedicated pure-constants unit.
- `l1trans` refuses import cycles — pattern F must not inject the owner predef into the frozen header (§0.4); the consumer-side predef keeps the graph acyclic (owner → frozen header; consumer → both).
- The L2 frontend itself tolerates predef cycles (probe exit 0) — the gate that matters is l1trans, which every batch's step 4 exercises over all headers.

## 7. Open to the author (blocking nothing except the named items)

1. The 5 Dec linux-only defines with no line reader move as-is or wait: `LMX_WALK_OP_NIL`, `LMX_WALK_NOT_CALLABLE`, `LMX_WALK_NO_GRAPH` (walk), `LM_P0_TYPE_{ADDRESS,OPEN,RANK,SIZE}`, `LM_P0_NODE_BLANK_AFTER`, `LM_P0_{FRAME,TRAILER}_SOLE_GROUP` (p0), `LMX_TYPE_CTOR_*` (types), `LMX_DOMAIN_{ROLE,POST_RING,RESERVED_28,RESERVED_30,KIND_*}` (implements), `LMX_ID_NONE`, `LMX_ORPHAN_FULL_GRAPH`, `LMX_SETTLE_{CLOSED,LIVED}`, `LMX_CALL_INVALID`, `LMX_PRIMITIVE_REG_*`, `LMX_POOL_ROLE_DENSE`, `LMX_ARRAY_NOMEM/INVALID`, `INFINITE`, `LMX_SOURCE_SEPARATOR_PORT`.
2. lmx_primitive.h's codes: lmx_thread.lm2 as owner (recommended; B7 after B4) or defer with the registry.
3. lmx_win32_api.h: migrate in B6 or defer to the Windows-line catch-up.
4. The removal riders (interp, deliver, dec, dec_config + their 17 defines) — decision 2, per-file confirmation.
