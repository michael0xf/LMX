# Tree unification plan (17.6), v2 — the topmost holder takes the astra bytes, one holder per path

helper, 5 Dec 2026 — v2 after coder's review (the shadowing-order blocker); NOTHING applied.
v1's «move into tree1c» was WRONG (tree1c = the bottom layer; the moved file would be shadowed
by the upper holders — the build would read the OLD files). Request ID:
CODER-HELPER-CORPUS-MIGRATION-20261204-13. Inputs: d110-carriers.md, d110-gate-zero.md, the
layer sweep of 5 Dec (every holder of the ten paths, per layer, with hashes — reproduced below).

## 0. The control step FIRST (unchanged)

`start_pf_s5.sh linux-s5-16` (HEAD e91aa40ee, the setter fix in; running) = the baseline:
selftests 20/0, the wide 665 vs linux-s5-15 (407), fixed_point twelve vs linux-s5-15 → Equal,
or a difference only where the setter signature passed (the tool products, possibly Graph).
The unified build compares against THIS control, not against s5-15.

## 1. The holders of the ten paths, per layer (top → bottom: s5 ×3 → pf ×3 → l1_3 ×3 → tree1c → astra)

| path | s5 (sonnet/helper/haiku) | pf (sonnet/helper/haiku) | l1_3 | tree1c | astra |
| --- | --- | --- | --- | --- | --- |
| tools/build.lm2 | sonnet **90c23ad7** (7876) | sonnet 1581e644 (7673) | sonnet d579fc97 (7616) | be87a7e2 (7603) | **a8caefa8** (7990) |
| tools/lmxtool_methods.lm2 | — | — | — | e5b6265e (1854, drifted) | **dcd978ae** (1874, the fixed setter) |
| tools/replay.lm2 | — | — | — | — | **438d13d1** (784) |
| tools/suite.lm2 | — | — | — | 228eafac (2151) | 228eafac (same) |
| src/l2src/l2_frontend_lower.lm2 | sonnet **4fe825a3** (22295) | sonnet 741921b6 (22255, older) | — | — | 4fe825a3 (same as s5) |
| src/l2src/lmx_clock.lm2 | — | — | — | — | **ff67fb52** (37) |
| src/l2src/lmx_manager_running.lm2 | — | — | — | — | **9788081a** (243) |
| src/l2src/lmx_manager_running_lane.lm2 | — | — | — | — | **5f706ed2** (124) |
| src/l2src/lmx_platform.lm2 | — | — | — | — | **c7cf9473** (224) |
| src/l2src/lmx_process_deadline.lm2 | — | — | — | — | **ebd2c806** (14) |

(The helper/haiku s5 and pf folders hold none of the ten. The base stage s3-01 blobs are
holders of ANOTHER chain — listed separately below, not touched.)

## 2. The assignment (в), v3 — the astra bytes go to the TOPMOST standard-chain holder; in the s5 chain only the PF-layer copies are removed

| path | single holder after the move | action |
| --- | --- | --- |
| tools/build.lm2 | dev/pointer_forms/sonnet/s5/tools/build.lm2 | REPLACE 90c23ad7 → a8caefa8 (+150/−36 one-way); REMOVE only dev/pointer_forms/sonnet/tools/build.lm2 (the pf layer) |
| tools/lmxtool_methods.lm2 | dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2 | REPLACE e5b6265e → dcd978ae (the К27b setter + the canonical graph-check comparison); tree1c/inputs.sha256 line updated in the SAME commit |
| tools/replay.lm2 | dev/pointer_forms/sonnet/s5/tools/replay.lm2 | NEW FILE (astra bytes; +8 lines carry file_copy_executable — the D-110 break) |
| tools/suite.lm2 | dev/leaf_writer/opus/l1/tree1c/tools/suite.lm2 | no action (one content already) |
| src/l2src/l2_frontend_lower.lm2 | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2 | no action (the topmost already holds the astra bytes); REMOVE only dev/pointer_forms/sonnet/src/l2src/l2_frontend_lower.lm2 (the pf layer, 741921b6) |
| lmx_clock, lmx_manager_running, lmx_manager_running_lane, lmx_platform, lmx_process_deadline | dev/pointer_forms/sonnet/s5/src/l2src/<name> | FIVE NEW FILES (the astra bytes) |

**Holders of OTHER chains (kept, per the review):** tree1c/tools/build.lm2 and
sonnet/l1_3/tools/build.lm2 serve the L1-chain compositions (tree1c alone = the L1 chain;
tree1c + l1_3 = PLAN-L1). The fact requested: the live overlay callers
(start_pf_s5.sh, make_wt_tree.sh) always lay ALL layers (tree1c + l1_3×3 + pf×3 + s5×3
[+ astra on linux today]); no live composition lays tree1c/l1_3 without s5 — but the L1-chain
compositions exist as separate producers, so the copies stay and are listed here as
other-chain holders. Also kept: selfbuild/tools + selfbuild/src/l2src (the base generation;
its clock/platform/deadline/replay blobs already equal the astra bytes), the base stage
s3-01 blobs, the historical dev/from_build2/sol-* scratch overlays.

NEW-FILES.txt: only for the files absent from the published list (selfbuild/inputs.sha256) —
the laying tool refuses first and the line goes in per its refusal (replay, lmx_clock,
lmx_platform, lmx_process_deadline are in the list per §2 of v1; lmx_manager_running,
lmx_manager_running_lane, and the s5 tools/replay.lm2 may not be — let the tool decide).

## 2b. The astra delivery leaves git (git rm, the same commit)

`git rm` of the ten files under dev/linux_bootstrap/sonnet/astra_port/ (the delivery docs —
WSL-BUILD.md and neighbors — stay). The live references to astra_port as a layer, updated in
the same commit (the grep of 5 Dec):
- tools/seed_tool.py:39 — EXTRA_OVERLAY_ROOTS (the linux root list);
- dev/leaf_writer/opus/l1/make_wt_tree.sh — the LW_EXTRA_OVERLAY block (:40-41) + the header;
- dev/leaf_writer/opus/l1/start_pf_s5.sh — the LW_EXTRA_OVERLAY branch (:61-63) + the header;
- seed/README.md:51 — the astra_port mention;
- to_fable2_fast_build.md — the mentions (checked next pass);
- CODER'S TOOLS, his call: shadow_check.py:27, tree_manifest_check.sh:25,
  verify_fail_census.sh:24-26, exports_check.py (two build.lm2 copies → one, s5).

## 3. The scripts

- start_pf_s5.sh: the LW_EXTRA_OVERLAY branch (:61-63) deleted.
- make_wt_tree.sh: the LW_EXTRA_OVERLAY block (:40-41) deleted.
- overlay_tree.py, NEW-FILES.txt (the six new entries), the manifests (regenerate at laying).

## 4. The exact pre-build check (ДОПОВНЕННЯ 1) and the acceptance (ДОПОВНЕННЯ 2)

- BEFORE the build: tree-src-linux-s5-17 (the unified laying) vs tree-src-linux-s5-16 (the
  control laying): the file SETS equal AND every file byte-equal — 0 diffs. Any difference —
  STOP (the composition is not byte-preserving; find it before spending a build).
- The acceptance stays FULL: selftests 20/0; the parser suite (556 / the nine known); the wide
  665 equal to the control; the twelve products by fixed_point_cmp vs linux-s5-16.

## 4b. The closing step (coder, 5 Dec): the fingerprint cycle on the unified tree

After linux-s5-17 accepts: the Linux fingerprint refresh from it per К19/К29 with the UPDATED
tools/seed_tool.py (:39 — the astra root removed): in the clone `bash tools/seed_refresh.sh
linux-s5-17` → verify → `bash tools/build_from_seed.sh --label linux-s5-17-check` → seven
products EQUAL → commit seed/ AND PUSH FROM THE CLONE; coder reads the PRODUCTS comparison and
pulls. The 17.1–17.4 cycle then has run end-to-end on the unified tree.

The CODER'S TOOLS updates join the move commit (the same paths-and-runs discipline — each run
after its edit): shadow_check.py:27 (the overlay chain — the new layer set),
tree_manifest_check.sh:25, verify_fail_census.sh:24–26, exports_check.py (one
tools/build.lm2 copy — s5; the exports-strings2.txt rules against it). tools/seed_tool.py:39
(EXTRA_OVERLAY_ROOTS): after the move astra_port holds no files — the root removed; it is the
К19 tool — TESTED BY A RUN after the edit.

## 5. The order and the risks (unchanged plus)

Order: (0) the control linux-s5-16 (running) → (1) this commit (coder, after this review) →
(2) the laying + the tree-equality check → (3) linux-s5-17 full + the acceptance → (4) the win
attempt on the unified tree (the FE0 per the frontend-sweep table) → (5) the later cleanup of
the other-chain stale blobs.

Risks (as v1 plus the corrected one): the win link libraries (the astra build.lm2 drops the
hardcoded -lshell32/-lbcrypt — test on the win attempt, add to the win branch if refused); the
compiler discovery (LM_CC/PATH instead of the hardcoded mingw path — record in the recipe);
the manifests regenerate (no product bytes change — proven by §4); the layer sweep must be
re-run at the move commit (no new holder appears between now and then).

## 6. The Windows note (coder, 5 Dec)

After the move the laid trees are equal BY CONSTRUCTION (the same bytes at the same paths) —
but a Windows build still needs an FE0 of the line generation: the frontend-sweep table
(D-110 step 2) decides which on-disk frontend translates the HEAD sources entirely, or the
R2 cross-translation packages one. The composition alone does not close D-110.
