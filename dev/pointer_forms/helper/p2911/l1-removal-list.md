# L1 removal list — ALIVE/DEAD verdicts (CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Helper, 5 Dec 2026. READ-ONLY census + grep sweep on the WSL clone `/opt/apps/LMX` at HEAD `e91aa40ee96a7ec4c042163918b6c10745f01639` (5 Dec 2026 08:14 -0300; note: origin/main is 12 commits ahead — 17.6 Astra merge `1d223b2c6` empties `EXTRA_OVERLAY_ROOTS` in `tools/seed_tool.py`, which does not touch the base/src mechanism below). Windows checkout used for this receipt only. No edits, no builds, no commits.

Method: every tracked text file of the ten extensions `.lm2 .lm1 .lm3 .lm1.h .h.lm1 .tsv .py .sh .md .ps1` (20 864 files, 300 MB) was concatenated with path markers and swept twice with fixed-string patterns (full file name, then `name.h` / bare stem). `dev/test_migration/sonnet/files.tsv` is a classification inventory (group/owner/kind columns), not a runner; `.md` mentions are recorded as documentation, never as readers.

**Correction to the census fingerprint.** "Zero-predef" holds for the s5 chain only (`selfbuild/src` + `tree1c` translations). Corpus-wide, several of the nine ARE predef'd — by the *Windows-chain* copies in `dev/l2src_sandbox/` and the legacy root `l2src/`. And every one of the nine is **build-emitted**: the live builder `selfbuild/tools/build.lm2` embeds each header's full text and rewrites the file into the stage on every build (34 more `tools/build.lm2` mirrors carry the same emitters). The seed-base copies of the nine are therefore **byte-mirrors of emitter output** (verified: all nine `build2/opus-lw/stage-linux-s5-15/src/l2src/*.h.lm1` == `seed/linux/base/src/l2src/*` byte-equal), not hand-written sources. As *authored hand-written L1* they are already gone; the only holder of their bytes is an `.lm2`.

---

## G1. The nine zero-predef base-stage headers (seed/linux/base/src/l2src/ + seed/base/src/l2src/)

All nine: NO predef from any s5-chain unit; NO C include (absent from the `seed/headers` closure — `seed/headers/l2src/` holds 81 `.lm1.h`, none of the nine); not in `base/inputs.sha256` (inputs are `.lm2` only). Listed in `seed/*/base/EXTRAS.sha256`; derived C headers in `seed/*/base/headers/l2src/*.lm1.h`. Verdict per file — **DEAD as seed copy** (mirror of emitter output; the seed is not their live holder):

| file | emitter in selfbuild/tools/build.lm2 (HEAD) | corpus predef readers (resolve to sandbox/root copies, not the seed) | other mentions | verdict |
|---|---|---|---|---|
| `l2_immut_query.h.lm1` | `decl_l2_immut_query` :4612-4616, call :2189, `decl_write` :7208 (kind 47), `generated[38]/[39]` :7126-7127 | `dev/l2src_sandbox/l2_text_hash.lm1:2`, `l2src/l2_text_hash.lm1:2` — but `l2_text_hash` is the retired unit `tools/l2_harness.ps1:10376,10379` asserts ABSENT, and its target is absent from the sandbox flat set, so it cannot build | steps/gate-measure-20260927.md; haiku REPLACE-FORMS-TYPES.tsv (type-name table) | DEAD |
| `lmx_array_grow_owned.h.lm1` | `decl_array_grow_owned` :2058-2062 (2-line stub «Retired Array-growth API. See lmx_list_owned.h.lm1.»), `names[31]` :2291 in the 36-name header loop | the retired body `lmx_array_grow_owned.lm1:1` (sandbox + root twins) | — | DEAD |
| `lmx_dec.h.lm1` | `decl_dec` :2070-2075 (fputs :2071), `names[33]` :2293 | `dev/l2src_sandbox/lmx_dec.lm1:1`, `lmx_dec_selftest.lm1:3` (+ root twins) — the sandbox DEC line (vendored decNumber is compiled by build_l2src.ps1) reads its own copy | — | DEAD |
| `lmx_dec_config.h.lm1` | `decl_dec_config` :2064-2069, `names[32]` :2292 | only the self-referential predef inside `lmx_dec.h.lm1` texts | — | DEAD |
| `lmx_deliver.h.lm1` | `decl_deliver` :2076-2081 (fputs :2077), `names[34]` :2294 | `dev/l2src_sandbox/lmx_deliver.lm1:1` (+ root twin); `tests/lmx_deliver_selftest.lm1`, `lmx_runtime_selftest.lm1` predef the *body*, not the header | — | DEAD |
| `lmx_interp.h.lm1` | `decl_interp` :2082-2087 (fputs :2083), `names[35]` :2295 | `dev/l2src_sandbox/lmx_interp.lm1:1`, `dev/l3_interp/l3_exec.lm1:6` — a live *interface* for the L3-interpreter route, but read from the sandbox copy | dev/graph_interp/BODY_NODES.md; steps/review-log.md | DEAD |
| `parser_alloc_port_l2.h.lm1` | `decl_parser_alloc_port_l2` :4618-4622, call :2191, `decl_write` :7212 (kind 48), `generated[40]/[41]` | `dev/l2src_sandbox/parser_alloc_port.lm2:1`, `l2src/parser_alloc_port.lm2:1` (flat sandbox ports, not in the 280-fixture set) | next_core_tasks_v3_checklist.md; steps/review-log.md; dev/l2src_sandbox/l1src/own.h.lm1 (text) | DEAD |
| `parser_scan_port_l2.h.lm1` | `decl_parser_scan_port_l2` :4624-4628, call :2193, `decl_write` :7216 (kind 49), `generated[42]/[43]` | `dev/l2src_sandbox/parser_scan_port.lm2:1`, `l2src/parser_scan_port.lm2:1` | same class as above | DEAD |
| `parser_text_port_l2.h.lm1` | `decl_parser_text_port_l2` :4630-4634, call :2195, `decl_write` :7220 (kind 50), `generated[44]/[45]` | none from any unit (only the text of `l2src/l1src/own.h.lm1` / sandbox twin mentions it) | same class as above | DEAD |

### G1 removal mechanics — the seed exit, concretely (tools/seed_tool.py @ e91aa40ee)

What puts a `.h.lm1` into `seed/linux/base/src/`: **the EXTRAS loop of `refresh()`**, not the input list and not the include closure:

- `refresh` :152 takes the accepted stage; `base_rows` :127-133 reads the stage's `inputs.sha256` (the `.lm2` inputs); `include_closure` :136-150 governs only `seed/headers/` from the C files' quoted `#include` lines.
- :276-285 — for every file under stage `src/` and `headers/` NOT in `inputs.list`, not named `lmx_unit_*`, and (`headers/` or ending `.h.lm1`): store at `base/<rel>` **unless byte-equal to a tracked `selfbuild/<rel>`**; the digest list goes to `base/EXTRAS.sha256` :286. So base/src membership = *present in the stage's src tree at refresh time*.
- Downward: `assemble_base` :352-390 lays the next build's base stage from `base/inputs.sha256` + `base/EXTRAS.sha256` rows, taking bytes from `seed/<target>/base/<rel>` **or `selfbuild/<rel>`** (:366-374), refusing unresolved rows unless in `HELD.txt` (:363, :376-380).
- `refresh` rewrites `seed/` wholesale (:295-301: rmtree `c/headers/base`, rewrite + `MANIFEST.tsv`); `verify` :323-350 refuses a seed whose file set ≠ manifest. A hand deletion of seed files must remove the manifest rows in the same act (refresh does this by rewriting everything).

**Why deleting the seed copies alone does not stick:** build.lm2 re-emits all nine into the stage on every build (the `names[0..35]` loop `os_file_remove`s and rewrites each `src/l2src/<name>.h.lm1` + derives `headers/l2src/<name>.lm1.h`; the four individual `decl_write` sites :7208-7220), so the next refresh's EXTRAS loop (:276-285) re-stores them. Resurrection is guaranteed unless the emitter dies first.

**The exit that sticks (one commit):**
1. Remove the nine from the live builder pair — `selfbuild/tools/build.lm2` **and** `dev/leaf_writer/opus/l1/tree1c/tools/build.lm2` (the s5 overlay tree; the two differ at HEAD, both carry the emitters; 33 further `tools/build.lm2` mirrors are dead trees): the five `names[31..35]` entries, the five `decl_*` functions, the four `decl_write` sites :7208-7220, and the twelve `generated[]` rows (:7126-7133) for the nine `.h.lm1` + `.lm1.h` pairs. Note their *content* is already migrated: it lives in build.lm2's own text — an `.lm2`.
2. Delete the nine from `seed/linux/base/src/l2src/` + `seed/base/src/l2src/` and the nine derived `headers/l2src/*.lm1.h` from both seeds (with their `MANIFEST.tsv` rows, both seeds).
3. The next full build assembles a base stage without them (assemble_base reads only the two lists); nothing regenerates them; the next refresh finds no file at :276-285 and keeps them out.
Order guard: **no seed refresh may run against a stage built before that commit** — it would resurrect all nine from the old stage's src.

---

## G2. Duplicates of the parser-port headers elsewhere

| copy | readers found | verdict |
|---|---|---|
| `l2src/parser_{alloc,scan,text}_port_l2.h.lm1` (3) | none that open the root path (see G4's Q8 ruling) | DEAD |
| `seed/{linux/,}base/src/l2src/parser_*_port_l2.h.lm1` (6) | none — G1 set, emitter mirrors (stage s5-15 == seed) | DEAD with the emitters |
| `seed/{linux/,}base/headers/l2src/parser_*_port_l2.lm1.h` (6) | emitted by the same build.lm2 loop; **no C file includes them** (absent from the `seed/headers` closure) | DEAD with the emitters |
| `dev/mixa_sandbox/tools/legacy/headers/l2src/parser_*.lm1.h` (3) | the Mixa application's own legacy header set (Mixa build; outside this list's scope, recorded here because the grep found them) | out of scope |
| predef readers of the ports anywhere | `l2src/parser_alloc_port.lm2:1`, `l2src/parser_scan_port.lm2:1`, `dev/l2src_sandbox/parser_alloc_port.lm2:1`, `parser_scan_port.lm2:1` (flat sandbox units, outside the 280-fixture harness set) | the L2 ports stay until their own route is retired |

---

## G3. The 99 runner-less `.lm1` bodies in `l2src/tests/` (repo root)

All 99 sit flat in `l2src/tests/` (no subdirectories). One runner exists for exactly one file:

| file | readers found | verdict |
|---|---|---|
| `l2src/tests/l2_foreign_alloc_selftest.lm1` | `l2src/run_foreign_alloc.ps1` (translate_test `'l2src/tests/l2_foreign_alloc_selftest.lm1'`; sources joined from `$PSScriptRoot`) — the Windows foreign-alloc probe; its sandbox twin is separately staged+built by build_l2src.ps1 | **ALIVE** (1) |
| the other 98 (`lmx_*_selftest.lm1`, `l2_c_quoted_driver`, `l2_c_surface_driver`, `fmt_buf`, …) | no reader of the root path. Mentions found are non-readers: measured-behavior comments inside live L2 sources (`selfbuild/src/l2src/lmx_thread.lm2`, `lmx_root.lm2` cite `tests\lmx_app_*_selftest.lm1, run N`; the tree copies of `l2_frontend_emit.lm2` cite `tests/lmx_merge_selftest.lm1:36`); `tools/run_walk_selftest.py` doc lines (its `--test` resolves relative to `dev/l2src_sandbox`, so the root copies are unreachable); `tools/gate_row_accounting_probe.ps1` (sandbox `tests\` path); `memory/send_tb_final.py` (line-number citations); `dev/test_migration/sonnet/files.tsv` (inventory). No suite `.tsv` lists any of them (`tree1c/tests/full-suite.tsv`: 0 `.lm1` rows) | **DEAD** (98) |

Caveat carried from the census: the ~16 `.h.lm1` fixture headers in the same directory are **not** in this group and stay (46 `.lm2` tests predef them).

---

## G4. The old `l2src/` top-level set (112 `.lm1` = 44 `.h.lm1` + 68 bodies) + `l2src/l1src/` (6 `.lm1` + `p0.h`)

Governing fact, recorded in the reader script itself (`tools/build_l2src.ps1:126-131`): *«The root l2src is a copy of the sandbox kept in the old place, and nothing is built or tested there (author, 2026-09-26, Q8)»* — the staging uses `dev/l2src_sandbox` and only it. Every `predef: "l2src/<name>.h.lm1"` hit found elsewhere resolves to the **stage's** src (s5 chain) or the **sandbox staging** (Windows gate), never to the root tree.

| file(s) | readers found | verdict |
|---|---|---|
| `l2src/l2_foreign_alloc.lm1` | `l2src/run_foreign_alloc.ps1` (translate_module `'l2src/l2_foreign_alloc.lm1'`) | ALIVE-conditional (probe; live twin in the sandbox) |
| `l2src/lmx.h.lm1`, `l2src/lmx_graph_copy_owned.h.lm1` | predef'd by two root fixtures: `l2src/tests/library_sizeof_ptr_forms.lm2` (lmx.h), `l2src/tests/unit_sizeof_type_frame_refused.lm2` (lmx_graph_copy_owned.h) — only when run with the root tree as predef root. **Both root copies are STALE vs the seed twins (cmp DIFF; lmx.h.lm1 last touched 2026-09-27 c53988847)** — a latent defect if that route is used | ALIVE-conditional (2), stale |
| the other 42 headers + 67 bodies (incl. `harness/l2_eternal_driver.lm1`, `l2_text_hash.lm1`, `l2trans.lm1`, `l2_libc.lm1`, all `lmx_*.lm1`) | no reader of the root path. `tools/l2_harness.ps1:10376,10379` lists `'l2_text_hash.lm1'` under `Absent =` — a negative expectation satisfied by removal, not a reader. `l2src/harness/l2_eternal_driver.lm1`: the harness reads `dev\l2src_sandbox\harness\l2_eternal_driver.lm1` (:1388) — a path no longer tracked (removed by ef1488f21 «Move complete driver to ordinary L2»; its absence degrades to a FAIL row), and the driver now lives as the build.lm2 emission `src/l2_eternal_driver.lm1`. Seed `.lm1.h` provenance lines («generated by l1trans from l2src/…») are records, not readers | **DEAD** (109 top-level) |
| `l2src/l1src/*` (libc_abi.lm1, own.h.lm1, own.lm1, p0.h, p0.h.lm1, parser.lm1, parser_text.lm1) | zero references to the `l2src/l1src/` path anywhere in the corpus. `libc_abi.lm1` is a byte-freeze of build.lm2's emitted bytes (removable only together with the emitter, or kept as evidence — the design's call); the rest are stale drafts of the live seed bytes | **DEAD** (7 files) |

Count: **DEAD 116** (109 top-level + 7 l2src/l1src), **ALIVE-conditional 3** (l2_foreign_alloc.lm1 + the 2 stale fixture headers).

---

## G5. `dev/l1src_sandbox/` (2 `.lm1` + README)

| file | readers found | verdict |
|---|---|---|
| `dev/l1src_sandbox/parser.lm1` | none outside itself (it predefs repo `l1src/own.lm1` + `l1src/parser_text.lm1`); `git grep l1src_sandbox` over `.py .sh .ps1 .tsv .lm2` returns nothing but the directory itself | **DEAD** |
| `dev/l1src_sandbox/printTree.lm1` | none (predefs its sibling parser.lm1) | **DEAD** |

---

## G6. `dev/l2src_sandbox/` (278 authored `.lm1`: 114 flat + 160 `tests/` + 4 `l1src/`)

The census's "ad-hoc probes only, no formal runner" is **wrong**. The sandbox is the staged source set of the Windows chain — `tools/build_l2src.ps1` calls itself the Windows gate, and its staging globs cover the whole corpus:

| runner | what it reads |
|---|---|
| `tools/build_l2src.ps1` | ALL flat `dev/l2src_sandbox/*.lm1` (:144-146, `_win32/_posix` physicals skipped, 4 logicals staged from `_win32` :149-152), ALL `tests/*.lm1` (:157-158) + `tests/*.h` (:162-163), `l1src/*` (:177-178); compiles every non-selftest body to `obj/*.o`, including the tests-tree units «fmt_buf, the two C drivers» (:528-545); builds selftests per its header (:11) |
| `tools/l2_harness.ps1` | ALL flat `*.lm1` (:1167-1169) + the mapping (:1173) + `l1src/*` (:1175-1176) + `tests/*.h.lm1` and `tests/*.h` (:1183-1189) + `tests/lmx_implements_pending_views_selftest.lm1` (:1213) + the driver at `harness\l2_eternal_driver.lm1` (:1388, now untracked); runs the 280 `.lm2` fixtures |
| `tools/run_walk_selftest.py` | `SANDBOX/<test>` (`tests/lmx_walk_selftest.lm1` default, any `--test`), `SANDBOX/l2_libc.lm1`, `SANDBOX/l1src/libc_abi.lm1`, and every predef `"l2src/tests/…"` resolved **from the sandbox copies** (:91-97) |
| `tools/run_l3_selftest.py` | SANDBOX `lmx*.lm1` kernel + `l2_libc.lm1` + `SANDBOX/l1src` (default `--l1src`) for the unit root |
| `tools/gate_row_accounting_probe.ps1` | `l2src_sandbox\tests\lmx_primitive_thread_selftest.lm1` |
| `dev/l2src_sandbox/run_foreign_alloc.ps1`, `run_self_build.ps1`, `tripwire_gate_bounds.ps1`, `install_pin.ps1` | the sandbox's own copies (foreign-alloc pair; the L1 self-build against repo `l1src/`) |

Host twins: the `_posix` bodies are read on a POSIX host (`run_l3_selftest.py` picks `host = posix` and maps the four logicals; l2_harness does the same), so nothing is dead by host.

Verdict: **ALIVE 278 / DEAD 0** for the sandbox as a set — no file in it is free-removal. The removal path for G6 is the migration of the Windows chain itself (each unit moves to `.lm2`, then its sandbox file and its staging glob row go in the same act). Notable singles cited by receipts: `l2_foreign_alloc.lm1` + `tests/l2_foreign_alloc_selftest.lm1`, `tests/lmx_walk_selftest.lm1`, `tests/lmx_scratch_selftest.lm1`, `tests/lmx_primitive_thread_selftest.lm1`, `tests/lmx_implements_pending_views_selftest.lm1`, the `l1src/` four, `l2_libc.lm1`, the four `lmx_*_{win32,posix}.lm1` twin pairs.

---

## G7. `dev/l3_interp/` (19 `.lm1` = 8 bodies/headers + 11 `tests/`)

`tools/run_l3_selftest.py` EXISTS and is the route's runner: it takes every `dev/l3_interp/l3*.lm1` (:78) and all 11 `tests/l3_*.lm1` (ALL_TESTS :26-37, default all), staging the sandbox kernel + `SANDBOX/l1src` around them. `tools/l3_type_budget.py` is part of its default run. Wired into no suite/pipeline: references are docs only (`dev/README.md`, `dev/l3_interp/README.md`, `V1.md`, `dev/repo_audit/haiku/MOVE-PLAN.md`, steps/plan notes). Its own docstring records that `tools/build_l2src.ps1` «does not build dev/l3_interp at all».

| file(s) | reader | verdict |
|---|---|---|
| `l3_admit/l3_exec/l3_path(.h)/l3_recv(.h)/l3_thread(.h).lm1` (8) | `tools/run_l3_selftest.py` (standalone, manual) | ALIVE-conditional (legacy route, own runner) |
| `tests/l3_*.lm1` (11) | same runner, default run | ALIVE-conditional |

Note: `l3_exec.lm1:6` predefs `l2src/lmx_interp.h.lm1` — resolved from the **sandbox** copy by the runner's staging, not from any seed/base/root header.

---

## G8. `l1src/` (12 `.lm1` + `p0.h` + `port_parser.py` + `port_l1trans.py` + README) — the frozen-620db86 Translator-L1 chain

README claim confirmed: «These are wrapperless `.lm1` sources the new Translator-L1 compiles… Truth is the files in this directory and the logs under `build/l1trans/`… Ported from frozen `lingvamyxa_old_worked_version` @ 620db86.» Readers found (the chain is not reader-less):

| reader | what it reads |
|---|---|
| `dev/l2src_sandbox/run_self_build.ps1` (:19-26) | `l1src/p0.h.lm1`, `own.lm1`, `parser.lm1`, `l1trans.lm1`, `printTree.lm1`, `finalize.lm1`, `make.lm1`, `buildCore.lm1` — the L1 self-build that regenerates the tracked `lm1/build` C snapshot (B0 compiles the committed `lm1/build/l1trans.lm1.c`) |
| `l2src/tests/*.lm2` fixtures (8) | `predef: "l1src/parser.lm1"` ×4, `predef: "l1src/own.h.lm1"` ×4 — resolved against repo `l1src/` whenever those fixtures run with a root-CWD unit root |
| `dev/l2src_sandbox` units/tests | `predef: "l1src/libc_abi.lm1"` (7 units), `"l1src/own.h.lm1"` (4), `"l1src/p0.h.lm1"` (2) — the root copy is what they hit if the CWD is the repo root (the trap build_l2src.ps1:167-185 documents); the staged routes use the sandbox's own `l1src/` |
| `dev/l1src_sandbox/parser.lm1` | predefs `l1src/own.lm1` + `l1src/parser_text.lm1` |
| `tools/build_l2src.ps1` (:15, :184) | references root `l1src/libc_abi.lm1` as the translator-side set it deliberately does NOT use |

Verdict: **KEEP** (not a removal). The Windows FE0/self-build line and the fixture predefs read it; the census's keep-rationale (FE0 regeneration from the reference stage; `l1src/README`) holds, now with the concrete reader list. Removal moves to the migration's endgame, when the Windows L1 self-build line and the root-CWD fixture route are retired.

---

## SUMMARY

| group | files in scope | DEAD | ALIVE | ALIVE-conditional |
|---|---|---|---|---|
| G1 nine seed-base headers | 9 (+9 derived `.lm1.h` in the seeds) | 9 (+9) | 0 | 0 |
| G2 parser-port duplicates outside the seeds | 3 root `.h.lm1` (+12 derived in seeds/mixa noted) | 3 (+6 seed-derived) | 0 | 0 |
| G3 `l2src/tests/` bodies | 99 | 98 | 0 | 1 (`l2_foreign_alloc_selftest.lm1`) |
| G4 `l2src/` top-level + `l2src/l1src/` | 112 + 7 | 116 | 0 | 3 (`l2_foreign_alloc.lm1`, `lmx.h.lm1`*, `lmx_graph_copy_owned.h.lm1`* — *stale vs seed) |
| G5 `dev/l1src_sandbox/` | 2 | 2 | 0 | 0 |
| G6 `dev/l2src_sandbox/` | 278 | 0 | 278 (Windows-gate corpus, staging globs cover all) | 0 |
| G7 `dev/l3_interp/` | 19 | 0 | 0 | 19 (own standalone runner) |
| G8 `l1src/` chain | 12 (+p0.h, 2 porters) | 0 | — | KEEP (readers named; FE0/self-build line) |

Free-removal total: **228 files** (9 G1 + 3 G2 + 98 G3 + 116 G4 + 2 G5), plus the 18 derived seed C headers of the nine that leave with the same commit. Conditional: 23 (1+3+19) with named readers; G6 (278) and G8 (KEEP) belong to the migration itself, not to a cleanup commit.

**Mechanics note (G1, concretely):** the seed base's `src` membership is controlled by `tools/seed_tool.py` `refresh()`'s EXTRAS loop (:276-285: stage `src/**` minus `inputs.list` rows, minus `lmx_unit_*`, ending `.h.lm1` → `base/<rel>` unless byte-equal to a tracked `selfbuild/<rel>`; list written to `base/EXTRAS.sha256` :286) — the stage's file tree, not the include closure (`include_closure` :136-150 only feeds `seed/headers/`) and not the input list (`base_rows` :127-133). Because build.lm2 re-emits all nine into every stage, deletion from the seed alone is overwritten by the next refresh; the sticky exit is emitter-removal + seed deletion in one commit, then build (assemble_base :352-390 lays the base stage from `inputs.sha256` + `EXTRAS.sha256` only), then refresh (:295-301 rewrites the seed; verify :323-350 keeps manifest == file set). No refresh against a pre-commit stage in between.

---

## R0 approved lists (coder, 5 Dec) — the explicit free-removal paths

Counts: G3 = 98, G4 top-level = 109, l2src/l1src = 7 (6 .lm1 + p0.h) — total **214** repo-root paths. The coder-side total 220 = 214 + the six seed-derived parser C headers (G2): `seed/linux/base/headers/l2src/parser_{alloc,scan,text}_port_l2.lm1.h` + `seed/base/headers/l2src/parser_{alloc,scan,text}_port_l2.lm1.h` — seed files, they leave with the G1 commit, not with a root-only R0. Correction to the SUMMARY table above: G2 (3 root parser ports) is already inside the G4 109 — the free-removal grand total across G1-G5 is 225, not 228.

### R0.1 — G3 dead bodies of l2src/tests/ (98, l2_foreign_alloc_selftest.lm1 excluded)

```
l2src/tests/fmt_buf.lm1
l2src/tests/l2_c_quoted_driver.lm1
l2src/tests/l2_c_surface_driver.lm1
l2src/tests/lmx_app_chain_settle_selftest.lm1
l2src/tests/lmx_app_lanes_mail_selftest.lm1
l2src/tests/lmx_app_many_turns_selftest.lm1
l2src/tests/lmx_app_min_selftest.lm1
l2src/tests/lmx_app_poll_stale_selftest.lm1
l2src/tests/lmx_app_reroot_forbidden_selftest.lm1
l2src/tests/lmx_app_root_stub_selftest.lm1
l2src/tests/lmx_app_running_lane_selftest.lm1
l2src/tests/lmx_app_silent_parent_selftest.lm1
l2src/tests/lmx_app_two_live_selftest.lm1
l2src/tests/lmx_arena_attach_selftest.lm1
l2src/tests/lmx_arena_blocks_selftest.lm1
l2src/tests/lmx_arena_reopen_selftest.lm1
l2src/tests/lmx_arena_simple_selftest.lm1
l2src/tests/lmx_arena_table_selftest.lm1
l2src/tests/lmx_argv_letter_selftest.lm1
l2src/tests/lmx_call_gcall_selftest.lm1
l2src/tests/lmx_call_selftest.lm1
l2src/tests/lmx_callable_selftest.lm1
l2src/tests/lmx_chars_array_order_selftest.lm1
l2src/tests/lmx_child_selftest.lm1
l2src/tests/lmx_close_chain_selftest.lm1
l2src/tests/lmx_close_three_level_selftest.lm1
l2src/tests/lmx_close_watchdog_running_selftest.lm1
l2src/tests/lmx_close_watchdog_stepped_selftest.lm1
l2src/tests/lmx_copy_msg_terminal_selftest.lm1
l2src/tests/lmx_copy_ptr_share_selftest.lm1
l2src/tests/lmx_deliver_selftest.lm1
l2src/tests/lmx_dynarray_layout_selftest.lm1
l2src/tests/lmx_gc_selftest.lm1
l2src/tests/lmx_implements_table_selftest.lm1
l2src/tests/lmx_interp_walk_selftest.lm1
l2src/tests/lmx_kind_collision_selftest.lm1
l2src/tests/lmx_list_grow_selftest.lm1
l2src/tests/lmx_mail_cascade_selftest.lm1
l2src/tests/lmx_manager_running_selftest.lm1
l2src/tests/lmx_merge_into_selftest.lm1
l2src/tests/lmx_merge_override_selftest.lm1
l2src/tests/lmx_merge_parts_selftest.lm1
l2src/tests/lmx_merge_selftest.lm1
l2src/tests/lmx_multi_profile_merge_selftest.lm1
l2src/tests/lmx_orphan_drain_selftest.lm1
l2src/tests/lmx_orphan_mail_close_refusal_selftest.lm1
l2src/tests/lmx_orphan_selftest.lm1
l2src/tests/lmx_poll_selftest.lm1
l2src/tests/lmx_post_cursor_selftest.lm1
l2src/tests/lmx_post_mpsc_selftest.lm1
l2src/tests/lmx_post_sweep_selftest.lm1
l2src/tests/lmx_post_take_refusal_selftest.lm1
l2src/tests/lmx_primitive_selftest.lm1
l2src/tests/lmx_primitive_thread_selftest.lm1
l2src/tests/lmx_qualified_range_selftest.lm1
l2src/tests/lmx_range_cell_selftest.lm1
l2src/tests/lmx_root_before_turn_selftest.lm1
l2src/tests/lmx_root_host_selftest.lm1
l2src/tests/lmx_root_poison_selftest.lm1
l2src/tests/lmx_root_selftest.lm1
l2src/tests/lmx_runtime_implements_selftest.lm1
l2src/tests/lmx_runtime_selftest.lm1
l2src/tests/lmx_schedule_band_selftest.lm1
l2src/tests/lmx_scratch_selftest.lm1
l2src/tests/lmx_service_selftest.lm1
l2src/tests/lmx_settle_gone_child_selftest.lm1
l2src/tests/lmx_settle_mail_close_refusal_selftest.lm1
l2src/tests/lmx_settle_reads_node_selftest.lm1
l2src/tests/lmx_settle_selftest.lm1
l2src/tests/lmx_shared_method_selftest.lm1
l2src/tests/lmx_success_rule_selftest.lm1
l2src/tests/lmx_thread_children_selftest.lm1
l2src/tests/lmx_thread_graph_root_selftest.lm1
l2src/tests/lmx_thread_prefix_selftest.lm1
l2src/tests/lmx_thread_turn_selftest.lm1
l2src/tests/lmx_turn_selftest.lm1
l2src/tests/lmx_walk_admit_selftest.lm1
l2src/tests/lmx_walk_admit_throw_selftest.lm1
l2src/tests/lmx_walk_arith_mul_selftest.lm1
l2src/tests/lmx_walk_array_elem_selftest.lm1
l2src/tests/lmx_walk_break_selftest.lm1
l2src/tests/lmx_walk_call_data_selftest.lm1
l2src/tests/lmx_walk_call_dest_selftest.lm1
l2src/tests/lmx_walk_call_ret_arity_selftest.lm1
l2src/tests/lmx_walk_catch_selftest.lm1
l2src/tests/lmx_walk_deref_selftest.lm1
l2src/tests/lmx_walk_dyn_selftest.lm1
l2src/tests/lmx_walk_lt_signed_selftest.lm1
l2src/tests/lmx_walk_merge_model_selftest.lm1
l2src/tests/lmx_walk_merge_selftest.lm1
l2src/tests/lmx_walk_off_instance_selftest.lm1
l2src/tests/lmx_walk_put_of_selftest.lm1
l2src/tests/lmx_walk_put_ref_selftest.lm1
l2src/tests/lmx_walk_receive_if_selftest.lm1
l2src/tests/lmx_walk_receive_take_selftest.lm1
l2src/tests/lmx_walk_ref_put_selftest.lm1
l2src/tests/lmx_walk_selftest.lm1
l2src/tests/lmx_walk_typed_selftest.lm1
```

### R0.2 — G4 dead files of l2src/ top-level incl. l2src/harness/ (109, l2_foreign_alloc.lm1 + lmx.h.lm1 + lmx_graph_copy_owned.h.lm1 excluded)

```
l2src/c_quoted_abi.lm1
l2src/harness/l2_eternal_driver.lm1
l2src/indent_parse_probe.lm1
l2src/indent_stack_abi.lm1
l2src/l2_immut_query.h.lm1
l2src/l2_libc.lm1
l2src/l2_text_hash.lm1
l2src/l2trans.lm1
l2src/layout_deeper_abi.lm1
l2src/layout_prefix_abi.lm1
l2src/lmx_arena.h.lm1
l2src/lmx_arena.lm1
l2src/lmx_arena_blocks.h.lm1
l2src/lmx_arena_blocks.lm1
l2src/lmx_arena_refs.h.lm1
l2src/lmx_arena_refs.lm1
l2src/lmx_array_grow_owned.h.lm1
l2src/lmx_array_grow_owned.lm1
l2src/lmx_array_owned.h.lm1
l2src/lmx_array_owned.lm1
l2src/lmx_array_ref_owned.h.lm1
l2src/lmx_array_ref_owned.lm1
l2src/lmx_call.h.lm1
l2src/lmx_call.lm1
l2src/lmx_chars.h.lm1
l2src/lmx_chars.lm1
l2src/lmx_chars_owned.h.lm1
l2src/lmx_chars_owned.lm1
l2src/lmx_chars_selftest.lm1
l2src/lmx_child.h.lm1
l2src/lmx_child.lm1
l2src/lmx_clock.h.lm1
l2src/lmx_clock_posix.lm1
l2src/lmx_clock_win32.lm1
l2src/lmx_dec.h.lm1
l2src/lmx_dec.lm1
l2src/lmx_dec_config.h.lm1
l2src/lmx_dec_selftest.lm1
l2src/lmx_deliver.h.lm1
l2src/lmx_deliver.lm1
l2src/lmx_domain_selftest.lm1
l2src/lmx_gc.h.lm1
l2src/lmx_gc.lm1
l2src/lmx_graph_copy_owned.lm1
l2src/lmx_implements.h.lm1
l2src/lmx_implements.lm1
l2src/lmx_int.lm1
l2src/lmx_interp.h.lm1
l2src/lmx_interp.lm1
l2src/lmx_list_owned.h.lm1
l2src/lmx_list_owned.lm1
l2src/lmx_manager.h.lm1
l2src/lmx_manager.lm1
l2src/lmx_manager_running.h.lm1
l2src/lmx_manager_running_lane_posix.lm1
l2src/lmx_manager_running_lane_win32.lm1
l2src/lmx_manager_running_posix.lm1
l2src/lmx_manager_running_win32.lm1
l2src/lmx_merge_owned.h.lm1
l2src/lmx_merge_owned.lm1
l2src/lmx_message.h.lm1
l2src/lmx_message_selftest.lm1
l2src/lmx_orphan.h.lm1
l2src/lmx_orphan.lm1
l2src/lmx_pool.h.lm1
l2src/lmx_pool.lm1
l2src/lmx_pool_selftest.lm1
l2src/lmx_posix_abi.h.lm1
l2src/lmx_post.h.lm1
l2src/lmx_post.lm1
l2src/lmx_primitive.h.lm1
l2src/lmx_primitive.lm1
l2src/lmx_process_deadline.h.lm1
l2src/lmx_process_deadline_posix.lm1
l2src/lmx_process_deadline_win32.lm1
l2src/lmx_range.lm1
l2src/lmx_ref.lm1
l2src/lmx_ref_selftest.lm1
l2src/lmx_root.h.lm1
l2src/lmx_root.lm1
l2src/lmx_schedule.h.lm1
l2src/lmx_schedule.lm1
l2src/lmx_scratch.h.lm1
l2src/lmx_scratch.lm1
l2src/lmx_selftest.lm1
l2src/lmx_service.h.lm1
l2src/lmx_service.lm1
l2src/lmx_settle.h.lm1
l2src/lmx_settle.lm1
l2src/lmx_size.lm1
l2src/lmx_size_selftest.lm1
l2src/lmx_thread.h.lm1
l2src/lmx_thread.lm1
l2src/lmx_turn.h.lm1
l2src/lmx_turn.lm1
l2src/lmx_value_owned.h.lm1
l2src/lmx_value_owned.lm1
l2src/lmx_walk.h.lm1
l2src/lmx_walk.lm1
l2src/lmx_win32_api.h.lm1
l2src/p0_dump_alloc_counter.lm1
l2src/p0_dump_driver.lm1
l2src/parser_alloc_port_l2.h.lm1
l2src/parser_scan_port_l2.h.lm1
l2src/parser_text_port_l2.h.lm1
l2src/physical_line_abi.lm1
l2src/python_string_abi.lm1
l2src/registry_compact_abi.lm1
l2src/trailer_role_abi.lm1
```

### R0.3 — l2src/l1src/ set (7 = 6 .lm1 + p0.h; the bare p0.h has no reader — confirmed: zero references to the l2src/l1src/ path corpus-wide)

```
l2src/l1src/libc_abi.lm1
l2src/l1src/own.h.lm1
l2src/l1src/own.lm1
l2src/l1src/p0.h
l2src/l1src/p0.h.lm1
l2src/l1src/parser.lm1
l2src/l1src/parser_text.lm1
```
