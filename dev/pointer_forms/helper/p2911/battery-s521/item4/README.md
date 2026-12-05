# battery-s521 item 4 — the frame_read leaf control on the s5-21 stage

helper, 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

The control's own runner (`dev/leaf_writer/sonnet/controls/run_leaf.py`)
goes through the Windows lmx-dev sandbox slot; this battery runs the SAME
interp route by direct calls on WSL (no slot, no lock, no build):

```
graph_trans-prod 0 entry 0 -- run PROGRAM.lm2
```

with the result extraction and comparison copied from `run_leaf.py` (build
answered > run answered > driver exit; a row `exit N` is met by that result
word for word). The set is `dev/leaf_writer/sonnet/controls/frame_read/` as
the package of 5 Dec wrote it (EXPECTED.tsv `ad467694…`), copied and
byte-verified (`set-verify.txt`: byte-identical copy, 107 programs). Graph
tool `01cf066a…`.

**Observed: 35 of 107 as expected, 72 differ** (`RESULTS.md`,
`summary.tsv`).

Per row class:

| rows | expected | observed | verdict |
| --- | --- | --- | --- |
| 35 × `*_ready_frame` (all receivers) | `exit 42` | `exit 42` (driver exit 42) | **agree** |
| 36 × `*_novalue_frame` (the 35 leaf receivers + `FILE`) + 36 × `*_novalue_admitted_frame` = 72 | `exit 42` (the declaration admits absence; a later value consumer checks it, `#uninit-zero-payload`; Fable 7.6 admission) | **`run 4`** — the run answers 4 (a refusal; driver exit 4), before any `send:` of 42 | **differ** |

The pattern is exact: every row whose program READS a valueless leaf
(`char: v S\x` over `@: S (char: x)`) refuses with answer 4 on this stage;
the `_ready_frame` rows (the leaf restored with a value) exit 42 as
expected. The package changed EXPECTED.tsv for exactly these rows — from
the old `refusal` («uninit:T does not pass required») to the new `exit 42`
(«the declaration admits absence; a later value consumer checks it») — and
the s5-21 stage still refuses, with the answer 4, not the package's
admission. A representative row: `char_novalue_frame` — expectation `exit
42`, observed `run 4`, DIFFERS.

Receipts here: `graph.sha256`, `set-verify.txt`, `RESULTS.md` (the whole
107-row table), `summary.tsv`, `item4-runs.log`. The per-program logs stay
in WSL `/home/mtk/bats521/item4/logs/`.
