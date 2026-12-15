# Windows catch-up — census and the route proposal (D-110)

helper, 5 Dec 2026 — proposal only, nothing applied. Full census receipt:
`d110-census-receipt.md` (254 lines, sections a-d, every claim file:line). Request ID:
CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## 1. What exactly the old frontend cannot translate

- The ACTIVE tools/lmxtool_methods.lm2 on Windows = the tree1c base copy — the only chain-layer
  holder at HEAD (astra_port is linux-only: start_pf_s5.sh:63, make_wt_tree.sh:40-41); 1854
  lines, byte-identical across tree1c working/HEAD/tree-src-win-s5-15/stage/selfbuild.
- The :1233 construct = `pe := exe_pe_offset(img, len[0])` (size_t local, variable offset used
  at :1235-36; exe_pe_offset defined in tools/build.lm2:672). It entered the ACTIVE copy in
  **d95defc53** (helper, 5 Dec 00:51 — the D-105 carrier, a C099 copy of selfbuild); the
  construct first reached git in **3f4d3b265** (opus, 2 Dec, the Astra delivery). The last good
  Windows build (coder-ptrfix01, 4 Dec 13:37) carried the base-stage tool text WITHOUT
  exe_pe_offset — win-s5-15 was the first Windows run where a frontend met this text.
- The sweep (the old frontend from seed-b929b387027f) over stage-win-s5-15: 77 l2src files —
  71 clean; the 6 plain-check-only refusals are ROUTE ARTIFACTS (the same constructs exist in
  base-stage texts the old frontend built; all four frontends on disk refuse them identically
  under check-only; the faithful build route — `--library --machine <exports>` per
  bld_machine_module_parts — passes lmx_walk_values, l2_graph_emit, p0_parser, l2_graph_tool).
- **Genuine blockers, measured in the faithful build route:**
  1. `lmxtool_methods.lm2:1233:9` (pe) — and the NEWEST accepted frontend (linux-str11 feh01)
     refuses it too in the reproduced route (the Linux str11 build-self passed — the route
     discrepancy is unresolved; the first R2 verification step below);
  2. `lmx_graph.lm2:591:9` — «unknown method», typed-callable local
     (`c.LmxConvertEntry: int_converter`), a180d7425, 2 Dec;
  3. `lmx_graph_run.lm2:3055:1` — «a machine function reads a name of its unit»
     (fn lmx_graph_number_from_group, a789cf655, 3 Dec), reproduced under the build's own
     121-name argv, flagged for one look at the frontend's dynamic marker;
  4. the composition gap (generation-independent): `suite.lm2:1408` (tree1c; the caller added
     by 72f887cf2, D-104/K15) calls `file_copy_executable`, but the win tree's `replay.lm2` is
     the stale seed/base blob without that fn — the definition exists only in selfbuild/astra
     replay (3f4d3b265), which the linux chain gets via the astra overlay and the win chain
     cannot. suite.lm2 is a part of the real lmxtool-methods translation: this blocks right
     after the pe line is dealt with.
- Tools: 25 files source-clean under closures; 11 are os:-block-dependent (per-file
  translation of parts-files is structurally impossible; their rows are method artifacts).

**Premise revision:** even a fully caught-up Windows FE0 (the str11 generation) still refuses
line 1233 in the reproduced route — the pe construct needs resolving independently of the
frontend catch-up, and the win tree additionally needs the replay carrier.

## 2. Route R1 — the chain of intermediate commits

From coder-ptrfix01 (4 Dec 13:37) forward through Linux-accepted commits, each translated by
the previous step's frontend (a separate Windows clone per step, FE0 of the previous step, base
s3-01; astra_port is not laid on Windows; tree1c carries the blockers). **R1 is structurally
dead as-is:** the pe construct and the composition gap enter at d95defc53 (5 Dec 00:51) —
BEFORE HEAD — and its tool source refuses both the old frontends AND (in the reproduced route)
the newest one. Crossing d95defc53 needs either a source rewrite of the pe construct to the
old-frontend-compatible form (a norm-side change — against the no-crutch rule) or a frontend
that translates it — i.e. R2 first. Risks: per-step full builds on Windows (~30-40 min each ×
the number of steps ≈ 5-8), plus the same blockers at d95defc53 regardless.

## 3. Route R2 — cross-translation (Linux frontend → win C → MinGW)

The line frontend on Linux (feh01 str11) translates the frontend sources with
`L2_OS_TARGET=win` → win-flavored C → MinGW on Windows → the FE0_OVERRIDE package
(l2trans.exe, l1trans.exe, l2_libc.o, launch.txt). What exists for the mirror direction:
cross_target_probe.sh / cross_target_phases.sh / lnx_* (win→linux probes, coder's 4 Dec
machinery). For Linux→win the translator-side machinery exists (the L2_OS_TARGET read at
l2_frontend_emit :19461-63 selects the win os-blocks; the translator's own target defaults to
its host).

Steps:
1. **The route-discrepancy test first** (before any packaging): reproduce the Linux build-self's
   exact lmxtool_methods translation (the unit argv of bld_self :4638+ / bld_machine_module_parts)
   with feh01 on Linux → must pass (the str11 tool built); then the SAME with L2_OS_TARGET=win.
   If win-target refuses where default passes — the os-block route difference becomes the finding
   to resolve before R2 proceeds.
2. Translate the frontend units with L2_OS_TARGET=win (the l2trans route, --library --machine,
   the feh01 of str11), l1trans → C, MinGW -c/link against the win headers of the stage.
3. The package lands as the FE0_OVERRIDE of the THIRD form (base s3-01, T1/RT0 s3-01).
4. Verification: the win-s5-15 build's selftests 20/0; then the Z4 battery (the harness ten rows
   incl. fence4 → the printed hello; the Codex delimiter script on cases_posix copies; the
   stage-path control; D-98 recorded).
Risks: os-block contents compiled by MinGW (CreateProcessW/`<windows.h>` — mingw1310_64 present,
the seed build used it); path forms (os_native UTF-8→UTF-16 exists); the win os-modules of the
tool (l1_backend_platform_posix vs the win twin — the win selection is per L2_OS_TARGET, the
same discipline as cross_target_probe proved for the mirror direction); the pe construct
(verification step 1 decides); the replay composition gap (independent of the route — the win
TREE needs a replay.lm2 of the line generation; a tree-layer decision: add the selfbuild/astra
replay to the win overlay, or copy it into a win-held folder).

## 4. Recommendation

**R2, with step 1 as the gate.** R1 cannot cross d95defc53 without a source crutch; R2 keeps
one translation authority (the line frontend), needs no intermediate norm changes, and its
machine (MinGW + the os-block selection) is already proven by the mirror probes. Time estimate:
the route-discrepancy test ~30 min; the cross-translation script + the first FE0 package ~1-2 h
(incl. MinGW iterations); the win-s5-15 build ~40 min; the Z4 battery ~1 h — **≈3-4 h elapsed**
plus the tree-composition fix for the replay carrier (a decision + one overlay line). R1
(alive variant via a pe-construct rewrite) = a norm change I do not recommend; as pure
intermediate builds it does not reach HEAD at all.


## CORRECTION (gate-zero, 5 Dec later): blocker #1 reclassified

The gate-zero run (d110-gate-zero.md) overturned section 1 blocker 1: on the TRUE route
(lmxtool_methods.lm2 + build.lm2 + 32 parts as ONE unit, cwd = stage src; the record.txt of the
accepted str11/s5-15 builds) the s5-15 feh01 TRANSLATES the pe construct (42 checks, 0 roots).
The earlier refusals came from the stale win-stage parts: every win-reachable build.lm2 lacks
exe_pe_offset (the definition exists only in the astra overlay and selfbuild/) -- the call does
not resolve and the assignment refuses at the destination atom. Blocker #1 = a COMPOSITION gap
(the same class as the replay carrier), not a frontend gap; the census sweep rows that refused
at :1233 must be read under this lens. Two REAL additions from the gate-zero:
1. the K27b win-setter had a genuine const-binding bug (os_env_set_stage(const char@) into
   os_native(char@)) -- refused at lmxtool_methods :100:99 on the win target before reaching the
   construct; FIXED in the working tree (both signatures made non-const, with the comment);
2. with the callee present, the win target translates the whole unit (the tree1c root text,
   win target: PASS).
Net: the Windows blockers are ALL composition (the stale build.lm2, the stale replay.lm2) plus
the now-fixed setter bug. The tree unification (17.6) removes the composition class; the
frontend generation gap remains only as the original D-110 question for the files the OLD
frontend genuinely cannot translate (the faithful-route census minus the composition rows).

