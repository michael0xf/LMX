# The whole table of be50a6b6c on Windows (haiku, 23 December 2026, for opus)

Table: `tools/lmx_dev/acceptance_cases.tsv` at be50a6b6c (427 rows). Products: C of opus's acceptance folder (read only; the folder is
gone now), except refused_rows_b, _f, _g (translated again with the be50 tree's generation-3 tool), and the seven not-built rows
(translated again with the same tool, to read their lines). Built by the pinned win32 TinyCC in WSL; the executables run on Windows.
Per-row data: `be50_windows_results.tsv` in this folder.

## Counts (385 rows run)

| status | rows |
|---|---|
| PASS (the table's number; the three 134 rows as abort, by the table's rule) | 370 |
| CC PASS (cc:refused, the C did not build, as expected) | 2 |
| FAIL | 4 |
| TIMEOUT (over 120 s) | 2 |
| NOT BUILT (a Windows build error the kernel's C or the test's names cause) | 3 |
| NOT FOR WINDOWS (the row's own mark `only: default mac`) | 4 |

Not run in this pass: 40 refusal rows (`refused:N`, counted apart as before), 1 `two:` row, 1 `path:` row.

## Not passing

**NOT BUILT (3): the C name `near`.** `physical` (lmx.c:66203), `graph_tool_types` (lmx.c:65420), `absent_places` (lmx.c:65289) fail with
`identifier expected`: win32's `rt/include/winapi/windef.h:67` defines `near` as an empty macro. helper is spelling the C names and checks them
(helper found 104 words of this kind in the TinyCC headers; `near`, `far`, `max`, `stderr`, `stdout`, `memcpy`, `errno`, `setjmp`, `snprintf` occur
bare in our C).

**NOT FOR WINDOWS (4), by the rows' own mark `only: default mac;`:** `float_midpoint` (`strtof` is the oracle of the Linux library; msvcrt has no
`strtof`/`strtold`; mac-numbers), `zeroed_object` (the test zeroes C's own types, one of them `pthread_mutex_t`; opus kept the pthread type),
`layout_scalar` (`sizeof(off_t) == sizeof(long long)` fails on win32, where `off_t` is `long`; mac), `prototype_result` (`__atomic_*` are TinyCC
runtime functions of Linux and mac; mac).

**FAIL (4):**
- `literal_typed` (exit 20) and `thread_stack` (exit 1, no output): known Windows reds, as in the earlier Windows table.
- `interpreter_check`: exit 1, `interpreter check: failed  1` (the earlier Windows table printed `failed  3`).
- `sljit_int`: exit 102 on the be50 kernel: the check of group `big` (tests/sljit_int.lm2, line 1522). The L1 text is the same on Windows and
  Linux; on be50 (kernel 2a) the literal accumulated in `long`, 4 bytes on Windows, so 2147483648 overflowed and passed the range check. sonnet
  fixed it on main (2b accumulates in `longlong`); verified on the current main below.

**TIMEOUT (2):**
- `service_text`: over 120 s (known).
- `float_printer`: see the next section.

## float_printer (oracle and printer, not finished)

- Stall: in a diagnostic copy (`dev/k3-work/haiku/float_printer_diag/`, one line per loop step) the first loop stood at step `one 50 wrong 98`
  and did not finish for over 5 minutes (the process was stopped by its owner's pid). Linux runs all 1300 steps in 1.6 s with `wrong 0`.
- Decimal lines (`%Lg`): all 48 differ from the kernel's text only by a leading zero of a three-digit exponent (`e+036` against `e+36`), as
  C99 7.19.6.1 allows two digits at least. Opus's rule: the test brings the library's text to the C99 form before the comparison.
- Hex lines (`%La`): 98 pairs; 48 have the same value (only the normalization differs: `0xd.e15b` against `0x1.bc2b60`), and **50 have a
  different value** (for example `0xc.84bafdef0ad8p+916` reads as 6.934698245112694e+276, the library's text as 6.934698313336676e+276). That is
  a printer fault on the double path on Windows (ldouble is double there), not an oracle fault; to be checked by opus.

## Corrections to the earlier version of this report

- The three rows with expected 134 are PASS by the table's rule (abort: Linux 134 = SIGABRT, Windows abort code 3, the same LMX messages).
- `kernel_lines` is PASS (exit 0): the first pass lacked `LMX_KERNEL_TEST_MODULES`.
- `float_midpoint`, `zeroed_object`, `layout_scalar`, `prototype_result` are NOT FOR WINDOWS by their marks (not NOT BUILT).

## Method notes

- The first pass ran without `LMX_KERNEL_TEST_ROOT`: 23 rows failed for that reason only; re-run with the root `be50-root`.
- `decimal_add`, `decimal_input`, `decimal_local`, `decimal_result`: built with `-I third_party/lmx_c99_compact/vendor/decnumber`; the product's
  `lmx.c` already holds `decContext.c` and `decQuad.c`. All four PASS.
- `catch_break`, `catch_break_control`: built by hand with the sljit include path; both PASS.
- Scripts: `build_be50_win.sh`, `win_run_be50.ps1` (one row at a time, the last line of the output kept, a 1536 MiB free-memory gate, a
  120 s limit), `three_translate.sh`, `decimal_win.sh`, `not_built_translate.sh`.
