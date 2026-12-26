# Table B of the throws tests: check of 26 December 2026 (mac-haiku)

Source: texts' `dev/k3-work/texts/forms/4-THROWS-VALUES-TESTS.md`, section B. Programs: `kernel-3/tests/` of this folder (`throws_in_sum`, `throws_in_argument`, `throws_in_two`, `throws_in_condition`, their four controls, and `refused_throws_while`). Origin main at the check: 09a052667c.

Commands (from the repository root; logs in `build/mac-haiku/tableB/`):
    python3 -B tools/lmx_dev/entry.py check FILE --phase syntax
    python3 -B tools/lmx_dev/entry.py check FILE --phase static --closure kernel-tool --entry 'X\run'
    python3 -B tools/lmx_dev/entry.py check FILE --phase translate --closure kernel-tool --entry 'X\run'

Results:
- syntax: 9 of 9 passed.
- static: the four positives and their four controls passed; `refused_throws_while` is notTranslated with exit 15 (diagnostic: `throws expression (a call that can fail in the condition of a loop) while`, place `in ThrowsWhile\run`).
- translate: the same eight passed (achievedPhase `kernel tool C translation`; the phase does not run the program); `refused_throws_while` notTranslated, exit 15.
- values: the translator's `output.c` of each accepted program was compiled with clang (`block-l2/cc_o1.sh`) and run with its `output.lmx` beside the binary. All eight exit 0 (`run` returns 0 when every check holds).
- negative check: the `throws_in_sum` binary without its text beside it exits 70 (`the program does not start`), so exit 0 is a real pass.

Rows: `ACCEPTANCE-ROWS-throws-values.tsv` already has the nine rows (eight with expected 0; `refused_throws_while` with `refused:15`). Nothing changed there in this check.

Reading of the spec: its "Done looks like" says today's tool refuses each program at the form it is about. The four section B positives are accepted by today's translator and run with the expected values; only `refused_throws_while` is refused. If texts meant the positives must be refused until their form is written, the rows and the translator would need a second look.

Interpreted rows: none for table B yet. `INTERPRETER-ROWS-throws-values.txt` holds the seven table A rows only.
