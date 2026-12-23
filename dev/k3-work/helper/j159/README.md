# j159: the change of the acceptance table (helper, 23 December 2026)

Tree: main ff6642667 (kernel cd3ae8d89). Shared tool: /home/mtk/k3-tool/lmx, sha256 339f893a…, built from the same kernel.

## What is here

1. `apply_j159.py`: applies the change to the table `tools/lmx_dev/acceptance_cases.tsv`. Dry run on the table of the current main: 485 → 392 rows.
   - removes the 100 names in `names_to_remove.txt`: refused rows that sys.translate answers as the tool does, number and words both;
   - replaces the 15 rows of the coder's names with the coder's versions (`coder_rows.tsv`; the test files on main are identical to the coder's);
   - appends the 7 rows in `rows_to_add.tsv`: refused_rows_a..g, expected exit 0.
2. `tests/refused_rows_a..g.lm2`: the seven programs, to be copied into `lmx-dev/kernel-3/tests/`. The sources of the 100 rows stay in tests/ where they are; the programs embed their text when generated.

## Checks (export of main ff6642667, shared tool 339f893a)

- refused_rows_a..g: translate, build and run exit 0 (7 of 7).
- refused_rows_neg (negative check: one expected number moved in the row pointer_other): run exits 1, and the program prints `the first row that differs: pointer_other`.
- the coder's 15 rows: 15 of 15 match (exit 0).

## Not in this share

- the 21 refused rows that do not agree with the tool: they stay as rows of the tool, with the tool's own exits;
- array_list_self, nested_whole (coder): need the tool of 43ddb5d84; on kernel 1f423c27c the first gives `square [` (15), the second a C build error;
- group_fill, nested_count (coder, 43ddb5d84);
- the three arrays_growth rows and registry_mixed: wait for sonnet's changes (cd5c92944, 6b746ef19) to reach lmx-dev; registry_mixed keeps 15;
- macro_words (win_macros/): green on Linux; on Windows it is red until the reserved words are extended;
- the 21 files without a row: Opus's decisions are pending;
- list_rows and test_file: nobody names them; dead.

## How to apply

    python apply_j159.py tools/lmx_dev/acceptance_cases.tsv new_acceptance.tsv
    cp new_acceptance.tsv tools/lmx_dev/acceptance_cases.tsv
    cp tests/refused_rows_*.lm2 lmx-dev/kernel-3/tests/
