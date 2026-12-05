# Tree unification plan (17.6) — one holder per file, host-independent composition

helper, 5 Dec 2026 — a plan for coder's review; NOTHING applied. Inputs: the composition census
(d110-carriers.md), the gate-zero (d110-gate-zero.md), the author's sync rule. Request ID:
CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## 0. The control step FIRST (the oracle stays clean)

Before any composition change: the full build of HEAD (e91aa40ee, the setter fix included) with
the CURRENT composition — `start_pf_s5.sh linux-s5-16` — is the baseline: twelve products vs
linux-s5-15 by fixed_point_cmp.sh → Equal, or a difference only where the setter signature
passed (the tool products, possibly Graph). Only when this baseline is recorded does the
unified-composition build compare against IT (not against s5-15).

## 1. The table (а): the astra-taken paths vs the win holders

| path | astra (lines) | win holder today | verdict |
| --- | --- | --- | --- |
| src/l2src/l2_frontend_lower.lm2 | 4fe825a3 (22295) | pf-sonnet s5 = same bytes | already one content; two holders |
| src/l2src/lmx_clock.lm2 | ff67fb52 (37) | base-stage blob (37, GetTickCount64 + win32 api header) | differ: astra delegates to lmx_platform |
| src/l2src/lmx_manager_running.lm2 | 9788081a (243) | base-stage blob (147, pre-delivery) | differ |
| src/l2src/lmx_manager_running_lane.lm2 | 5f706ed2 (124) | base-stage blob (42) | differ |
| src/l2src/lmx_platform.lm2 | c7cf9473 (224) | ABSENT from the win tree | the keystone of the five |
| src/l2src/lmx_process_deadline.lm2 | ebd2c806 (14) | base-stage blob (67, old win-hardcoded watchdog) | differ |
| tools/build.lm2 | a8caefa8 (7990) | pf-sonnet s5 90c23ad7 (7876, 2-Dec; mingw ×6 hardcoded, PE-only) | differ: astra +150 new lines, clean one-way additions |
| tools/lmxtool_methods.lm2 | e72d03ef (1870) | tree1c carrier e5b6265e (1854, pre-К27b) | carried but drifted 16 lines |
| tools/replay.lm2 | 438d13d1 (784) | base-stage blob (776; no file_copy_executable) | differ: astra = strict superset (+8 lines = the D-110 break) |
| tools/suite.lm2 | 228eafac (2151) | tree1c = same bytes | already one content |

## 2. The line-internal twins (б)

- selfbuild/ blobs of lmx_clock, lmx_platform, lmx_process_deadline, replay ALREADY equal the
  astra bytes (measured) — the astra delivery and selfbuild moved together; the stale copies
  live only in the base stage (s3-01) and the win-layer holders.
- l2_frontend_lower: pf-sonnet s5 = tree1c-carried-to-be = astra (one content, three holders).
- lmxtool_methods: tree1c carrier (d95defc53) + astra — the carrier drifted (no К27b setter, no
  canonical graph-check comparison); the astra bytes are the line's current form.
- build.lm2: astra vs pf-sonnet s5 = +150/−36 one-way (the −36 = the old win-hardcoded forms:
  the mingw path ×6, PE-only compares, -lshell32/-lbcrypt); NO reverse hunks — no win-side work
  is lost by taking the astra bytes.
- suite.lm2: three identical holders (astra = tree1c = selfbuild).

os:-block census: EVERY astra file that uses os: carries BOTH branches; nothing Linux-specific
inside any astra copy — the win-hardcoded sides all live on the STALE WIN-HOLDER side.

## 3. The proposal (в): move, don't duplicate

**Move the ten astra files into tree1c** (the base layer both hosts' chains inherit) and REMOVE
astra_port from the overlays entirely. Rationale: the astra bytes are host-neutral (both os:
branches, zero Linux-specifics); tree1c is the first layer of every overlay — one holder, both
hosts take the same bytes by construction; the LW_EXTRA_OVERLAY machinery and its
linux-only-ness disappear.

Concrete changes:
1. Copy the ten astra files over their tree1c paths (tools/build.lm2, tools/lmxtool_methods.lm2,
   tools/replay.lm2, tools/suite.lm2 already exist there — overwritten with the astra bytes;
   the five src/l2src files = NEW in tree1c: l2_frontend_lower.lm2, lmx_clock.lm2,
   lmx_manager_running.lm2, lmx_manager_running_lane.lm2, lmx_platform.lm2,
   lmx_process_deadline.lm2 — six, with NEW-FILES.txt lines per the rule).
2. start_pf_s5.sh: delete the LW_EXTRA_OVERLAY branch (the win chain never had it; the linux
   chain loses the astra layer — its files now come from tree1c, the SAME bytes).
3. make_wt_tree.sh: delete the LW_EXTRA_OVERLAY block (:40-41 area).
4. overlay_tree.py: no change (it takes the layers it is given).
5. NEW-FILES.txt: the six new entries; the manifests (tree inputs.sha256) regenerate at the
   next laying — expected.
6. The shadowed duplicate holders (pf-sonnet s5's l2_frontend_lower/lmx_clock etc.) stay in git
   for now (shadowed = harmless) — a later cleanup removes them once both hosts build from the
   unified tree; one holder per file is the END state, reached in two steps to keep this change
   reviewable.

## 4. The check (г)

1. linux-s5-16 (the control, current composition) — recorded first (§0).
2. The unified composition: `start_pf_s5.sh linux-s5-17` (full) — twelve products vs
   linux-s5-16 by fixed_point_cmp.sh → Equal expected: the moved files are the SAME bytes the
   astra overlay already delivered on Linux; the composition change removes the layer, not the
   bytes. The parser suite + selftests as always.
3. On Windows: the composition equals Linux by construction (the same layers; no astra branch).

## 5. The order and the risks (д)

Order: (1) the control build linux-s5-16 (running); (2) the move commit (the ten files +
NEW-FILES.txt + the two script edits) — coder's review, one candidate linux-s5-17; (3) the
twelve-vs-control comparison + the suites; (4) the win-side attempt (win-s5-15-r2) on the
unified tree with an FE0 of the line generation (per the frontend-sweep result — the D-110
step 2 table decides which frontend, or R2 cross-translation); (5) the later cleanup of the
shadowed duplicates.

Risks:
- **The win link libraries**: the old s5 build.lm2 hardcoded `-lshell32 -lbcrypt` on the win
  link; the astra form drops them (os_build_child_libs / LM_CC via os_find_program instead).
  The win tool's os-blocks (CreateProcessW…) may need system libs mingw links implicitly —
  verify on win-s5-15-r2; if the link refuses, the missing libs go into the astra form's win
  branch explicitly (a one-line addition, not a revert).
- **The compiler discovery**: LM_CC/CC/PATH replace the hardcoded mingw path — set LM_CC on
  the first Windows run (or keep PATH resolution) and record it in the recipe.
- The fingerprint manifests change (the tree inputs) — the next refresh regenerates; no
  product bytes change (the check in §4.2 proves it).
- The base-stage blobs (s3-01) stay stale — the base feeds only the win builds BEFORE the
  catch-up; after the win FE0 of the line exists, the base regenerates from the win seed
  refresh (the same K19 flow).
