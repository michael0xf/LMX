# battery-s517, item 3 — the driver.c compare class of the two phases on THIS stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Pure file compare on the s5-17 stage — no build, no lock.
A = `opus-linux-s5-17-rt01/driver.c`, B = `opus-linux-s5-17-rt02/driver.c`.

## Result — EQUAL

- **`EQUAL`** (`driver.compare.txt`) — the two driver.c texts are
  byte-identical (literally; `cmp -s` clean).
- Bytes (`driver.bytes.txt`): 6 908 735 and 6 908 735.
- sha256 (`driver.sha256`): `dd3e51a755613a977950960d863f8b6125e0ea247fc76b4226d8ebf0bec7ce20`
  for BOTH files — the same text as battery-s515's accepted rt01/rt02
  driver.c pair on stage-linux-s5-15 (same hash there).
