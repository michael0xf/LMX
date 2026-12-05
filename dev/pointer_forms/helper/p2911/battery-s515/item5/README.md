# battery-s515, item 5 — the driver.c compare class of the two phases on THIS stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

The one number of the item: the compare class of
`stage-linux-s5-15/opus-linux-s5-15-rt01/driver.c` against
`…-rt02/driver.c` (pure `cmp`, no build, no lock).

## Result — EQUAL

- **EQUAL** (`driver.compare.txt`): the two runtime phases of the s5-15
  stage carry byte-identical driver.c texts — both phases translated by
  the line-generation frontend, as the task expected.
- Bytes: **6 908 735** each (`driver.bytes.txt`).
- sha256, both files: **`dd3e51a755613a977950960d863f8b6125e0ea247fc76b4226d8ebf0bec7ce20`**
  (`driver.sha256`).

## Corroboration (AS-IS observations, same session)

- The s5-15 driver.c text equals **str11's rt02** driver.c (same sha256
  `dd3e51a7…`; str11's rt01 text was `6824654f…` — the phase difference
  that D-109 closed on). On s5-15 BOTH phases hold the accepted rt02 text.
- The compiled runtime object is identical on both stages and both
  phases: driver.o sha256 `cd5e38e40805288c…` ×4 (s5-15 rt01/rt02,
  str11 rt01/rt02); the stage selftests marker carries the same `rt
  cd5e38e4`.
