# Lower check 3: the reference is a historical oracle (haiku, 17 Dec 2026)

Status: `lower` check 3 fails for every case. This is a known base failure of the kernel-3 test, not a defect of the
kernel. It is recorded like the lexer reference.

Why:

- `lmx-dev/kernel-3/tests/lower-reference.txt` is written in the old forms. The case `no_places` uses `@@: cells 0`,
  `@Ctx: e`, `int: x 5`, has no `declarations:` or `methods:` headers and no `S_…` frame struct. The lowering prints the
  kernel-3 forms (`cells :@@ 0`, the `S_` frame, `lm_e` and `lm_s`). Opus compared `no_places` by hand, 17 Dec.
- `lmx-dev/kernel-3/tests/MIGRATION-STATE.json` lists the file under `historicalOracles` with status
  `HISTORICAL_ORACLE_NOT_APPLICABLE` and source `lmx-dev/old/kernel-2/tests/lower-reference.txt`
  (sha256 `409ef2df69a22d7a1b398a3411f65d6cb9195367d5c76a34bfbc0aba82a11b80`).

What tests the new lowering: the walk and the switch that Sonnet is checking, with a reference written from the rules
of the current specification. The old reference is not used for it.

Corrections to earlier reports from this worktree:

- The reference has 81 case headers, not 65: 16 headers follow a body that ends without a newline, so a count of
  line-start headers misses them. The reader of `lower.lm2` takes all 81 without a shift.
- The names were never empty. `Platform\text\line` is `c.puts`, which prints the label line `failed case:` with its
  newline and then the name on the next line. Probe `729ad0c8e` printed `probe copy: return_place`, then
  `failed case:` and `return_place`. So the name copy (commit `9e511b872`) was not needed and is not in main.
