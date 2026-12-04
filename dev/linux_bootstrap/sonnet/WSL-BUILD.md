# WSL build of the L2 chain: what runs, what blocks, the path

Sonnet, 4 Dec 2026, request OPUS-SONNET-WSL-BUILD-20261204-02. Host: WSL Ubuntu 22.04 (gcc 11.4.0, cmake 3.22.1, python 3.10.12, 16 cores,
7.6 GB), checkout `/opt/apps/LMX` (it stood on `76dedfc6f`; `git pull --ff-only` brought it to `8edf13cc6`, which has `seed/`). Windows side: the
`seed/` of the accepted stage a4e ([seed/README.md](../../../seed/README.md)). Logs are in `build2/seed-build/` and `build2/linux-probe/` (untracked).

## In short

1. **The Windows seed cannot serve Linux, by design.** The frontend translates for a target: `L2_OS_TARGET=win|default`
   (`selfbuild/src/l2src/l2_frontend_helpers.lm2:3621`, `lm_compiler_os_target`); the branches of `os:` blocks are picked at translation time and the
   C carries a guard (`#ifdef _WIN32 / #else int l2_os_target_guard = l2_os_translated_for_win;`), which is a compile error on the other host.
2. **The Windows chain can make the Linux C.** The same recipe phases with `L2_OS_TARGET=default` give POSIX C (`driver.c`, `lmxtool.c`,
   `l2trans.c`, `backend.c`, `l2_libc.c`). With the sources of the s5 line as they are, it compiles on Linux but does not link (8 Win32 calls).
3. **With Astra's Linux delivery (3f4d3b265) merged into the s5 sources plus two one-line casts, it compiles with the recipe's strict flags (0 errors),
   links, and runs.** The ELF frontend translates Astra's smoke library, the ELF `l1trans` turns it into C, gcc builds it, and
   `LMX_KIT_NATIVE_SMOKE_PASS cases=8 calls=16`.
4. **`tools/build_from_seed.sh` is now one script for both hosts** (compiler `LMX_GCC`/`LM_CC`/`CC`/default; POSIX flags and `-pthread` on Linux; `.exe`
   names kept, as in Astra's bundle). The Windows result is unchanged (regression: all objects byte-equal, executables equal but for the PE time stamp).
   `seed/linux/` (candidate, see below) builds on Linux in about 1.5 minutes.
5. **The Linux tool built the kernel runtime on Linux** (recipe phase `build-runtime`, 210 s, objects byte-identical to the direct compile; see the addendum).
   **Not done:** a full s5 build on Linux (`lw_build.sh` needs `powershell`/`guarded_build.ps1` and `C:/Nyasha_Planet/LMX` paths) and the kernel self-tests.

## The experiments, in order

| step | what | result |
| --- | --- | --- |
| 1 | `gcc -fsyntax-only` of every Windows seed C on Linux (`syntax_check.sh`) | `l2_libc.c`, `backend.c`: clean. `driver.c:118729` `#include <direct.h>` missing (then the guard at :118732); `lmxtool.c:6` includes `seed/headers/l2src/lmxtool_methods.lm1.h:9` `<windows.h>`, `:10` `<bcrypt.h>`; `l2trans.c:189774` guard `l2_os_translated_for_win` undeclared; `rt0/driver.c:99953` `<direct.h>`. Win32 uses in the seed: `notes/win32-in-seed.md` (Haiku): `lmxtool.c` 118, `driver.c` 16 (`GetTickCount` 4, `WaitForSingleObject` 7, `Sleep` 2, `_mkdir`), `l2trans.c` 5, `backend.c` 3 (it has both branches under `#ifdef _WIN32`: `MoveFileExA` :24782, `rename` :24864). |
| 2 | probe p1: `build-runtime`, `build-self`, `build-frontend-host` of a finished stage with `L2_OS_TARGET=default` (`cross_target_probe.sh`, `cross_target_phases.sh`), on a private copy | all five C files generated (the phases end at the Windows C compiler, as expected). On Linux: all six units compile (`wsl_compile_posix_seed.sh`), **link fails**: `GetTickCount64`, `WaitForSingleObject`, `CloseHandle`, `SetEvent`, `GetCurrentThreadId`, `CreateThread`, `Sleep`, `CreateEventW` from `lmx_clock`, `lmx_process_deadline`, `lmx_manager_running(_lane)`, `lmx_post`. Cause: the s5 line stands on the base stage s3-01, older than Astra's commit, so those modules have no POSIX branch. |
| 3 | probe p2/p3: Astra's `3f4d3b265` merged (`astra_port_merge.py` → `astra_port/`): seven files replaced (the base stage holds them byte for byte as before the commit), `lmx_platform.lm2` new, `tools/build.lm2` merged three ways (2 conflicts, both "keep both"), `l2_frontend_lower.lm2` merged clean | the POSIX translation stops twice: `lmx_manager_running.lm2:65:38` and `lmx_manager_running_lane.lm2:68:32` "assignment value has unknown type" (`lane\slot`, `box\work` are `@: void` fields passed on). **Both frontends, a4e's and s5's, refuse it**, on target `default` only (`win` passes); a cast `(cast: (@) …)` fixes each (`PORT_FIXES` in `astra_port_merge.py`). |
| 4 | probe p3 after the casts, compiled and linked in WSL (`run_wsl_compile.sh p3 posix-seed-02`) | `l1trans`, `l2_libc`, `driver`, `driver-observe`, `l2trans`, `lmxtool` compile with the strict flags + `-D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread`, 0 errors; `l2trans-host.exe` (ELF, 3.4 MB) and `lmxtool-tool.exe` (ELF, 2.9 MB) link. |
| 5 | run: ELF frontend on `kit/check_inputs/smoke.lm2` | `--primitive-profile` rc 0; `--library --machine … smoke.lm2` rc 0; ELF `l1trans` rc 0; gcc; `LMX_KIT_NATIVE_SMOKE_PASS cases=8 calls=16`. |
| 6 | `tools/run_self_build.sh` (the L1 chain, tracked seed `lm1/build`) in WSL | B0 compiles; pass 1 fails: `l1trans error: cannot read import l2src/l1_backend_text.h.lm1`. `l1src/l1trans.lm1:2-3` imports generated L2 headers that exist in no tracked path except `seed/base`. So even the L1 chain does not start on a clean clone. |
| 7 | `LMX_SEED_TARGET=linux tools/build_from_seed.sh` on Linux from `seed/linux` | compiler `/usr/bin/gcc`; six objects, two links, base stage assembled; about 1.5 min. |

## The old project's principle, and ours

The old project (`lingvamyxa_old_worked_version`) has **one** generated C seed and picks the platform inside it with the preprocessor
(`lm1/build/own.lm1.c:945-946`; CMake `WIN32`/`UNIX` at `CMakeLists.txt:72-79`; `.sh` uses `uname`). Our translator picks the branch **before** the C
exists and stamps the target into it. Two ways to one description for both hosts:

* **A, per-target seeds (prototype in this commit).** `seed/` = win, `seed/linux/` = linux, each with its manifest, produced by the same chain with
  `L2_OS_TARGET`; one script, one rule per platform. Needs only the porting below. `tools/seed_tool.py refresh-probe` makes `seed/linux/` from a probe.
* **B, one seed, preprocessor inside the C (the old way).** The frontend would emit both branches of an `os:` block under `#ifdef _WIN32 … #else … #endif`.
  A frontend change and a new acceptance; the guard disappears. Not tried.

## What is needed next (decisions for Opus and the author)

1. **Take Astra's delivery into the s5 line.** `astra_port/` is the merge (10 files) plus the two casts; the casts hide a frontend limitation (a void
   pointer field passed to a pointer parameter); say whether to fix the frontend or her code. Taking the port changes the Windows products too (new
   modules in the driver): a new acceptance.
2. **`seed/linux/` is a candidate**, made from unaccepted sources (`astra_port` + casts); no accepted products to compare with
   (`PRODUCTS.tsv` absent). It shares `seed/base` (Windows generation s3-01 headers) and uses the seed's own runtime as `RT0` (no s2k04 pairing): both
   untested for a full `lw_build.sh` run on Linux.
3. **A POSIX `lw_build.sh`/`start_pf_s5.sh`:** root path from the script's own place instead of `C:/Nyasha_Planet/LMX`, a POSIX memory guard in place of
   `guarded_build.ps1` (Astra's kit has one idea to reuse; `ulimit -v` or a `/proc/meminfo` watcher are the plain ones), no `powershell`.
4. **The L1 chain** needs its generated imports (`l2src/l1_backend_*.h.lm1`) from somewhere tracked; `seed/base` has them.

## Files here

`WSL-BUILD.md` (this note); scripts: `syntax_check.sh`, `syntax_check_probe.sh`, `cross_target_probe.sh`, `cross_target_phases.sh`,
`lnx_port_probe.sh`, `lnx_phase_again.sh`, `wsl_compile_posix_seed.sh`, `run_wsl_compile.sh`, `wsl_build_runtime.sh`, `astra_port_merge.py`;
`astra_port/` (the merged sources); `notes/` (Haiku's reading and grep notes: `win32-in-seed.md`, `win32_scan.py`, `astra-sections-10-13.md`,
`old-project-build.md`). Portable scripts: `tools/build_from_seed.sh`, `tools/seed_tool.py`. Candidate seed: `seed/linux/`.

## Addendum: the recipe run on Linux by the Linux tool

`wsl_build_runtime.sh`: the ELF `lmxtool-tool.exe` (built by `build_from_seed.sh` from `seed/linux/`) ran the recipe phase `build-runtime` with the ELF
frontend, `LM_CC=gcc`, on a Linux copy of the probe stage (log `build2/seed-build/wsl-build-runtime-01.out`, products in `/opt/apps/LMX/build2/wsl/lnx-build-01`):

* **rc 0 in 210 s**: 45 module translations, the amalgamated `driver.c` (6,884,521 bytes), `driver.o`, `driver-observe.o`; `l2_eternal_driver: 42 checks, 0 roots`.
  The recipe's gcc line is Astra's: `/usr/bin/gcc -pipe -std=c99 -D_POSIX_C_SOURCE=200809L -D_DEFAULT_SOURCE -pthread -O2 -fstrict-aliasing …`.
* **`driver.o` and `driver-observe.o` are byte-identical** to the objects compiled directly from the Windows-chain `seed/linux/c/driver.c` (same flags).
  The two `driver.c` files have the same size and differ in 5,703 bytes, all of them the `L2S<16 hex>_…` identifiers that the translator derives from the
  stage path (`/opt/apps/LMX/…` against `C:/Nyasha_Planet/LMX/…`), which do not reach the object.

So the kernel of the POSIX target is built natively on Linux by the same recipe, and equals what the Windows chain generated. What was not run on Linux:
`build-self`, `build-frontend-host`, `build-graph` (the other recipe phases), the kernel self-tests (`lw_selftests.sh`) and a full `lw_build.sh`.
