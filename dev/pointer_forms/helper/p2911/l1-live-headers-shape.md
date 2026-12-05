# L1 live-headers shape (CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Helper, 5 Dec 2026. READ-ONLY census on the WSL clone `/opt/apps/LMX` at HEAD `e91aa40ee96a7ec4c042163918b6c10745f01639`; accepted stage `build2/opus-lw/stage-linux-s5-15`. No edits, no builds, no commits. Receipt: this file. Scratch scripts: `C:\Users\mtkra\AppData\Local\Temp\lmx_census\shape\s1.sh` … `s13.sh` (WSL bash, outputs under `/tmp/lmxc/shape/`). Every count is reproducible from the stated commands.

Object: the **49 hand-written (authored) `.lm1` headers** of the linux seed base `seed/linux/base/src/{l1src,l2src}` — the base-stage snapshot the s5 build lays as its only hand-written L1. Separation rule: first 120 bytes contain `enerated` → generated (`l2trans`/build.lm2 output, 48 files); else authored (49). Authored set: `l1src/` 3 (`l1_backend_scratch.h`, `own.h`, `p0.h`) + `l2src/` 46. The win seed `seed/base/src/` holds the same 49 names; 39 byte-identical twins, 10 differing (see §1.3). There is **no `os:` construct** in any of the 49 (`grep -c '^os:'` = 0 everywhere).

Header syntax observed (L1, per L1_spec_en.md:516, :552): `predef:` (L1-level header inclusion), `include:` (verbatim C `#include`), `define:` (C macro, copied verbatim), `struct:`/`end:` (C record), `type:` (C typedef alias), `fnptr:` (C function-pointer typedef), `enum:` (C enum), `prototype:`/`end: prototype` blocks with `fn:`/`sub:` lines (C prototypes), fixed arrays `[]: T name N` with a `c.MACRO` bound, comments `#`.

Totals over the 49: **6 958 lines / 402 892 bytes; 380 `define:`, 211 `struct:`, 44 `fnptr:` (14 headers), 2 `enum:` (lmx.h), 694 `fn:` prototypes, 96 header→header `predef:` edges, 28 `include:` lines.**

---

## §1. The per-header table

Columns: lines (ln), bytes (B), pd = `predef:` count, in = `include:` count, df = `define:` count, st = `struct:` count, ty = `type:` count, fp = `fnptr:` count, fn = `fn:` prototypes, C = emitted C header `headers/<dir>/<name>.lm1.h` (lines/bytes), use = distinct live `.lm2` sources that predef it (§2, all layers). "Meaning" = what the header declares by meaning: **T** kernel data types, **M** C macros/constants, **F** function interface, **S** shim (predef-only).

### §1.1 l1src (3)

| header | ln | B | pd | in | df | st | ty | fp | fn | C ln/B | use | meaning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| l1_backend_scratch.h.lm1 | 18 | 354 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 31/691 | 6 | T — five fixed-buffer scratch records (`LmL1NestedScratch` … `LmL1TextScratch256`) |
| own.h.lm1 | 1 | 29 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7/157 | 5 | S — one line: `predef: "l2src/p0_own.h.lm1"` (generated twin exists; shim kept for the l1src path spelling) |
| p0.h.lm1 | 487 | 19160 | 0 | 1 | 87 | 30 | 10 | 2 | 22 | 448/12264 | 42 | M+T+F — the P0 surface: LM_P0_* macros, LmP0* records, lm_p0_* protos; `include: "<stddef.h>"`; one `c.` ref: `c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT` as a fixed-array bound (:303–305) |

### §1.2 l2src (46)

| header | ln | B | pd | in | df | st | ty | fp | fn | C ln/B | use | meaning |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| l2_application.h.lm1 † | 900 | 37973 | 1 | 0 | 0 | 62 | 0 | 0 | 0 | 640/13402 | 28 | T — application-level records |
| l2_consumer_uses_abi.h.lm1 | 18 | 1274 | 1 | 0 | 0 | 0 | 0 | 0 | 14 | 21/1273 | 1 | F — C-side ABI protos for a machine module |
| l2_immut_query.h.lm1 | 18 | 666 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 16/351 | 0 | T |
| l2_machine_types_abi.h.lm1 | 6 | 219 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 9/361 | 1 | F — `lm_compiler_foreign_intern_parts`, `lm_compiler_value_offset_pointer` |
| l2_receiving_source_abi.h.lm1 | 13 | 802 | 1 | 0 | 0 | 0 | 0 | 0 | 9 | 16/871 | 1 | F |
| lmx.h.lm1 † | 551 | 28179 | 0 | 1 | 6 | 18 | 3 | 10 | 2 | 278/6403 | 2 | T+M+F — THE kernel header: `Lmx` graph header, type codes, scalar ABI fnptrs, `include: <stddef.h> <stdint.h>` |
| lmx_arena.h.lm1 † | 659 | 32055 | 2 | 0 | 0 | 32 | 2 | 0 | 73 | 473/13514 | 64 | T+F — the arena: LmxArena, pools, index, impl contracts |
| lmx_arena_blocks.h.lm1 | 27 | 1119 | 0 | 1 | 2 | 1 | 0 | 1 | 5 | 25/858 | 5 | T+M+F |
| lmx_array_grow_owned.h.lm1 | 3 | 87 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 7/223 | 0 | S — one predef shim |
| lmx_call.h.lm1 † | 93 | 7517 | 4 | 1 | 9 | 0 | 0 | 1 | 37 | 59/4404 | 45 | M+F |
| lmx_child.h.lm1 | 99 | 7198 | 4 | 0 | 2 | 1 | 0 | 0 | 9 | 30/1357 | 7 | T+M+F |
| lmx_clock.h.lm1 | 49 | 3227 | 1 | 1 | 0 | 0 | 0 | 0 | 7 | 15/472 | 4 | F |
| lmx_dec.h.lm1 | 51 | 2503 | 1 | 1 | 2 | 2 | 1 | 0 | 14 | 37/1457 | 0 | T+M+F; `include: "decNumber.h"` — the only external-library include |
| lmx_dec_config.h.lm1 | 12 | 813 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 7/192 | 0 | M — one macro; read only by lmx_dec.h.lm1 |
| lmx_deliver.h.lm1 | 43 | 2309 | 5 | 1 | 6 | 0 | 0 | 0 | 3 | 21/755 | 0 | M+F |
| lmx_gc.h.lm1 | 83 | 5667 | 3 | 1 | 4 | 0 | 0 | 0 | 6 | 20/752 | 23 | M+F |
| lmx_graph_copy_owned.h.lm1 | 223 | 17706 | 2 | 1 | 7 | 4 | 1 | 0 | 32 | 79/6494 | 30 | T+M+F |
| lmx_ids.h.lm1 | 56 | 2412 | 0 | 1 | 22 | 1 | 0 | 0 | 6 | 45/1146 | 10 | M+T+F |
| lmx_implements.h.lm1 † | 426 | 31330 | 2 | 1 | 33 | 3 | 0 | 0 | 71 | 154/10939 | 35 | M+T+F (9 prototype blocks) |
| lmx_implements_resolve.h.lm1 | 73 | 2916 | 1 | 0 | 0 | 4 | 0 | 2 | 1 | 65/1918 | 6 | T+F |
| lmx_interp.h.lm1 | 33 | 1707 | 4 | 0 | 8 | 0 | 0 | 0 | 4 | 22/810 | 0 | M+F |
| lmx_manager.h.lm1 | 90 | 4725 | 3 | 1 | 3 | 2 | 1 | 7 | 9 | 55/1706 | 2 | T+M+F |
| lmx_manager_running.h.lm1 | 44 | 2758 | 1 | 0 | 0 | 0 | 0 | 1 | 14 | 23/1057 | 3 | F |
| lmx_merge_owned.h.lm1 | 179 | 16147 | 4 | 1 | 4 | 1 | 0 | 0 | 25 | 48/5465 | 2 | T+M+F |
| lmx_message.h.lm1 | 77 | 4709 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 17/368 | 6 | T |
| lmx_orphan.h.lm1 | 31 | 1479 | 4 | 1 | 5 | 1 | 0 | 0 | 6 | 28/1152 | 1 | T+M+F |
| lmx_posix_abi.h.lm1 † | 56 | 2039 | 0 | 1 | 0 | 5 | 1 | 1 | 0 | 46/1036 | 3 | T — foreign OS records; `include: <pthread.h> <time.h> <errno.h>`; genuinely os-divided |
| lmx_post.h.lm1 | 221 | 12178 | 2 | 1 | 9 | 7 | 1 | 4 | 20 | 107/3256 | 5 | T+M+F |
| lmx_primitive.h.lm1 | 100 | 6631 | 4 | 1 | 7 | 1 | 0 | 1 | 3 | 30/1184 | 23 | T+M+F |
| lmx_process_deadline.h.lm1 | 43 | 2574 | 1 | 0 | 0 | 1 | 0 | 0 | 2 | 17/501 | 2 | T+F |
| lmx_reparent.h.lm1 | 127 | 7367 | 2 | 0 | 4 | 5 | 0 | 0 | 18 | 77/3097 | 3 | T+M+F |
| lmx_root.h.lm1 | 335 | 23386 | 10 | 1 | 11 | 3 | 0 | 3 | 34 | 116/4553 | 1 | T+M+F |
| lmx_schedule.h.lm1 | 60 | 3280 | 1 | 1 | 5 | 1 | 0 | 0 | 4 | 27/811 | 1 | T+M+F |
| lmx_scratch.h.lm1 | 100 | 5520 | 4 | 0 | 5 | 2 | 0 | 0 | 5 | 40/1105 | 5 | T+M+F |
| lmx_service.h.lm1 | 101 | 6168 | 4 | 1 | 5 | 4 | 0 | 0 | 14 | 55/1939 | 6 | T+M+F |
| lmx_settle.h.lm1 | 83 | 5993 | 6 | 0 | 5 | 0 | 0 | 0 | 3 | 20/780 | 1 | M+F |
| lmx_source_names.h.lm1 † | 52 | 3217 | 2 | 0 | 1 | 1 | 0 | 0 | 16 | 38/1737 | 46 | T+M+F |
| lmx_thread.h.lm1 | 272 | 18605 | 5 | 1 | 7 | 3 | 1 | 8 | 38 | 114/4169 | 6 | T+M+F |
| lmx_turn.h.lm1 | 58 | 3594 | 1 | 0 | 5 | 0 | 0 | 0 | 3 | 15/474 | 3 | M+F |
| lmx_types.h.lm1 † | 122 | 5457 | 1 | 1 | 9 | 3 | 0 | 0 | 41 | 113/4164 | 46 | T+M+F |
| lmx_value.h.lm1 | 25 | 1529 | 1 | 0 | 6 | 0 | 0 | 0 | 2 | 15/538 | 4 | M+F |
| lmx_walk.h.lm1 † | 753 | 53732 | 4 | 0 | 97 | 6 | 0 | 1 | 106 | 299/15858 | 33 | M+T+F — the walker opcodes (LMX_WALK_OP_*, 97 defines), 6 prototype blocks |
| lmx_win32_api.h.lm1 | 30 | 1624 | 0 | 1 | 3 | 0 | 0 | 1 | 7 | 21/782 | 3 | M+F — Win32 door; byte-identical twins, present in BOTH seeds |
| parser_alloc_port_l2.h.lm1 | 26 | 1493 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 10/507 | 0 | F — `include: "l1src/p0.lm1.h"` (includes the EMITTED C header directly) |
| parser_scan_port_l2.h.lm1 | 15 | 683 | 0 | 1 | 0 | 0 | 0 | 0 | 3 | 10/368 | 0 | F — same include |
| parser_text_port_l2.h.lm1 | 16 | 782 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 10/382 | 0 | F — same include |

† = os-forked twin (§1.3).

### §1.3 The 10 differing win twins — what the fork actually is

No `os:` blocks anywhere; both seeds carry both `lmx_posix_abi.h.lm1` and `lmx_win32_api.h.lm1` (win32 twin byte-identical). The 10 diffs are **generation drift**: `seed/linux/base` is the 5 Dec refresh of the accepted Linux stage (48b04d00a, 2a4491cc5), `seed/base` is the older Windows base-stage s3-01 snapshot — every hunk below is linux-side ADDED content of the newer line, except the posix records, which are the only genuinely os-divided piece:

| header | diff lines | linux-side content the win twin lacks |
|---|---|---|
| p0.h.lm1 | 10 | `LM_P0_TYPE_{ADDRESS,OPEN,RANK,SIZE}`, `LM_P0_NODE_BLANK_AFTER`, fns `lm_p0_type_head/level`, `lm_p0_dump_alloc_struct/free_struct` |
| l2_application.h.lm1 | 1 | field `size_t: extent` |
| lmx.h.lm1 | 37 | `LMX_TYPE_LEAF 41`, `LMX_TYPE_DENSE 42`, `LMX_TYPE_ARRAY_OF_DENSE 43`, `LmxScalarLiteral` + 3 scalar fnptrs, `LmxConvertEntry`, `LMX_POOL_ROLE_DENSE`, `LMX_ARRAY_NOMEM/INVALID`, `record_pad`, dense-pool fields |
| lmx_arena.h.lm1 | 136 | graph-emission structs (LmxGraphPrint, LmxGraphActualWrites, LmxGraphGroupDemand, …), dense-store fns (`lmx_arena_take_leaf/record/record_profiled/dense/flat/pointers`) |
| lmx_call.h.lm1 | 4 | `lmx_call_prim_values_origins_variant`, `lmx_call_unary_admission`, `lmx_native_variant`, `lmx_call_prim_values_variant` |
| lmx_implements.h.lm1 | 3 | `lmx_implements_call_places_open_spec`, `lmx_implements_unary_admission_spec`, `lmx_callable_named_formal` |
| lmx_posix_abi.h.lm1 | 11 | **os content**: records `LmxPosixTimeStorage`, `LmxPosixCondattrStorage` (wrap pthread/time objects) |
| lmx_source_names.h.lm1 | 1 | `define: LMX_SOURCE_SEPARATOR_PORT -3` |
| lmx_types.h.lm1 | 48 | ctor codes 6–9 (`LMX_TYPE_CTOR_COMPUTED/DECLARATION/SQUARE/LINK`), TypeRef fields ctor/depth/rank/holder/since, description tables |
| lmx_walk.h.lm1 | 9 | `LMX_WALK_OP_NIL 66` (nil comparison), count 67, fns `lmx_walk_value_bin/magnitude` |

Design consequence: a migration cannot diff the twins to find "the os part" — only `lmx_posix_abi.h.lm1` (+ the win32 twin's existence) is os; the other 9 forks must be resolved by taking the CURRENT linux bytes as the single source, not by merging.

### §1.4 Groups (what the design needs)

- **A. Kernel ABI headers (44)** — one kernel module each, by meaning: pure **T** (5): l1_backend_scratch, l2_application, l2_immut_query, lmx_message, lmx_posix_abi; pure **F** (7): l2_consumer_uses_abi, l2_machine_types_abi, l2_receiving_source_abi, lmx_clock, lmx_manager_running; pure **M** (1): lmx_dec_config; mixed **T+M+F** (31): the rest of the lmx_* set.
- **B. Parser port headers (3)**: `parser_{alloc,scan,text}_port_l2.h.lm1` — 2–3 prototypes each over the P0 port surface; each C-includes the EMITTED `l1src/p0.lm1.h` directly; zero line-layer predefs (their repo readers are `l2src/parser_{alloc,scan,text}_port.lm2`, which are not in the s5 line tree).
- **C. Shims + scratch (2+)**: `l1src/own.h.lm1` (1-line predef shim → `l2src/p0_own.h.lm1`, which is generated), `lmx_array_grow_owned.h.lm1` (3-line shim), `l1src/l1_backend_scratch.h.lm1` (5 tiny fixed buffers; predef'd by 6 sources incl. tree1c).
- Special: **p0.h.lm1** — the biggest macro carrier in l1src (87 defines) and the P0 ABI; **lmx.h.lm1** — the `Lmx` header everything else anchors on; **lmx_walk.h.lm1** — the largest macro set (97) + 106 prototypes.

---

## §2. Consumption

Line layers grepped (all `.lm2`, clone HEAD): `selfbuild/src` (186 units incl. tree1c overlay content is separate), `dev/leaf_writer/opus/l1/tree1c`, `dev/leaf_writer/{sonnet,helper,haiku}/l1_3`, `dev/pointer_forms/{sonnet,helper,haiku}/{src,tools}`, `dev/pointer_forms/{sonnet,helper,haiku}/s5`. Method: `grep -l 'predef: "[^"]*/NAME"'` per layer + total (a file predefs a given header at most once; distinct files = occurrences in this corpus).

| header | total | selfbuild | tree1c | l1_3 | pf src/tools | pf s5 |
|---|---|---|---|---|---|---|
| lmx_arena.h | 64 | 18 | 14 | 11 | 4 | 17 |
| p0.h | 42 | 18 | 7 | 3 | 8 | 6 |
| lmx_types.h | 46 | 9 | 10 | 8 | 5 | 14 |
| lmx_source_names.h | 46 | 13 | 9 | 9 | 3 | 12 |
| lmx_call.h | 45 | 9 | 9 | 14 | 1 | 12 |
| lmx_implements.h | 35 | 17 | 5 | 5 | 0 | 8 |
| lmx_walk.h | 33 | 11 | 7 | 5 | 1 | 9 |
| lmx_graph_copy_owned.h | 30 | 5 | 6 | 9 | 2 | 8 |
| l2_application.h | 28 | 14 | 2 | 1 | 8 | 3 |
| lmx_gc.h | 23 | 1 | 5 | 10 | 0 | 7 |
| lmx_primitive.h | 23 | 8 | 4 | 4 | 2 | 5 |
| lmx_ids.h | 10 | 4 | 2 | 2 | 0 | 2 |
| lmx_child.h | 7 | 3 | 1 | 2 | 0 | 1 |
| lmx_implements_resolve.h | 6 | 2 | 1 | 1 | 0 | 2 |
| lmx_message.h | 6 | 2 | 1 | 2 | 0 | 1 |
| lmx_service.h | 6 | 3 | 1 | 1 | 0 | 1 |
| lmx_thread.h | 6 | 3 | 1 | 1 | 0 | 1 |
| l1_backend_scratch.h | 6 | 3 | 3 | 0 | 0 | 0 |
| lmx_arena_blocks.h | 5 | 2 | 1 | 1 | 0 | 1 |
| own.h | 5 | 1 | 1 | 1 | 1 | 1 |
| lmx_post.h | 5 | 4 | 0 | 1 | 0 | 0 |
| lmx_clock.h | 4 | 4 | 0 | 0 | 0 | 0 |
| lmx_value.h | 4 | 1 | 1 | 1 | 0 | 1 |
| lmx_posix_abi.h | 3 | 3 | 0 | 0 | 0 | 0 |
| lmx_win32_api.h | 3 | 3 | 0 | 0 | 0 | 0 |
| lmx_manager_running.h | 3 | 3 | 0 | 0 | 0 | 0 |
| lmx_reparent.h | 3 | 2 | 0 | 0 | 1 | 0 |
| lmx_turn.h | 3 | 3 | 0 | 0 | 0 | 0 |
| lmx_manager.h | 2 | 2 | 0 | 0 | 0 | 0 |
| lmx_merge_owned.h | 2 | 1 | 0 | 1 | 0 | 0 |
| lmx_process_deadline.h | 2 | 2 | 0 | 0 | 0 | 0 |
| lmx.h | 2 | 2 | 0 | 0 | 0 | 0 |
| lmx_orphan.h | 1 | 1 | 0 | 0 | 0 | 0 |
| lmx_root.h | 1 | 1 | 0 | 0 | 0 | 0 |
| lmx_schedule.h | 1 | 1 | 0 | 0 | 0 | 0 |
| lmx_scratch.h | 5 | 2 | 1 | 1 | 0 | 1 |
| lmx_settle.h | 1 | 1 | 0 | 0 | 0 | 0 |
| l2_consumer_uses_abi.h | 1 | 1 | 0 | 0 | 0 | 0 |
| l2_machine_types_abi.h | 1 | 1 | 0 | 0 | 0 | 0 |
| l2_receiving_source_abi.h | 1 | 1 | 0 | 0 | 0 | 0 |
| l2_immut_query.h | 0 | — | — | — | — | — |
| lmx_array_grow_owned.h | 0 | — | — | — | — | — |
| lmx_dec.h | 0 | — | — | — | — | — |
| lmx_dec_config.h | 0 | — | — | — | — | — |
| lmx_deliver.h | 0 | — | — | — | — | — |
| lmx_interp.h | 0 | — | — | — | — | — |
| parser_alloc_port_l2.h | 0 | — | — | — | — | — |
| parser_scan_port_l2.h | 0 | — | — | — | — | — |
| parser_text_port_l2.h | 0 | — | — | — | — | — |

The nine **0** rows are unread by the live line: their only readers are legacy repo `.lm1` bodies (`l2src/lmx_dec.lm1`, `l2src/lmx_interp.lm1`, `l2src/l2_text_hash.lm1`, `l2src/lmx_deliver.lm1`, `l2src/lmx_array_grow_owned.lm1`, `l2src/parser_*_port.lm2`, `dev/l2src_sandbox/*`, `dev/l3_interp/l3_exec.lm1`), except `lmx_dec_config.h` which is predef'd only by its twin `lmx_dec.h.lm1` (header→header). They ride in the seed base as ballast — migration candidates that need no L2 rewrite, only a removal decision. (`lmx_interp.h` also feeds the legacy L3 interpreter route.)

Header→header predef edges total 96 inside the base (e.g. `lmx_arena.h` → `lmx.h` + `lmx_arena_blocks.h`; `l2_machine_types_abi.h` → `l1src/p0.h.lm1`).

### §2.1 Trace (a) — `lmx_arena.h.lm1`

1. **Source** `seed/linux/base/src/l2src/lmx_arena.h.lm1` — 659 ln / 32 055 B; `predef: "l2src/lmx.h.lm1"` + `predef: "lmx_arena_blocks.h.lm1"` (:1–2); 32 `struct:` + 2 `type:` + 73 `fn:` prototypes in one `prototype:` block.
2. **Emitted C** `stage headers/l2src/lmx_arena.lm1.h` — 473 ln / 13 514 B; first line `/* generated by l1trans from l2src/lmx_arena.h.lm1 */`, guard `LM_H_l2src_2Flmx_5Farena_2Eh_2Elm1`, `#include "l2src/lmx.lm1.h"` + `"l2src/lmx_arena_blocks.lm1.h"` (the two predefs become C includes), then `typedef struct X X;` per record (incl. duplicates for `type:` aliases) and C prototypes per `fn:`.
3. **Consumers** — 64 distinct live `.lm2` sources predef it (18 selfbuild + 14 tree1c + 11 l1_3 + 4 pf src/tools + 17 pf s5). The 18 selfbuild: `lmx_range.lm2:33, lmx_list_owned.lm2:9, lmx_value_owned.lm2:13, lmx_chars.lm2:26, l2_graph_tool.lm2:19, lmx_graph.lm2:33, l2_graph_build.lm2:21, lmx_array_owned.lm2:16, l2_frontend_graph.lm2:36, lmx_types.lm2:27, lmx_arena.lm2:23, lmx_checks.lm2:15, lmx_array_ref_owned.lm2:19, l2_driver.lm2:11, lmx_chars_owned.lm2:11, lmx_pool.lm2:45, lmx_graph_run.lm2:21, lmx_arena_refs.lm2:18`. (The task's «lmx_graph.lm2 :32» is :33 at this HEAD.)
4. **What consumers read**: types — `LmxArena` ×3138, `LmxGraph` ×1300, `LmxGraphState` ×660, `LmxImplEntry` ×386, `LmxGraphFrame` ×213, `LmxGraphWork` ×154, `LmxGraphMergeLayout` ×92, `LmxGraphSpace` ×60, `LmxNativeTable` ×43 (name-level intersection used∧declared, top 10). fns — 73 declared, all consumed; top: `lmx_arena_pointer_void_read` ×164, `lmx_arena_release` ×89, `lmx_arena_pointer_void_write` ×83, `lmx_arena_index_data` ×75, `lmx_arena_index_len` ×71, `lmx_arena_take_profiled` ×69, `lmx_arena_open` ×65, `lmx_arena_take` ×51, `lmx_arena_pointer_cells_profiled` ×35.

### §2.2 Trace (b) — `l1src/p0.h.lm1`

1. **Source** `seed/linux/base/src/l1src/p0.h.lm1` — 487 ln / 19 160 B; `include: "<stddef.h>"`; 87 `define:` (LM_P0_* node/frame/trailer/stream/field constants), 30 `struct:`, 10 `type:`, 2 `fnptr:`, 22 `fn:` prototypes; `c.LM_P0_LAYOUT_DELIMITER_STACK_LIMIT` used as fixed-array bound (:303–305). Os-forked twin (+10 linux lines, §1.3).
2. **Emitted C** `stage headers/l1src/p0.lm1.h` — 448 ln / 12 264 B: the 87 macros verbatim, typedefs, prototypes. This is the file `parser_{alloc,scan,text}_port_l2.h.lm1` C-include.
3. **Consumers** — 42 distinct live sources: **18 selfbuild units** (name them): `l1_backend_emit.lm2:3, l1_backend_state_helpers.lm2:3, l1_backend_text.lm2:3, l2_frontend_core.lm2:3, l2_frontend_emit.lm2:3, l2_frontend_helpers.lm2:4, l2_frontend_intern.lm2:3, l2_frontend_lower.lm2:3, l2_frontend_resolve.lm2:3, l2_frontend_useplan.lm2:3, l2_graph_build.lm2:19, l2_graph_retype.lm2:30, l2_graph_tool.lm2:17, l2_machine_types.lm2:4, p0_own.lm2:3, p0_parser.lm2:4, p0_scan.lm2:2, p0_text.lm2:3`; plus tree1c 7, l1_3 3, pf src/tools 8, pf s5 6.
4. **What consumers read**: macros — 82 distinct `LM_P0_*`, 2 073 occurrences; types — 38 distinct `LmP0*` (LmP0Text, LmP0Node, LmP0Field, LmP0Document, LmP0Frame, LmP0Dump, …); fns — 360 distinct `lm_p0_*` called (top: `lm_p0_document_destroy` ×169, `lm_p0_set_diagnostic` ×128, `lm_p0_field_parse_fail` ×89, `lm_p0_document_root` ×81, `lm_p0_position_in_slice` ×46, `lm_p0_parse_stream_leave` ×43).

---

## §2b. The test corpus that predefs hand-written headers (`l2src/tests/`)

The stage suite is `.lm2`-only; the repo `l2src/tests/` corpus is the one that still predefs authored L1 headers (resolved through `predef:` when a per-module check runs from a stage/scratch carrying `l2src/tests`). Two buckets:

**Fixtures authored for tests** (24 tracked `.h.lm1` in `l2src/tests/`): counts per fixture —

| fixture | tests | fixture | tests |
|---|---|---|---|
| fnptr_local_forms.h.lm1 | 14 | unit_ccall_value_expr.h.lm1 | 1 |
| lmx_primitive.h.lm1 (base) | 12 | unit_define_actual.h.lm1 | 1 |
| lmx.h.lm1 (base) | 7 | unit_define_ccall.h.lm1 | 1 |
| lmx_manager_running.h.lm1 (base) | 6 | unit_fnptr_prototype_value.h.lm1 | 1 |
| own.h.lm1 (l1src, base) | 4 | unit_foreign_type.h.lm1 | 1 |
| lmx_thread.h.lm1 (base) | 4 | unit_predef_result_read.h.lm1 | 1 |
| unit_text_capacity.h.lm1 | 3 | struct_typedef_outer.h.lm1 | 1 |
| lmx_implements.h.lm1 (base) | 3 | struct_typedef_inner.h.lm1 | 1 |
| batchb_point.h.lm1 | 3 | struct_typedef.h.lm1 | 1 |
| own_array_count_define.h.lm1 | 2 | struct_local_forms.h.lm1 | 1 |
| lmx_graph_copy_owned.h.lm1 (base) | 2 | simple_typedef.h.lm1 | 1 |
| unit_predef_result_read / unit_foreign_type / unit_fnptr_prototype_value / unit_define_ccall / unit_define_actual / … ×1 each (see left) | — | repro_memcmp / repro_foreign_int_alias_local / repro_fnptr_value / library_include_typedef_transitive / library_include_typedef_nested / library_include_fn_nested / fn_decl_outer / fn_decl_inner / lmx_model_scenario36 ×1 each | — |
| l1src/parser.lm1 (fixture body) | 4 | lmx_service / lmx_post / lmx_message / lmx_arena_blocks (base) | 1 each |

Distinct-test totals (reproducible): **47** distinct tests predef the fixture set + `l1src/parser.lm1` + `l1src/own.h.lm1` (the census's bucket, 46 at its snapshot); **41** predef test-local fixtures; **74** distinct tests predef ANY authored header including the base kernel headers (`lmx_primitive.h` ×12, `lmx.h` ×7, `lmx_manager_running.h` ×6, `lmx_thread.h` ×4, `lmx_implements.h` ×3, `lmx_graph_copy_owned.h` ×2, `lmx_service/lmx_post/lmx_message/lmx_arena_blocks` ×1 — so the test corpus exercises the hand-written kernel headers too, a consumption the live line shares).

---

## §3. L2 precedents for the same declaration kinds

### (a) `l2_machine_types` — generated vs hand-written twin

- `selfbuild/src/l2src/l2_machine_types.lm2` is a **machine module** (L2 §20). `l2trans` emits the body `l2_machine_types.lm1` (`fn: lm_compiler_ptrdiff_type`, `fn: lm_compiler_pointer_difference`; the body CALLS the C side: `c.lm_compiler_foreign_intern_parts(...)`, `c.lm_compiler_value_offset_pointer(...)`) and its generated header `l2_machine_types.h.lm1` (13 ln: marker, `include: <stddef.h>`, `predef: "l1src/p0.h.lm1"`, `predef: "l2src/l2_machine_types_abi.h.lm1"`, foreign-type aliases `type: L2S7FC94A64…_unsigned_20long_20long unsigned long long`, one `prototype:` block with the module's 2 fns).
- The **hand-written twin** `l2_machine_types_abi.h.lm1` (6 ln) is the C side: `predef: "l1src/p0.h.lm1"` + 2 prototypes (`lm_compiler_foreign_intern_parts (const: @(LmP0Text name); int: depth; int: is_const; int: raw_c) int`, `lm_compiler_value_offset_pointer (int: type) int`). The generated body's `c.` calls resolve against it.
- Who reads whom: `l2_machine_types.lm2:5` predefs the **abi** twin; `l2_frontend_resolve.lm2:12` predefs the generated `l2_machine_types.h.lm1`; `l2_frontend_emit.lm2:17` and `l2_frontend_core.lm2:17` predef the generated BODY unit `l2src/l2_machine_types.lm1`. In C, `headers/l2src/l2_machine_types.lm1.h` `#include`s `l2_machine_types_abi.lm1.h`. The abi twins are byte-identical in both seeds. Same shape for `l2_receiving_source` (.lm2 → body + generated .h; hand-written `l2_receiving_source_abi.h.lm1`, 9 protos; `headers/l2src/l2_receiving_source.lm1.h` includes the abi C header).
- Reading: the abi header is **already the L2-era pattern** — a minimal hand-written C-side ABI that a machine module's generated code calls. The other 47 hand-written headers are NOT of this shape: they are the kernel's own data-model headers.

### (b) `--header` machine modules — what L2 forms produce which C decls

Real example `l1_backend_text` (`selfbuild/src/l2src/l1_backend_text.lm2`, 86 ln source → 86 ln generated `l1_backend_text.h.lm1` → 66-ln C `headers/l2src/l1_backend_text.lm1.h`):

| L2 form in the .lm2 | lands in generated .h.lm1 as | lands in C header as |
|---|---|---|
| `predef: "l1src/p0.h.lm1"` / `predef: "l1src/l1_backend_scratch.h.lm1"` | copied verbatim | `#include "l1src/p0.lm1.h"` / `…l1_backend_scratch.lm1.h` |
| `include: "<stddef.h>" "<stdio.h>" …` | copied verbatim | verbatim `#include`s |
| foreign C types in heads: `c.LmP0Text@`, `c.FILE@`, `char@`, `size_t` | `type: L2S<hash>_unsigned_20char unsigned char` aliases for bare C types; c. prefix stripped | typedefs |
| every top-level `fn:` (73 in this module), e.g. `fn: l1_text_eq (const: (c.LmP0Text@: text); const: (char@: s)) int` | one `prototype:` block, `fn: l1_text_eq (const: @(LmP0Text l2_p0_0_text); const: @(char l2_p0_1_s)) int` (params auto-numbered) | one C prototype per fn |

So **function interface is already generated from L2** — every `.lm2` unit gets a generated `.h.lm1` carrying its prototypes. What no generated header carries (checked all 48 GEN headers in the base: zero top-level `struct:`) is **records, macros, enums, fnptrs** — those exist only in the 49 hand-written headers.

### (c) How to declare in L2 today

- **External C function**: L2 has the **c. door** for CALLS (`c.name(args)` — L2_spec_en.md §20 :1061–1079: «A `c.*` token is an explicit C door… `c.name` selects a foreign C symbol; its adapter defines arguments, result, and ownership»), but **no form that declares an extern C fn**. The prototype must come from a `predef:`'d L1 header. Live carriers: `l1src/libc_abi.lm1` (NOT hand-written: emitted by `tree1c/tools/build.lm2` via `decl_write(libc_abi, 51)`; 68 ln, 28 bodyless `fn:` decls that map to same-named C fns + `l1_stdout/l1_stderr` with bodies; its header comment records the author's 2026-09-18 rule: no `c.` receiver for libc, varargs refused → wrappers; predef'd by 21 units); the 3 hand-written `_abi.h.lm1` twins (machine-module C sides); `p0.h.lm1` (the P0 surface). After migration these prototypes must be emitted by something — today nothing in L2 emits a bare prototype without a machine-module fn body.
- **Record type**: `struct:`/`enum:`/`fnptr:`/`type:` are **L1-only** (L1_spec_en.md:516: «`struct:`, `enum:`, `fnptr:`, and `type:` lower to C declarations»). L2's Structure/Model forms declare graph values (LMX_semantics §2 :156, Model slots :2615), not C layouts. **A C record is NOT expressible in L2 today** — no generated `.h.lm1` carries one.
- **C macro**: **NOT expressible in L2 today**. Macros are defined only by hand-written `define:` lines (380 across the 49; the big carriers: lmx_walk 97, p0 87, lmx_primitive_profile (gen) 84, lmx_implements 33, lmx_ids 22) and CONSUMED through the c. door with the evaluated-call rule (L2_spec:1077: `c.BYTES(touch())` evaluates `touch()` once). `lmx.h` itself notes the poll-escape hook must stay a call because «L1 header units declare, an executable body in one is refused».
- Foreign C types (pthread_t, FILE, decNumber): today via `include:` of the system header + foreign heads `c.TYPE@` in machine modules (L2 §20), and via hand-written `struct:` wrappers (`lmx_posix_abi.h.lm1` wraps `pthread_condattr_t` in `LmxPosixCondattrStorage` «because raw foreign aliases alone do not declare a value layout»).

### (d) Book references

- `docs/spec/L2_spec_en.md` — §20 «External types and ABI» :1061 (anchor `#sec-20-external-types-and-abi`-style heading `## 20. External types and ABI`), :1063 (compact foreign heads, `c.`/`py.`), :1065 (`cast:`, `c.name`, `c.sizeof`, `include`/`os` branches, one-argument `include:`/`predef:`), :1077 (macros through the door, evaluated once), :1079 (`c.sizeof` operator role); §19 «Raw C storage» :1056; §21 «Machine expressions…» :1084. Live examples: `selfbuild/src/l2src/l2_machine_types.lm2:5` (predef of the abi twin), emitted `c.lm_compiler_*` calls in `l2_machine_types.lm1`; `l1_backend_text.lm2:8` (c.-typed heads); `l2_graph_tool.lm2:2545+` (`c.fputs`/`c.fopen`); `lmx_graph.lm2:33` (predef of the arena header).
- `docs/spec/L1_spec_en.md` — :516 (struct:/enum:/fnptr:/type: → C decls; strict C99), :552 («Header source `name.h.lm1` emits `name.lm1.h` and permits declarations without executable bodies… `foreign: Name` requires a type definition in an included C header; `external` and `prototype` describe export and declaration, while `include` and `predef` select explicit dependencies»), :349 («C signatures, and a header without code describes a call»), :25 (the flat Lmx header target).
- `docs/spec/LMX_semantics.en.md` — §2 «Values, Structures and Arrays» :156; «Model slots, matching and order» :2615; :74 profiles (quoted in §5).
- `docs/spec/LMX_grammar.en.md` anchor `#foreign` — foreign head grammar (referenced from L2_spec:1063).

---

## §5. The book on the header level

- `docs/spec/L1_spec_en.md:8` (verbatim): «L1 is the generated intermediate representation used to lower the kernel to C99. Graph-language rules belong to [L3](LMX_semantics.en.md) and [L2](L2_spec_en.md); only the C projection remains here. Current translator status and transitional hand-written L1 belong to the [implementation notes](implementation-notes.en.md).» — note: `implementation-notes.en.md` contains NO «hand-written» section (grep -i «hand-written|hand written» = 0; only «transitional state» :786) — a doc pointer that has drifted.
- `docs/spec/L1_spec_en.md:13` (verbatim): «`l1trans` lowers `.lm1` to one C99 translation unit. L1 itself does not define arenas, `satisfies`, or graph visibility as language operations. The kernel library implements them explicitly. The self-build target is L3 with L2 insertions; L1 remains intermediate.»
- `docs/spec/LMX_semantics.en.md:74` (verbatim, opening): «The current source profiles are `.lm2` for L2 and `.lm3` for L3; L1 is the generated intermediate stage before C99. Historical wrapperless `.lm1` input belongs to a separately selected former profile, not a required current source path. …»
- End-of-plan criterion, `next_core_tasks_v3.md:6941–6946` (verbatim): «Критерий конца плана (автор 2026-11-17, [журнал](…/2026-11-17.md#no-code-outside-l2-l3)): в проекте не остаётся кода вне L2 и L3. Ядро и транслятор написаны на L2 и L3, C-отпечаток ядра делает транслятор по пути L3/L2 → L1 → C, **вставки L1 убираются**, таблицы ядра лежат в чистом графе на LMX, а все скрипты проекта переписываются на L3 и интерпретируются». `steps/current.md:1406`: «…конец плана — нет кода вне L2 и L3».
- The only other plan item that lands the header migration: `next_core_tasks_v3.md:3332` (inside the section «Приоритетное уточнение 2026-11-17: граф один…» at :3154, table-sources paragraph, verbatim): «Источник таблиц: каталог примитивов и таблица преобразований уже записаны на LMX (`primitive.lm2`, `convert.lm2`), их C-вид выпускает транслятор; **набраны руками тексты заголовков ядра и `libc_abi` (строками в `tools/build.lm2`)** и список слов-ресиверов чистого графа — **их источник переносится в LMX**.» — i.e. the hand-typed kernel header texts and libc_abi (today emitted as strings by tree1c build.lm2) are already named by the plan as sources to be carried into LMX.
- No dedicated «заголовки → L2» / «L1 → L2» migration item exists in `next_core_tasks_v3.md` or `steps/current.md`; every other «заголовк/header» hit there concerns node headers (`Lmx.native`), stage C headers, or the emitted ABI headers — not the 49 hand-written `.lm1` headers. The migration therefore lands under the end-of-plan criterion («вставки L1 убираются») + the author's 5 Dec directive («старайтесь не писать на lm1 — надо сразу писать на lm2 либо сразу делать переход на lm2») + the :3332 table-sources item.
