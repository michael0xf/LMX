# Z4 — the Windows build of HEAD after str11, for D-96 (plan; nothing launched)

helper, 5 Dec 2026. The author's rule (to_fable2_fast_build.md, 245-253): a Windows binary is
built by a NORMAL build when the self-build of the SAME version is verified on WSL — str11
(D-108 + К27b) will be that WSL self-build. Full acceptances stay on WSL; the Windows run here
is a working build for the hosted-route checks.

## 1. The command

The producers change (frontend + tool: К27b; D-108 in the kernel), so every existing Windows
base (a4e, seed-e1-20261204, s5i03, seed-tree-20261204 — all of the s5-14 generation, whose
headers lack the strings-2 exports) turns a `--quick` plan full and stops at build-self by the
К20 trap (the linux-str01/linux-s5-11 lessons; the base headers lack `lmx_graph_word_text_length`
among the new exports). The sanctioned form is the full run WITHOUT a reference, FE0 = the
fingerprint's frontend, skipping the wide parts:

    FE0_OVERRIDE=<seed-build>/opus-seed-feh01/l2trans.exe LW_SKIP_PARTS=1 \
      bash dev/leaf_writer/opus/l1/start_pf_s5.sh win-str11

run from the LMX root (Git Bash; the PowerShell form is to_fable2_fast_build.md:63). The first
full build is free of the К20 trap: its build-self runs after its own runtime phase has written
the stage headers (the doc, «первая полная сборка от этого свободна»). The seed build directory
for FE0_OVERRIDE is the reused one under `build2/seed-build/` (built from the committed seed/ of
the line generation; the exact path is echoed by `bash tools/build_from_seed.sh --env`).

Sources: HEAD after your strings-2-adjacent commits and the str11 acceptance commit (the tree
then carries D-108 + К27b from the working files — nothing else).

## 2. The base and the fingerprint

No `--quick FULL_BASE` is passed, so no Windows full base is consumed. The fingerprint (the
committed seed/, generation s5-14) supplies FE0 and the chain start — valid: it is the line
generation the К20 analysis assumes, and the seed build is reused (build2/seed-build/, verified
303 files). The existing Windows full stages are not touched and serve only as evidence that
the machine completes full runs.

## 3. What compiles on Windows (the platform check rides on the build)

- frontend: `getenv` — `<stdlib.h>`, already included in the tool's C parts and standard in the
  frontend's emitted C; the reader lives in the :19461-19471 block, no new headers.
- tool: `setenv` (POSIX os-block only) / `SetEnvironmentVariableW(os_native(stage), …)` (win
  os-block) — `<stdlib.h>` (:7) and `<windows.h>` (:5) are already included in
  lmxtool_methods.lm2; `os_native` (UTF-8→UTF-16) exists (os_native_path.lm2:8-20).
  mingw provides both forms; the build itself is the compile check. If anything refuses, the
  refusal is a platform finding to record (D-98 discipline), not a workaround target.

## 4. What runs on its binaries, in order

1. Selftests of the stage (`lw_selftests.sh win-str11`; expect SUITE 20 rows, 0 failures).
2. D-96's observance on the hosted route: `entry_puts_triple_fence4.lm2` through the native
   route (emit → l1trans → gcc → link → run) — expect the printed `hello`; the interp route
   keeps its known door behavior (recorded as-is). К28 (coder, 5 Dec): the fixture now carries
   the family form (`sendMessage` exit; the old trailing `return: 0` refused as a valued
   return), so the machine route's graph-check may emit this program for the first time —
   recorded as-is, no expectation.
3. The nine `entry_puts_triple_*` through `tools/l2_harness.ps1` — the four rewritten rows get
   their real pins (lead `@('"x')`, lead_sq `@("'x")`, seven `@('x')`, seven_sq `@('x')` —
   the computed values from battery-str09 item6); Expect/Exit/Entry/Args unchanged.
4. `dev/pointer_forms/codex/p2911/check_string_delimiters.py` (the Codex script; exists,
   `python -I -B … GRAPH NEW_OUTPUT_DIR`) on COPIES of the active `cases_posix/` form, as
   agreed — not on the originals.
5. **The stage-path control** (coder, 5 Dec — the acceptance addition): in the generated C of
   the stage, search for the stage directory text (the absolute path) — take a representative
   unit's retained L1 per family, translate it through l1trans, grep -F. Expectation on
   Windows after Z4: NO family's C contains the stage path (the setter and the reader are
   both new here). On str11 (Linux): rt02's and graph02's C contain it NOT; rt01's and
   tool01's DO (their translator has no reader). This is the only run that sees the
   win-setter.
6. D-98 probes (`char: c '\r'` / `'\n'`) — recorded only, outside this task.

## 5. Time, lock, windows

- Full run with LW_SKIP_PARTS=1: the chain ≈ 20–30 min on this machine (the s5i03 evidence: a
  15–18-min tool build after a producer transfer, selftests ≈ 3.5 min) + selftests.
- The lock: machine.lock.d is shared with WSL (one build2 tree) — launch only when the WSL side
  is idle; per the author's rule the kernel window stays free for it («пока она идёт, окно ядра
  Windows остаётся свободным» — here mirrored: the WSL work goes on, the Windows slot builds).
- The lmx-dev permit is not consumed by lw builds; the MCP check operations stay available.

## 6. What you read for «ok»

This file; then the receipts: `build2/opus-lw/win-str11-build.out` (LW-BUILT + the stage
hashes), `win-str11-selftests.out` (SUITE 20/0), the harness output (the four pinned rows),
the delimiter script's TSV, and the fence4 native run log with the printed `hello` — D-96
closes on that print (the author's criterion; R3). If the hosted route refuses anything,
the refusal is recorded as-is and D-96 stays open with the named blocker.
