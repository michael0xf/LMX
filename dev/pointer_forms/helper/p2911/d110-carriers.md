# composition census — no carriers placed

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13, helper, 5 December 2026. The carrier placement of the
D-110 step 3 was STOPPED before any file was written (the author's new sync rule: the tree unification goes
through git, no manual carrier copies). Nothing was placed and no tracked file was touched; this census is
the only file this request produced. The comparison work stands, so the census records what the win tree
holds today, path by path, against the line's active files of the astra Linux delivery
(`dev/linux_bootstrap/sonnet/astra_port`).

## How the holder of each path was established

The overlay order of `make_wt_tree.sh` / `start_pf_s5.sh` (the same layers in the same order; the scripts
take `LW_EXTRA_OVERLAY` last, which on Windows is empty and on Linux defaults to the astra folder):

    tree1c (the base, copied wholesale) -> dev/leaf_writer/{sonnet,helper,haiku}/l1_3
    -> dev/pointer_forms/{sonnet,helper,haiku}/{src,tools} -> dev/pointer_forms/{sonnet,helper,haiku}/s5
    -> [astra_port on Linux only]

The last layer that holds a path is its holder. For the paths no win layer holds, `overlay_tree.py` falls
back to the base stage `build2/opus-s3/stage-s3-01` (its blob must match `tree1c/inputs.sha256`) — so the
win tree takes the base-stage blob, the stale pre-delivery generation. 9 of the 10 paths are listed in
`tree1c/inputs.sha256`; `src/l2src/lmx_platform.lm2` is the one unlisted path (the same file
`astra_port/NEW-FILES.txt` declares for the Linux chain), and the win tree lacks it entirely. The precedent
commit d95defc53 carried `tools/lmxtool_methods.lm2` into `tree1c/tools/` — the same situation: tree1c is
the base, no later win layer holds the path.

## The census table

astra and holder sha256 in full; line counts in parentheses. «base stage» = the blob the win chain actually
takes for a path no win layer holds.

| # | path | astra sha256 (lines) | current win-side holder sha256 (lines) | equal / how they differ | os: win+default | Linux-specific inside |
|---|------|----------------------|----------------------------------------|-------------------------|-----------------|-----------------------|
| 1 | `src/l2src/l2_frontend_lower.lm2` | `4fe825a31d66fa89cb61ba19d8f826d6a64d0670ccc88867c42723d0a5127360` (22295) | ALREADY EQUAL: `dev/pointer_forms/sonnet/s5/src/l2src/` = the same `4fe825a3…` (22295) | byte-identical — the s5 layer, last of the win overlay, already carries the astra bytes (the older `dev/pointer_forms/sonnet/src/` copy `741921b661e5ac4b…`, 22255 lines, is shadowed by it) | no os: blocks | none; host-neutral codegen logic, machine-status call support (SPEC-L1-4 §5, `lm_compiler_emit_machine_status_call`) present in both |
| 2 | `src/l2src/lmx_clock.lm2` | `ff67fb529a133219b0b70013ca2389a576311bed4179a57873e9d7234c678fcc` (37) | base stage `e1acd077f8adb6b763b46b2f3e08780db6f50f8b49a797883f071494e69e6667` (37) | DIFFER, same length: the base blob calls `c.GetTickCount64()` directly and predefs `l2src/lmx_win32_api.h.lm1`; astra delegates to `c.lmx_platform_clock_read()` and predefs `l2src/lmx_platform.lm1` (4 call sites). selfbuild HEAD blob = astra bytes | no os: in the file; the platform module it names carries both branches | none; the win-hardcoded side is the stale blob, not astra |
| 3 | `src/l2src/lmx_manager_running.lm2` | `9788081a79a6ffdc94926e53535ad8b7e1fbeab170c1d3b4c084e691d6f8c89f` (243) | base stage `f314056373ce401c006a9bac65a927678a6a83752199a6c493994700d6c6363e` (147) | DIFFER: the base blob is the pre-delivery 147-line generation without the os: block; astra adds the shared schedule/manager API over a selected native handle (96 more lines) | `os:` at line 10 — `win:` CreateThread/WaitForSingleObject/CloseHandle; `default:` pthread/nanosleep — both branches present | none |
| 4 | `src/l2src/lmx_manager_running_lane.lm2` | `5f706ed265a44a69f8c23b80be719a6e7a0d07d8cdbb8ac40e19a365fdaf4794` (124) | base stage `86a27e6529dce91a4d1c6978c35d2dbc26be92207a880f88e39623d3c77ce21e` (42) | DIFFER: the base blob holds only the old pause/start/reap/join stubs; astra replaces them by the os:-branched lane bodies (pause 1 ms, start, reap, join) | `os:` at line 6 — `win:` Sleep/CreateThread/WaitForSingleObject; `default:` nanosleep/pthread — both branches present | none |
| 5 | `src/l2src/lmx_platform.lm2` | `c7cf94735b73eb1adb162b3f8feb72edf792de5095ff6f6c5c89cc9b7d7ddd4e` (224) | ABSENT from the win tree (not in `tree1c/inputs.sha256`, not in any win layer, and the base stage s3-01 does not hold the file) | DIFFER by absence: the win chain has no such file. The selfbuild HEAD blob equals the astra bytes (`c7cf9473…`), but selfbuild is not an overlay member; the base stage predates it | `os:` at line 10 — `win:` win32 (QueryPerformanceCounter-style clock, CreateEventW watchdog); `default:` POSIX (clock_gettime, pthread) — both branches present | none; this is the platform module astra lmx_clock and lmx_process_deadline delegate to — carrying them without it breaks their predef |
| 6 | `src/l2src/lmx_process_deadline.lm2` | `ebd2c806207f666bba04752c20e7f2fca8a6096df15e046ce12137bf9c1ded5f` (14) | base stage `bdb28c680c721986544665374ecd6c5af0c17311abd510303333b17f4495ead4` (67) | DIFFER: the base blob is the old win-hardcoded watchdog (CreateEventW/CreateThread inline, 67 lines); astra is the thin portable entry that delegates to `c.lmx_platform_deadline_arm(d, deadline)` (14 lines) and predefs `l2src/lmx_platform.lm1`. selfbuild HEAD blob = astra bytes | no os: in the file; the platform module carries both branches | none |
| 7 | `tools/build.lm2` | `a8caefa8378b8017782a4e6da2b946a9693dca86336f06da04d2b0cd7997466f` (7990) | LAST holder `dev/pointer_forms/sonnet/s5/tools/` `90c23ad7ea2d8fdd64a1b251556e49aa98cb62222ab11a2f9c7a31aead520886` (7876) — the 2-December win generation; `tree1c` (`be87a7e2df22b7e7…`, 7603), `sonnet/l1_3` (`d579fc97915cfeef…`, 7616) and `pf-sonnet/tools` (`1581e644d6b17221…`, 7673) all shadowed by it | DIFFER: 150 astra-only vs 36 s5-only changed lines over 31 hunks. The s5-only lines are the older forms of the same hunks: the hard-coded `char@: gcc "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"` (6 sites), the PE-only image compare, `-lshell32` / `-lshell32,-lbcrypt` literals, the direct `-Wl,--strip-debug` link steps, the old POSIX-header and driver predef fputs bodies, `l2trans-host.exe` copy. Astra replaces them by the general mechanisms: `bld_cc()` resolving LM_CC -> CC -> `os_build_default_cc()` through `os_find_program`, the PE+ELF dual image compare (`exe_pe_offset`/`exe_elf_image`), `os_build_child_libs()`, `bld_primitive_profile` with the extra `with_convert` parameter, newer generated-header texts (LMX_TYPE_NAME 38, LmxGraphPrint, operator_call fields) | the file's own `os:` occurrence sits inside a generated fputs string (the emitted l1_backend program selects `l1_backend_platform_win` / `l1_backend_platform_posix` — both branches); the `os_build_*` / `os_find_program` helpers it calls are defined in `lmxtool_methods.lm2` os: blocks, win and default | none |
| 8 | `tools/lmxtool_methods.lm2` | `e72d03ef2c9c730825f460558883cf89647a6d0f0368501f9846688744863382` (1870) | `tree1c/tools/` `e5b6265e24c4f4b0c19d4e75c78230d83bd9edeb59e4393d0146087d2b0e07a6` (1854) — the d95defc53 carrier, sole win holder | DIFFER — the carrier has drifted 16 lines behind the astra copy: astra adds К27b `os_env_set_stage` in BOTH os: blocks (`win:` SetEnvironmentVariableW, `default:` setenv) plus the `args[3]` stage wiring, and a newer graph-check answer comparison (canonical nonnegative int through `parse_entry`); the carrier still answers by the K15 byte-class check (digits 0..8, the value 4 included). Not touched per instruction; recorded for the coder's git-unification decision | two `os:` blocks (lines ~17 and ~484), `win:` and `default:` in both | none |
| 9 | `tools/replay.lm2` | `438d13d17a2076bfe216ff62a629bc0f10524421cad318606b8ad04ef44817cf` (784) | base stage `dfbc9c26c77eebaba416538536c1c8ff4e79ac70392ec02de91a4816562c0dcc` (776) | DIFFER — the D-110 break: astra adds exactly 8 lines in one hunk, holding `file_copy_executable` (2 references); the base blob has 0. `tree1c/tools/suite.lm2` line 1408 calls `file_copy_executable`, so the win chain calls a fn its replay does not define. Base-only lines: 0 — astra is a strict superset. selfbuild HEAD replay = astra bytes | no os: blocks | none |
| 10 | `tools/suite.lm2` | `228eafacf5f0ab50e3db13af5dad623f306b477698f473f145f6a46043af770c` (2151) | ALREADY EQUAL: `tree1c/tools/` = the same `228eafac…` (2151); the selfbuild HEAD blob is the same bytes too | byte-identical across astra, tree1c and selfbuild — nothing to carry | no os: blocks | none |

## Summary of the composition gap (records only, no action taken)

- Already carried (byte-identical at HEAD): `l2_frontend_lower.lm2` (through the sonnet s5 layer) and
  `suite.lm2` (through tree1c).
- The win tree lacks entirely: `lmx_platform.lm2` — the one path `tree1c/inputs.sha256` does not list.
- The win tree takes the stale base-stage blobs (pre-delivery generations): `lmx_clock.lm2`,
  `lmx_manager_running.lm2`, `lmx_manager_running_lane.lm2`, `lmx_process_deadline.lm2`, and
  `replay.lm2` — the last one is the direct D-110 break (`file_copy_executable` called by
  `suite.lm2:1408`, defined only in the astra replay). The astra clock and deadline predef
  `lmx_platform.lm1`, so the five form one dependency set with `lmx_platform.lm2`.
- Newer on the astra side, holder a strict older generation, no win-side-only hunk on either checked pair:
  `tools/build.lm2` (s5 copy of 2 December; both diff directions verified change-hunk only — a
  pure-addition hunk, the revert case, does not exist in either diff) and the d95defc53 carrier of
  `tools/lmxtool_methods.lm2` (16 lines behind: К27b stage env, canonical-int graph-check comparison).

## Actions of this request

None. No carrier file was placed, no NEW-FILES.txt line was written, no tracked file was modified; the
stop arrived before the first placement. The `git status` modification in the touched areas
(`dev/pointer_forms/sonnet/pnx/scan.tsv`) predates this request — it stands in the conversation's initial
status snapshot. The checks `check_dedent.py` / `py_compile` had no placed file to run on.
