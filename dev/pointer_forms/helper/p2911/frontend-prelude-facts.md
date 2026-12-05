# frontend-prelude-facts.md — today's frontend facts for the abi-unit design

Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13. Read-only census; probes in WSL `/tmp/prelude-facts/`, translated by the s5-15 feh01 (`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/opus-linux-s5-15-feh01/l2trans.exe`, cwd = stage `src`). Sources cited at repo HEAD (`dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_{core,emit,graph,lower}.lm2` are byte-identical to the stage's `src/l2src`, checked by diff).

## A. The sys\ receivers

**The frontend has NO `sys` receiver table.** No `"sys` string literal exists in any of the 14 active frontend modules (`l2_frontend_{alloc,context,coords,core,emit,graph,helpers,intern,lower,resolve,types,useplan,values,views}.lm2` — grep over the stage's `src/l2src`). The only `sys`-keyed code in the tree:

- `l2_graph_build.lm2:1992` — `sys\descriptor` compared by bytes (`memcmp` …14U) and lowered as a TYPE REFERENCE in the graph builder (not the L2 program frontend).
- `lmx_graph.lm2:5336` — prints `sys\descriptor(` in graph text.

`docs/core_catalog/core/system_receivers.lmx` is catalogue DATA only ("Catalogue DATA, not automatically executed"): 21 `sys\` receivers (check, checkL3, translate, compile, endturn, native, storage, descriptor, capacity, resize, reserve, typeof, toLmx, fromLmx, assert, indexof, changeParent, moveStruct, name, priority, eval), every one `status "NORMATIVE_SYSTEM_CONTRACT; IMPLEMENTATION_NOT_VERIFIED"` (lines 11, 21, ...). Plus 11 `EXISTING_LANGUAGE_RECEIVER` entries (parent, length, copy, merge, import, call, satisfies, post, send, receive, synchronized).

**Dispatch mechanism (how a receiver is recognized today):**

1. Parse, call vs declaration: `lm_p0_head_is_call` (stage `src/l2src/p0_parser.lm2:595-606`). A head with a path (`\`), suffix, index or symbolic char is ALWAYS a call; only a SIMPLE word asks `lmx_language_call_word` (`lmx_language_words.lm2:23-…`, ONE list + ONE predicate). Receiver words: `lmx_language_receiver_words` (`lmx_language_words.lm2:17-20`) = "dynamic L1 L3 if else while for do until finally return break continue redo switch case catch throw throws synchronized call fncall merge copy table args code data const immutable independent satisfies test post external send receive adopt length typeof cast sizeof enum struct include import predef prototype end nil L2"; declaring words "fn sub fm". So **the two-level path `sys\c\layout` already parses as a call — no table change needed to parse it.**
2. Check, per word: `lm_compiler_check_word_stmt` (l2_frontend_emit.lm2:6335-…) and `lm_compiler_check_word_value` (l2_frontend_core.lm2:10181-10214) — code branches per word (`merge`, `cast`, `sizeof`, `length`, `call`, `catch`, `throw`, `satisfies`, `return`, `send`…). Unit instructions: `lm_compiler_unit_word` (l2_frontend_helpers.lm2:848-850) = predef, define, include, profile, prototype, os; `table` at run time refused "a table built at run time is not supported yet" (l2_frontend_emit.lm2:6376-6378).
3. A bare word/path resolves in `lm_compiler_check_primary`'s atom branch (l2_frontend_emit.lm2:5470-5532) in this order: char literal / `c.` door / number / word head / ident → `param_find` → `call_binding_own` → `head_is_method_call` → `ml_find` (locals) → `own_visible` → `slot_find` → `ns_find` → `define_name` → mad formal/own → refusal "unresolved name" (5532). The entry's free names get the earlier pass at l2_frontend_emit.lm2:7285-7290 ("unresolved entry name=%s" detail + "unresolved name").

**A new receiver = a code branch, not a table entry** (word list + check_word_value/stmt branch + lowering), or a path-head branch in check_primary keyed on `sys`.

**Probes (verbatim answers; each unit = one statement, translated as a plain program, no parts needed for these):**

- `sys\c\layout` (bare, at unit root):
  ```
  l2trans detail: unresolved entry name=sys
  l2trans error: /tmp/prelude-facts/p1a.lm2:2:1: unresolved name
  l2trans detail: atom=sys
  ```
- `sys\c\layout:` (colon, empty body):
  ```
  l2trans error: /tmp/prelude-facts/p1b.lm2:2:1: a call path must end at a callable field
  l2trans detail: frame=sys\c\layout
  ```
  (site l2_frontend_emit.lm2:5602; note the frame head keeps the FULL path text `sys\c\layout` — the parse is segment-aware. The same refusal fires for any unknown multi-segment path head — `zzz\qqq\www:` gives it verbatim too, probe p2a — the head-path walk is name-independent here.)
- `sys\c\layout ()`: same as bare — `unresolved name` + `atom=sys` (p1c).
- `sys\layout` (one-level under sys): `unresolved name` + `atom=sys` (p1d); control `zzz` bare: `unresolved entry name=zzz` + `unresolved name` + `atom=zzz` (p2d).
- Control: `zzz:` (simple word + colon + empty body) **translates silently** (exit 0, 24.5 KB L1) — a simple-word head is parsed as a DECLARATION by `lm_p0_head_is_call`, not a call (p2b).
- In a method body (not the entry), `sys\c\layout` does NOT refuse: it lowers as a free-input read + named-place walk — emitted C holds `lmx_walk_value_named_place(l2_call_arena, @ l2_cv2, l2_ids[0U]…)`, `l2_ids[0]="c"`, `l2_ids[1]="layout"`, the root name `sys` arriving as the method's FREE dynamic input (probe d1, output d1.lm1:226/252, 735-742). Translation succeeds; the name would fail only at run time. In the ENTRY it is refused at translation (the free-name check, l2_frontend_emit.lm2:7285-7290).

## B. The tables

- **What lands in the program tables:** the translated unit's own `table: source …` frames plus EVERY argv companion part's tables. Collector: `lm_compiler_program_tables` (l2_frontend_core.lm2:3415-3419 → `lm_compiler_tables_in_mode(…, unit_level=1)`, 3366-3408; a `table:` frame with `source` first is collected by `lm_compiler_table_call`, 3221-3364, and marked `LM_P0_NODE_INACTIVE` at 3388). Call sites: source at l2_frontend_emit.lm2:1957, each part at l2_frontend_emit.lm2:2152 inside `lm_compiler_parts_read` (2110-2172). Comment (1943-1945): "The program (steps/table-receiver.md §8, Q46): the source and the files named after it at the call. Their source tables … are built now, before anything is translated".
- **predef:-ed files contribute NO tables.** `predef:` takes one quoted path (`lm_compiler_take_predef`, l2_frontend_intern.lm2:660-674); its text is never parsed by l2trans — the path is only re-emitted into generated L1 (and split header/body by the `.h.lm1` suffix). Tables come only from source + argv parts. The two companion parts convert.lm2 and primitive.lm2 own `primitive.convert` and `primitive.description`.
- **How a unit reads another module's table:** the tables of source+parts sit in ONE flat array; lookup BY NAME: `lm_compiler_table_find(name)` (l2_frontend_lower.lm2:1086-1099, linear scan of `tb_name[]`), `lm_compiler_table_col(t, name)` (1100-1112). Consumers: `lm_compiler_prim_load` (l2_frontend_lower.lm2:1177+, `pr_t := table_find("primitive.description")`, refusal "the program has no source table `primitive.description`"), `lm_compiler_convert_load` (1144-1172, `cv_t := table_find("primitive.convert")`), the emit-side profile projection reads pr_t columns cell/reference/opaque/callable/descriptor (l2_frontend_emit.lm2:1400-1405, "# Generated exact scalar C aliases from primitive.description.").
- **The tool can pass extra parts — the parts list is argv:** cli_main sets `part_path_cell[0] := argv + a + 1; part_n_cell[0] := argc - a - 2 + check_only` (l2_frontend_emit.lm2:19516-19518). The stage tool already has the hook: `bld_machine_module_parts` (stage `tools/build.lm2:1184-1225`; wrapper `bld_machine_module_from` 1177-1182) takes a `primitive` argument that REPLACES the `primitive.lm2` part (1211-1213, comment at 1183 "An explicit table is a source input of this translation, not stage state"). The repo HEAD tool `tools/l2/build.lm2` still has the older `bld_machine_module` (754-784) with convert.lm2 + primitive.lm2 hard-coded (775-777) — the stage tool is ahead of the repo file here (the stage also carries `bld_cc`, absent at HEAD).

## C. --header

- **Writer:** `lm_compiler_emit_machine_module` (l2_frontend_emit.lm2:7627-7735). Header opened as `<header>.tmp` at 7649-7661; header content 7662-7664 + prototype loop 7665-7671; body content 7673-7705; publish (transaction) 7710-7733. On refusal NOTHING is written (d2/d3: no .lm1, no .h.lm1).
- **Header content** (probes d4/d8, verbatim):
  1. `# Generated by l2trans from <src>, a machine module (L2 section 20): edit that source, not this file.` — `lm_compiler_emit_machine_mark` (l2_frontend_core.lm2:12505-12512).
  2. `include: "<stddef.h>"` — fixed first line of `lm_compiler_emit_machine_preamble` (l2_frontend_core.lm2:12457-12503).
  3. the unit's `predef:` lines whose path ends `.h.lm1`, copied verbatim (`lm_compiler_pd_is_header` filter, l2_frontend_core.lm2:12367-12384; write at 12466-12472).
  4. the unit's `include:` line(s) verbatim on one `include:` line (12474-12487).
  5. the unit's `define:` lines copied verbatim — `lm_compiler_write_defines` (l2_frontend_intern.lm2:704-730), called from the preamble at 12491. CONFIRMED on the abi-unit shape (d4): `define: LMX_ABI_PROBE 1` landed in the header.
  6. `lm_compiler_emit_scalar_aliases` output (l2_frontend_emit.lm2:1400-1405 region; in d4: `include: "<stdint.h>"` + `type: L2S679FD861E3CDFB7E_unsigned_20long_20long unsigned long long`).
  7. `prototype:` … `end: prototype` with one `lm_compiler_emit_machine_sig(i)` line per machine EXPORT (`lm_compiler_m_machine_export`).
  A non-`.h.lm1` predef goes to the BODY instead (`lm_compiler_emit_machine_own_predefs`, l2_frontend_core.lm2:12492-12503; d8: body holds `predef: "d8.h.lm1"` then `predef: "l2src/lmx_arena_abi_extra.lm1"`). The os guard is body-only (preamble tail comment, 12497-12499).
- **What blocks other lines today:** the header's shape is fixed by emit_machine_module; to add lines you need a new emitter call in the header phase (7662-7671) — and content to print must come from somewhere (today only unit directives, tables and export signatures). There is no execution in a machine module: every root call is refused (below), so nothing can compute header text today.
- **GATE SITES** — all in `lm_compiler_machine_validate` (l2_frontend_core.lm2:12512-12580), run inside emit_machine_module (7633):
  - `--machine %s names no function with a body at the unit's root` — l2_frontend_core.lm2:12545 (also echoed by the --graph host at l2_frontend_graph.lm2:1410).
  - `a machine module's root runs a statement: it has no entry to run it` — l2_frontend_core.lm2:12551. Probe d5 verbatim: `l2trans error: …/d5.lm2:16:1: a machine module's root runs a statement: it has no entry to run it` + `atom=abi_probe_open`.
  - `a machine module declares a named Structure: it has no graph to hold it` — l2_frontend_core.lm2:12553. Probe d6 verbatim: `l2trans error: …/d6.lm2:1:1: a machine module declares a named Structure: it has no graph to hold it`.
  - `a method of a machine module is not a function with a body at its root: it has no graph to hold it` — l2_frontend_core.lm2:12557. Probe d3 verbatim (a BODYLESS fn in a machine module): `l2trans error: …/d3.lm2:16:1: a method of a machine module is not a function with a body at its root: it has no graph to hold it` + `frame=fn`. (`lm_compiler_m_machine`, l2_frontend_coords.lm2:1734-1760, returns 0 for a bodyless root fn, so the gate fires.)
  - Related: `a machine function reads a name of its unit: it has no unit` (12560) for dynamic reads; CLI: `--header FILE is a machine module's: it needs --machine NAME` (l2_frontend_emit.lm2:19482-19484), `--machine NAME is a machine module's: a library translation with no --construct` (19478-19480), a machine C name may not start `l2_` (19487-19489).

## D. The concept probe (abi-unit shape)

Unit shape (d4.lm2): `predef: "l2src/lmx.h.lm1"`, `include: "<stdint.h>"`, `define: LMX_ABI_PROBE 1`, five `table: source` frames (`LmxArenaBlock.field.class` / `.field.index` / `.field.address-depth` with role/at rows, `LmxArenaBlock.layout.backend` with a "typedef struct …" row, `define.value` with name/text rows), one machine fn with a body (`fn: abi_probe_open () int  return: 0`). argv: `--library --machine abi_probe_open --header OUT.h.lm1 unit.lm2 l2src/convert.lm2 l2src/primitive.lm2 OUT.lm1`, cwd = stage src.

- **d4 TRANSLATES (exit 0)** — the abi tables + defines + predef/include + one machine fn are all accepted today. Header and body as in section C. The tables themselves appear NOWHERE in the output (they are translator input only).
- **d2 (same + root call `sys\c\layout`)** — refused, verbatim:
  ```
  l2trans detail: unresolved entry name=sys
  l2trans error: /tmp/prelude-facts/d2.lm2:32:1: unresolved name
  l2trans detail: atom=sys
  ```
  The unknown-receiver refusal fires FIRST (check phase); with a receiver that RESOLVES (d5, root call of the unit's own method) the machine root-statement gate fires next (12551). So a root-call receiver in an abi unit needs BOTH: the receiver to resolve (a new branch) and the root-statement gate lifted/reordered for abi units.
- **d3 (signature-only `fn: abi_probe_sig_only (c.LmxArena@: arena) int` in the machine module)** — refused by 12557 (verbatim above). In a PLAIN program the same bodyless fn is ACCEPTED (d7, exit 0; it becomes an empty-bodied walker method m1).
- d1 (plain program with the same tables + defines + a fn whose body holds `sys\c\layout`): exit 0 — tables accepted in a program unit too; the call lowers as a free-input path read (section A).

## E. The tool side

File: `tools/l2/build.lm2` (repo HEAD). 57 `decl_` fns (`grep -c "fn: decl_"` = 57); dispatch `decl_write(path, kind)` at 1501-1620 (kind → fn). Call sites and build stage:

- **Frontend build — `bld_frontend` (648-710):** `bld_p0_l2` (2852; decl_write sites 3825-3903): `l1src/libc_abi.lm1` (51), `l1src/p0.h.lm1` (39), `l2src/l2_application.h.lm1` (46), `l2src/l2_immut_query.h.lm1` (47), `l2src/parser_alloc_port_l2.h.lm1` (48), `l2src/parser_scan_port_l2.h.lm1` (49), `l2src/parser_text_port_l2.h.lm1` (50), `l1src/p0_own_state.lm1` (40), `l2src/l2_machine_types_abi.h.lm1` (42), `l2src/l2_receiving_source_abi.h.lm1` (44), `l2src/l2_consumer_uses_abi.h.lm1` (45), `l1src/own.h.lm1` (41), `l1src/parser.lm1` (43). Then `bld_backend` (3938; decl_write at 3967): `l1src/l1_backend_scratch.h.lm1` (52).
- **Runtime build — `bld_runtime` (2610-2667):** `bld_kernel_l2` (1759; `decls_write_all` call at 1810) FIRST writes the declarations, then translates the machine modules (bld_machine_module calls 2463-2493+). `decls_write_all` (1636-1728): `src/l1src/libc_abi.lm1` (51) first, then the 36 kernel headers `src/l2src/<name>.h.lm1` kinds 0..35 in the order names[0..35] (lmx, lmx_arena_blocks, lmx_arena, lmx_implements, lmx_scratch, lmx_implements_resolve, lmx_source_names, lmx_post, lmx_graph_copy_owned, lmx_merge_owned, lmx_call, lmx_clock, lmx_process_deadline, lmx_schedule, lmx_gc, lmx_service, lmx_manager, lmx_manager_running, lmx_turn, lmx_settle, lmx_child, lmx_orphan, lmx_reparent, lmx_thread, lmx_root, lmx_message, lmx_value, lmx_primitive, lmx_walk, lmx_win32_api, lmx_posix_abi, lmx_array_grow_owned, lmx_dec_config, lmx_dec, lmx_deliver, lmx_interp — 1652-1689), then `l2src/lmx_thread_state.lm1` (36), `l2src/lmx_walk.lm1` (37), `l2src/lmx_walk_state_decl.lm1` (38). The C twins `headers/l2src/<name>.lm1.h` are regenerated later by `bld_headers`. Then `bld_driver_l2` (2553-2608): writes `l2src/l2_driver_state_decl.lm1` (`decl_driver_state`, 2573) and `l2_eternal_driver.lm1` (`decl_driver_carrier`, 2583) as L1 text, then translates `l2_driver.lm2` as a machine module WITH header (2607: `bld_machine_module(… "l2_driver", names, 13, 1)`) — the live decl-then-machine-module example.
- **Tool build — `bld_self` (2669-2703):** parts list = tools/{text,winargs,sha256,replay,build,suite}.lm2 (2686-2690); no decl_ calls.
- `lmx_arena.lm2`'s own head comment (stage `src/l2src/lmx_arena.lm2:20-22`) names the current route: the prototypes "are in lmx_arena.h.lm1, which L3 code of the recipe writes as L1 text (decls_write_all in tools/l2/build.lm2, the author's route of 2026-10-24)".

**Recipe sketch — `l2trans --header` on `l2src/lmx_arena_abi.lm2` instead of `decl_arena`:**
- argv exactly as `bld_machine_module` builds it (tools/l2/build.lm2:754-784): `fe --library --machine NAME1 --machine NAME2 … --header <src>/l2src/lmx_arena.h.lm1 <src>/l2src/lmx_arena_abi.lm2 <src>/l2src/convert.lm2 <src>/l2src/primitive.lm2 <src>/l2src/lmx_arena_abi.lm1`, cwd = stage `src` (the relative predef paths are read from there). Use the separate stem `lmx_arena_abi` so the abi unit's .lm1 does not overwrite `lmx_arena.lm1`; or the stage tool's `bld_machine_module_parts` (stage tools/build.lm2:1184-1225), whose `primitive` argument shows how to swap/extend parts. 6 h timeout already wired there (21600000U, 1222).
- Where it sits: inside `bld_kernel_l2`, in `decls_write_all`'s slot (call at 1810) — BEFORE the machine-module translations (2463+), because `lmx_arena.lm2` predefs `l2src/lmx_arena.h.lm1`. `bld_headers` afterwards still regenerates the C twin `headers/l2src/lmx_arena.lm1.h` — unchanged.
- What replaces the `decl_` call: the whole `bld_step` + `bld_hash_note` pair per abi unit (bld_machine_module already hashes .h.lm1 and .lm1, 780-783). `decl_write` kinds for the replaced headers disappear from decls_write_all's names/kind table.
- Today's gaps the design must close (from C/D): a machine module refuses root statements (12551) and refuses signature-only `fn:` declarations (12557) — the abi unit's ROOT CALLS and fn: signature strings are both refused today; the `sys\c\…` receiver resolves nowhere (unresolved name), and there is no emitter that prints table rows into the header — the header phase (l2_frontend_emit.lm2:7662-7671) has no hook for user content.

## Probe index (all under WSL /tmp/prelude-facts/, logs beside)

p1a-d (root-call forms, plain program), p2a-d (head-shape controls), d1/d1a/d1b (plain program, parts needed for a `fn:` unit — "a refusal said nothing" without convert/primitive), d2 (machine + root sys call), d3 (machine + bodyless fn), d4 (clean abi shape, exit 0), d5 (machine + known root call), d6 (machine + named Structure), d7 (plain + bodyless fn, exit 0), d8 (predef/include split). Invocation: `l2trans.exe 0 entry 0 -- [--library --machine NAME --header H] SRC [PARTS…] OUT` — the `0 entry 0 --` driver prefix is required (bare argv lands in the eternal driver's own suite).
