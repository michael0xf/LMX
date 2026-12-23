# The acceptance table on Windows (haiku, 23 December 2026, for opus)

The first whole run of `tools/lmx_dev/acceptance_cases.tsv` on Windows. Each case's C is the one the Linux acceptance of the j156 run produced
(`<acceptance>/<case>/product/lmx.c`); the C is built here by the pinned win32 TinyCC in WSL, and only the small `.exe` runs on Windows. No kernel
build runs on Windows. The run is in this folder's scripts; no binaries are kept here.

## Results (461 rows of the table)

| part | rows | what happened |
|---|---|---|
| refusals (`refused:N`) | 131 | not built, not run; counted apart (12 of them left a product C before the refusal, as on Linux) |
| run (not refusals) | 330 | see below |

Of the 330 rows that run: **314 pass** (313 by the runner, 1 by hand: `graph_copy_bytes`, the two-build case, its first program exit 0 and its
second exit 0, the line `kernel graph copy: the same bytes`), **16 do not** as the table says:

| case | expected | Windows | last line of its output |
|---|---|---|---|
| literal_typed | 0 | exit 20 | (no output) |
| fold | 0 | exit 3 | `failed cases: 6` |
| interpreter_check | 0 | exit 1 | `interpreter check: failed  3` |
| signed_numbers | 0 | exit 14 | (no output) |
| thread_stack | 0 | exit 1 | (no output) |
| service_text | 0 | timeout at 120 s | `ms 18411` (the run goes on past it; see notes) |

Not built for win32 (8 rows; the last line of the compiler output is in `build-failures.tsv`): physical, graph_tool_types, absent_places
(`identifier expected`), float_midpoint and float_printer (`undefined symbol` strtof, strtold), zeroed_object (`pthread.h` not found),
layout_scalar (`invalid array size`), prototype_result (`undefined symbol '__atomic_store_1'`).

Built where the table expects a refusal (`cc:refused`, 2 rows): layout_scalar_wrong (no compiler output), implicit_declaration (a warning:
`implicit declaration of function 'sqrt'`).

Rows 134 are the Linux abort code. On Windows an abort ends with 3 (msvcrt), so the runner reads 134 as 3 (the rule of `Test-Expect`), and
`abort` is 3 too. Two rows name 134 (`array_run_length_short`, `group_run_length`); both end with 3 on Windows and pass by this rule (their last
line: `lmx: the failure interpreter: an Array assignment of a length the receiver does not admit`). The first run judged them FAIL before the rule.

## Files

- `win_table_build.sh` (WSL): builds the cases that are not refusals, four at a time, each with its program text beside the `.exe`.
- `win_table_build_one.sh`: one case (called by the above).
- `win_table_run.ps1` (Windows): runs the built `.exe` files, four at a time, only while the machine has 1536 MiB free, each within 120 s.
  The environment of a run is the Linux acceptance's (`LMX_KERNEL_TEST_ROOT`, `LMX_KERNEL_TEST_MODULES`, `LMX_KERNEL_TEST_CASE`,
  `LMX_KERNEL_TEST_OUT`); the working folder is the root; `path:N` cases are started by name through `PATH` from another folder. The exit comes
  back through a `cmd` wrapper that writes the output to files (`Start-Process` gave an empty `ExitCode` here).
- `graph_copy_second.sh` (WSL): the second build of a two-build case (`two:` rows), after the first program has written its folder `built/`.
- `stack_trial_build.sh` (WSL): builds named cases with the stack switch `-Wl,-stack=8388608`.
- `results.tsv`: the 330 rows of the run, columns case, status, expected, exit, the last line of the output and its stream.
- `build-failures.tsv`: the rows that did not build, with the last line of the compiler output.
- `trial-stack-8mib.tsv`: three cases with the 8 MiB stack (see notes).

## How to run it again

1. The Linux acceptance of the tree gives each case's `product/lmx.c` (the table's cases, the tool of the run).
2. `bash win_table_build.sh <table.tsv> <acceptance folder> <out folder under the WSL scratch, not there yet>`; the environment `ACC` is set by
   the script itself. It writes `out/build.tsv` and one folder per case.
3. The root for the runs is a copy of the **whole** tree of the run (its `lmx-dev/kernel-3`, `tests/`, `html/`, `tools/` and the files the tests
   write into the root). A root with only `lmx-dev/kernel-3` made a false FAIL (`doc_examples` found no `html/`) in the first run.
4. The module list is `ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2` joined by `;`, run in the root.
5. `win_table_run.ps1 -BuildDir <out> -RootDir <root> -ModulesFile <list> -Results <file>` (Windows PowerShell 5.1).
6. A `two:` row: run its first program with the folder `built/` in the case folder as `LMX_KERNEL_TEST_OUT`, then `graph_copy_second.sh`
   on the case folder, then run `second/lmx.exe` from the root.

## Notes

- Machine load: `service_text` takes about 108 s on this machine under a load of 11 (two passes over 1958 sources, about 50-60 ms each; no single
  source takes more than a second). With the 120 s limit it is at the edge; in the first run it was cut at its 18 s progress line, which is not a hang.
- Stack: with the 1 MiB default of the win32 `.exe`, `thread_stack` exits 1 and `interpreter_check` fails on its `sum(1000)` (the stack of the
  interpreter's Thread is at its end). With `-Wl,-stack=8388608` (8 MiB, as Linux gives the first Thread): `thread_stack` exits 0,
  `interpreter_check` loses the `sum(1000)` failure and keeps two (`trial-stack-8mib.tsv`), `service_text` exits 0. The switch is not in the
  table's rows yet; it is the proposal for the `win` row of the recipe.
- `literal_typed` (exit 20): the hexadecimal float `0x1.8p1` is read by msvcrt's `strtod`, which stops at the `x`; the mend is in progress in a
  helper's folder (`dev/k3-work/haiku/hex_float/`, when it is shared).
- Interpreter check failures on Windows (lines of `tests/interpreter_check.lm2` of the run): 151 (`sum(1000)`), 174 (`i :long 9007199254740993`),
  249 (`light`, `another value: 255`).
- Sources of the run are a copy of one tree of the j156 run; main has moved on since. The table is the one of main at that time.
