# The daily script with its mends (helper, 24 December 2026)

`daily_wsl.sh` in this folder is the daily cycle (`tools/lmx_dev/daily_wsl.sh` of main at 6979d03bc, which is dc29fac81's script)
with these changes. Nothing here is published to `tools/`; the lead decides.

1. Trees: the cycle copies `lmx-dev/kernel-3 lmx-dev/libraries tools tests third_party`. Until 24 December it copied neither
   `lmx-dev/libraries` nor `third_party`: 23 cases wrote no result line and 13 failed for a missing file or header.
2. Every case of the table (or of the named list) without a result line is named as red, with the preparation messages of
   acceptance.log.
3. `ONLY_CASES` (names of the table) and `PIN_COMMIT` (a commit already in the clone; no pull): the second run builds that
   commit's generations with the cycle's own tool, runs only the named cases, makes nothing ready, and appends its page to the
   day's page. The three acceptance checks (reader, random parser, examples) are not run in that mode.
4. Layout (the layer's mend, `daily-fp/`, applied as a patch on top of 1–3): product 1 is written by the flat tree's tool, product 2
   by product 1's binary, product 3 by product 2's binary; the red/green test is a whole-file `cmp` of product 2 against product 3
   (C and text); product 1 against product 2 is a note that names the changed line (it differs on line 2, the text mark only).
   Harness run: product 3 is byte-identical to product 2 (C and text).

## What is not in this script

- The form gate's source. The gate program is `lmx-dev/kernel-3/tests/form_gate.lm2` of the commit; the mended gate is in
  `daily-gate/kernel-3/tests/form_gate.lm2` (the bare kernel paths of the old gate became dotted: `Platform.name\environment`,
  158 code lines, no rule changed). Promoting it to `lmx-dev/kernel-3/tests/form_gate.lm2` (and its copy in `src/tests/`) is the
  lead's step.
- The gate's verdict after the mend: exit 1, with 38 findings of row 6 in 6 kernel files and 3 test files (`to be judged`). It is
  red by findings, not by a rule; a judgement entry or a code change is the lead's decision. The old gate reproduces exit 2 on the
  same tree, with the same translator log as the daily.

## Flags for the lead

- The flat-tree check in section 3 (the lines that compute `lines=`, `flat=`, `laid=`) still masks line 2 and the numbers, and sorts
  the lines. It runs only after the fixed point. "Nothing is masked" was asked; the check may be unmasked or removed.
- The layout's green path was checked by a harness and by a simulation with stand-in tools, not by a whole daily cycle. A whole
  cycle over join194 with a new seed is the test of this script.
