# The whole table of be50a6b6c on Windows (haiku, 23 December 2026, for opus)

Table: `tools/lmx_dev/acceptance_cases.tsv` at be50a6b6c (427 rows). Products: C of opus's acceptance folder
`/tmp/k3-coder-fast-j163/generations/acceptance/<case>/product` (read only), except refused_rows_b, _f, _g (translated again with the
be50 tree's generation-3 tool). Built here by the pinned win32 TinyCC in WSL (the room script); only the executables run on Windows.
Full per-row data: `be50_windows_results.tsv` in this folder (case, expected, build, exit, status, last line).

## Counts (385 rows run)

| status | rows |
|---|---|
| PASS (exit equal to the table's number) | 366 |
| CC PASS (cc:refused, the C did not build, as expected) | 2 |
| FAIL | 8 |
| TIMEOUT (120 s) | 2 |
| NOT BUILT (win32 build error) | 7 |

Not run in this pass: 40 refusal rows (`refused:N`, counted apart as before), 1 `two:` row, 1 `path:` row (42 rows; 427 - 42 = 385).

## The rows that do not pass

**Known Windows gaps (the same as the earlier Windows table):**
- NOT BUILT: `physical`, `graph_tool_types`, `absent_places` (`identifier expected` in the generated C), `float_midpoint` (`strtof` undefined in TinyCC win32),
  `zeroed_object` (`pthread.h` not found), `layout_scalar` (`invalid array size`), `prototype_result` (`__atomic_store_1` undefined).
- FAIL: `literal_typed` (exit 20), `thread_stack` (exit 1, no output).
- TIMEOUT: `service_text` (its run goes past 120 s).
- FAIL with output: `interpreter_check` (exit 1, `interpreter check: failed  1`; in the earlier Windows table it printed `failed  3`).

**Abort rows (expected 134 in the table, exit 3 here):** `array_run_length_short`, `group_run_length`, `at_limit_declared`. Each prints the same LMX
message as on Linux (`an Array assignment of a length the receiver does not admit`; `the arena of this Thread cannot give a local place its memory`).
134 is the Linux signal number of SIGABRT; the Windows abort code of the msvcrt runtime is 3. Not a difference of the product; the table
just has no name for the Windows abort. Reported as FAIL by number, not changed silently.

**New in this pass, not analysed:**
- `kernel_lines`: exit 1, no output on Windows.
- `float_printer`: builds now (it did not in the earlier table) and runs past 120 s.
- `sljit_int`: exit 102 (the program's own check). Built by hand with `-I third_party/sljit/sljit_src` (as the Linux acceptance does).

## Method notes

- The first pass ran without `LMX_KERNEL_TEST_ROOT`: 23 rows failed for that reason only. Re-run with root `be50-root` (the folders `lmx-dev`, `html`,
  `tools` and the top-level `tests` of be50a6b6c). The merged table takes the last result of each row.
- `decimal_add`, `decimal_input`, `decimal_local`, `decimal_result`: not built at first (the decNumber include was missing). Built with
  `-I third_party/lmx_c99_compact/vendor/decnumber`; the product's `lmx.c` already holds `decContext.c` and `decQuad.c` (a second copy gives
  `defined twice`). All four PASS.
- `catch_break`, `catch_break_control`: built by hand with the sljit include path; both PASS.
- The table's numbers are compared as they are: the three 134 rows are not mapped to 3 (see above).
- Scripts: `win-table/build_be50_win.sh` (build), `win-table/win_run_be50.ps1` (run: one row at a time, the last line of the output kept, a 1536 MiB free-memory gate, a 120 s limit),
  `win-table/three_translate.sh`, `win-table/decimal_win.sh`. Logs and executables are in the scratch folder, not in the repository.
