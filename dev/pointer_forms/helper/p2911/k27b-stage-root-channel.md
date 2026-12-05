# К27b — the stage root to the frontend through the environment (search + proposal)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. NOTHING applied to
the working tree. Full receipts: `k27b-census-receipt.md` (invocations, spawn, `stage`),
`k27b-env-receipt.md` (the env channel). Every claim below carries file:line; verified by two
read-only workers plus my own spot checks.

## 1. The census of every frontend invocation

ALL tool steps funnel through `bld_step_t` (`astra_port/tools/build.lm2:46`) → `os_run`
(`astra_port/tools/lmxtool_methods.lm2`). Every frontend step uses cwd = `<stage>/src`
(`src := txt_path(stage, "src")` — 14 sites: build.lm2 :231, :854, :1134, :2264, :2501, :3900,
:3962, :4030, :4089, :4459, :4573, :4908, :7695, inline :823) and ABSOLUTE unit paths built by
`txt_path` — a PURE concatenation (`selfbuild/tools/text.lm2:78-80`, `txt_cat3(dir, "/", name)`).

| invocation | site (astra) | cwd | unit paths |
| --- | --- | --- | --- |
| program L2 step | bld_program_k :277 (s5 :248) | `<stage>/src` | fe + source as given + `<stage>/src/l2src/convert.lm2`, `primitive.lm2` (:234-236) |
| machine modules (libc, kernel, driver, graph, frontend objects, p0, backends) | bld_machine_module_parts :1218; callers :1146, :3765-3803, :2445, :3949, :4051-4060, :4109/:4113, :7534-7573, :7734-7921 | `<stage>/src` | `<stage>/src/l2src/STEM.lm2|h.lm1` + convert/primitive |
| tool's own units (bld_self) | :4638 + step :4651 (s5 self :4527) | `<stage>/src` | `<stage>/tools/*.lm2` + convert/primitive (:4602-4636) |
| suite machines / rows | suite.lm2 :426, :385, :504, :521, :556-567, :629, :1019-1040 | `<stage>/src` (:567, :1040) | `suite_path` (:125-129): absolute kept, relative joined to the list's dir |
| replay row | replay.lm2 :602 | **`work`** (the exception) | row words RELATIVE to work (:675-699) |
| graph-check / emit-check | build.lm2 :4339, :4383 | `out` / `out/<mode>` | runs graph_trans (NOT l2trans); the L1 step :4396 uses `<stage>/src` |

Out-of-tool: `lw_build.sh:94` `cd "$S"` then absolute `build-self` args (:105, :131-139);
`guarded_build.sh:80` sets the tool's own cwd; `lw_selftests.sh:56-58` all-absolute;
`rows_set.py:169-171` graph-check with cwd=stage, absolute fixtures; `l2_check.sh`/`l2_check_fe.sh`
run l2trans directly from STAGE_SRC (relative `l2src/convert.lm2 l2src/primitive.lm2`);
`quick_s5.py` never runs the frontend; `build_from_seed.sh` is gcc-only. The records confirm
absolute unit paths on both hosts (Linux `/opt/.../stage-linux-str10/src/l2src/...`; Windows
`C:/Nyasha_Planet/...` forward slashes via `host.sh:11` `pwd -W`).
The cwd-must-be-src reason is recorded: `dev/l2src_sandbox/FABLE_GRAPH_ABI.txt:1508-1526`
(the predefs resolve relative to the CURRENT DIRECTORY) — the cwd convention stays untouched.

## 2. The env channel between tool and frontend

- Spawn: ONE function, `os_run` — win body `lmxtool_methods.lm2:99-244` (`CreateProcessW` :168,
  **lpEnvironment=0 → the child inherits**; cwd is an explicit argument :127), POSIX body
  :584-684 (`fork` :607 → `chdir` :615 → `execv` :640 → **inherits environ**). The host split is
  the L2 `os:` block (:11 win / :457 default), not #ifdef. Recipe executor `build.lm2:75`
  (`bld_step_t`); other callers `lmxtool_methods.lm2:907, 971, 1069`, `replay.lm2:602`.
- The tool NEVER writes the environment today: no setenv/putenv/SetEnvironmentVariable anywhere
  (reads only: `build.lm2:13,16` LM_CC/CC; `lmxtool_methods.lm2:533` PATH POSIX-only).
  A set-in-own-process call needs NO new includes: the tool's C parts already include
  `<stdlib.h>` (:7 — POSIX `setenv`) and `<windows.h>` (:5 — `SetEnvironmentVariableW`).
- The frontend reads EIGHT variables (all refused under `--check-only`, emit :19410-19411):
  L2_OS_TARGET (:19461-19463 + per-os-block re-read `sonnet/src/l2src/l2_frontend_helpers.lm2:4105-4113`),
  L2_RUNTIME_ROOT (:19465-19467; unset → the built-in default `l2src/`, emitted at
  `astra_port/tools/build.lm2:4699`, s5 :4563), L2_FAIL_MALLOC, L2_ALLOC_TRACE, L2_ALLOC_LOG
  (:19468-19506), L2_EXPR_PLACES_OUT (:18248), L2_PATH_FACTS (core :2706), L2_COLON_WRITES
  (`sonnet/src/l2src/l2_frontend_types.lm2:89`). The precedent pattern for the new reader.
- gcc and every other child share the env (the same `os_run`); `L2_*` variables are invisible
  to it — harmless. lmx-dev's spawn channel is separate Python (`runner.py:292-297`,
  `process.py:90`) and already passes custom env.

## 3. Who writes L2_RUNTIME_ROOT / L2_OS_TARGET

- `L2_RUNTIME_ROOT`: `tools/lmx_dev/configure.py:38` (the service template, value `l2src/` —
  equals the built-in default) and the mixa parity scripts (`dev/mixa_sandbox/**`,
  rationale `FABLE_GRAPH_ABI.txt:1508-1526`). The tool and the line scripts never set it —
  normal builds run on the built-in default.
- `L2_OS_TARGET`: `=default` only for POSIX-target cross builds/probes
  (`dev/linux_bootstrap/sonnet/cross_target_probe.sh:32-33`, `cross_target_phases.sh:18`,
  `lnx_phase_again.sh:18`, `lnx_port_probe.sh:30/34`, `build_recovery_tool.py:279`,
  `prepare_resume.py:374,378`, `seed_frontend.py:161`, `runtime_contract/run.py:149`).
  The tool never sets it; unset = the translator's own host target.

## 4. The `stage` variable in the tool

Accepted verbatim as `args[3]` in `tool_main` (`lmxtool_methods.lm2:1708-1844`, 15 command
sites) — NO normalization at acceptance. `txt_path` = pure concatenation; no backslash,
drive-case or realpath normalization anywhere in the tool (the only path-aware helpers:
`suite_dir_of` :104-122, `suite_path` :125-129, `os_native` UTF-8→UTF-16 only
`os_native_path.lm2:8-20`). The path FORM comes from callers: `host.sh:11` `pwd -W` gives
`C:/...` on Windows, `/...` on Linux; the SAME build.lm2 runs on both hosts. Consequently the
var value and the unit paths derive from the ONE `stage` text — a byte-wise prefix comparison
is form-independent (the coder's requirement), on both hosts.

## 5. The patch proposal (two files, both tracked, one active copy each)

1. **The tool sets the var** — `astra_port/tools/lmxtool_methods.lm2` (the active copy; s5's
   copy at 17.6): in `tool_main`, immediately after the `stage` acceptance of every command
   that takes it — `setenv("L2_STAGE_ROOT", stage, 1)` in the POSIX os-block /
   `SetEnvironmentVariableW(os_native(stage), …)` in the win os-block (os_native exists,
   :8-20). One call covers ALL descendants (inherit); nested tools (build-self) overwrite with
   their own stage. No new includes, no os_run signature change.
2. **The frontend names units relatively** — `dev/pointer_forms/sonnet/s5/src/l2src/
   l2_frontend_emit.lm2` (the one active copy): read `L2_STAGE_ROOT` in the :19461-19471 block
   (the L2_RUNTIME_ROOT pattern; unset/empty → the new behavior is OFF = today); add it to the
   `--check-only` guard list (:19410-19411 — the var changes emitted identifiers); helper
   `lm_compiler_unit_stage_rel(in_path)`: unset → 0; the var byte-prefixes in_path + a
   separator follows → the remainder with `\`→`/`, no leading `./`; else 0. Callers fall back
   to the path as given. The hash (:1860-1866) eats the relative name; both qualification
   diagnostics (:19196, :19199) print the same name. No getcwd, no new includes.
3. NEW-FILES.txt: not needed (both files tracked). selfbuild/inputs.sha256: not recomputed
   (17.6).
4. Coverage note: with the var set by the tool, the suite machines and the graph-check/emit-check
   fixture translations also become directory-independent (their units sit under the stage);
   the replay rows (cwd=work, relative words) and the direct l2_check runs (no tool → no var)
   keep today's behavior. The ten-of-twelve products the TOOL translates become equal across
   directories from str11 already.

## 6. The acceptance plan and the pair that gives twelve equal products

The twelve (`fixed_point_cmp.sh`): feh01/{l2trans.o, l2_libc.o, l1trans.exe, l2trans.exe,
launch.txt}, tool01/{lmxtool.o, lmxtool-tool.exe}, rt01/{driver.o, driver-observe.o},
rt02/{driver.o, driver-observe.o}, graph02/graph_trans-prod.exe.

- **str11** (first build with the change): FE0 (the seed's accepted frontend — NO reader)
  translates rt01 → rt01/driver.o and rt01/driver-observe.o keep the OLD absolute-path
  identifiers. Everything the NEW tool translates goes through feh01 (the new frontend) with
  the var set → relative names: the other TEN products are already directory-independent.
  Expected: **rt01 ≠ rt02** (the one-time break), ten of twelve equal across directories.
- **str11-g2** (FE0 = str11's feh01): all twelve relative-named.
- Therefore the first pair with TWELVE equal products is **str11-g2 ↔ str11-g3** (the same
  FE0, another stage directory) — or, after the fingerprint refresh from accepted str11
  (refresh + check build + bundle commit as in 17.5), **g2 ↔ the post-refresh build**.
  str11 ↔ str11-g2 CANNOT be the twelve-equal pair: its rt01 objects differ by construction.
- The fingerprint products (seed PRODUCTS.tsv, seven) carry rt02's driver.o — the refreshed
  fingerprint therefore pins relative-named objects; the next check build reproduces them in
  any directory.


## 7. The translators table (coder correction of section 6, verified 5 Dec)

The full run without a reference: T1 = the fingerprint TOOL, FE0 = the fingerprint FRONTEND
(both of the previous generation until the refresh). The stage tool01 appears only after
build-self; the runtime and graph steps run under IT (receipt: the s5-14-g3 build-runtime ran
under stage-s5-14-g3-tool01 with g2 feh01). build-self goes by the ACCEPTED frontend (K18, the
fast-build doc). The frontend objects (bld_frontend_objects :4109-4113) are built by T1 before
tool01 exists.

| product | tool / frontend | str11 | g2 (old fingerprint) | post-refresh build |
| --- | --- | --- | --- | --- |
| feh01 x5 (l2trans.o, l2_libc.o, l1trans.exe, l2trans.exe, launch.txt) | T1 / FE0 | absolute | absolute (T1-old sets nothing) | relative |
| tool01 x2 (lmxtool.o, lmxtool-tool.exe) | T1 / FE0 (build-self, K18) | absolute | absolute | relative |
| rt01 x2 (driver.o, driver-observe.o) | tool01-new / FE0 | absolute (FE0-old has no reader) | relative | relative |
| rt02 x2 (driver.o, driver-observe.o) | tool01-new / feh01-new | relative | relative | relative |
| graph02 (graph_trans-prod.exe) | tool01-new / feh01-new | relative | relative | relative |

Counts: str11 = 3 relative / 9 absolute (rt01 != rt02 holds); g2 = 5 relative / 7
directory-dependent (my count: g2-g3 gives FIVE equal, seven differ -- the conclusion stands:
g2/g3 are not built before the refresh). The refreshed fingerprint makes T1 set the var and
FE0 read it for every step: the build A <-> build B pair gives TWELVE equal products.
