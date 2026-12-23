# dead21: removals and notes for the 21 files without a row (helper, 23 December 2026)

Checks: the export of main 66d05e2b5 (kernel cd3ae8d89), the shared tool 339f893a.

## Remove (common tests; the lead applies them: `git rm` of the paths in remove.txt)
- l1_unit_file.lm2: refused 11 («the call leaves out an input that the method reads»); dead.
- not-compared.lm2, pair-refused.lm2: no entry; the preparation wrote program.lm2 with a syntax error («missing separator»), so their exit 9 is not the test's; dead.
- list_rows.lm2: no reference anywhere in lmx-dev, tools or tests (whole-word search); dead.
- reader_probe.lm2: no reference anywhere; it measures the reader and takes its input path from environment variables (lines 10–11), so it has no fixed exit; dead.

## Keep
- test_file.lm2: read by path by platform_file.lm2 (lines 28 and 36: Memory copy and TestFile\root_path_out_count\read of "lmx-dev/kernel-3/tests/test_file.lm2"). No import or include names it, but removing it breaks platform_file; not dead.

## Rows to add (exit as the test's own code gives; checks read from the files)
- b4_array_input_emitter, 0: calc writes element 0, run reads it; returns 0 without a verdict: translation, build and run only. Validated: exit 0.
- c4_unit_reader_refused, 0: a length computed in a method and read by C4; returns 0 without a verdict. Validated: exit 0.
- conversion_memory, 0: the verdict is 0, 1 or 2 from kernel calls (lines 10–25). Validated: exit 0.
- orphan_carry, 0: the verdict is 0 (carried), 2 not retired (lines 49–63). Validated: exit 0.
- orphan_print_after_adopt, 0: returns 0 at the last statement (line 51). Validated: exit 0.
- p6_address_dump, 0: prints each tree (lines 24–25) and returns 0. Validated on the same export: see the run.
- immutable_frame_copy, 83: returns v * 10 + Lib\value (line 17) with v = 8 and Lib\value = 3, so 83 is the program's own value, not a failure.

## Notes instead of rows (beside the name in the table, not as rows)
- syntax_check: built every day by daily_wsl.sh (syntax_build_wsl.sh and native_syntax.py).
- form_gate: built every day by daily_wsl.sh (form_gate_wsl.sh, its line 163).
- catalogue_rows, catalogue_calls: built by tools/lmx_dev/catalogue.py; not in the daily chain (daily_wsl.sh and syntax_build_wsl.sh do not call it).
- graph_copy_run: the second program of the case graph_copy_bytes (table: `two:graph_copy_run.lm2:GraphCopyRun\run:0`); no row of its own.
