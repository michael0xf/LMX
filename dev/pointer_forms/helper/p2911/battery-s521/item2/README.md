# battery-s521 item 2 — p0_same, s5-21 vs s5-17

helper, 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

The coder's working comparator (`p0_same.py`, copied byte for byte from
`bats517/scripts/`) over the whole parser corpus: for every case of
`expectations.json` the plain `p0 FILE` and the `flags` and `nodes` legs of
both producers must agree word for word (process exit, stdout, the P0
diagnostic of stderr; a producer that did not start is retried once and a
second failure stops the comparison).

```
python3 -I p0_same.py GRAPH_21 GRAPH_17 \
  REPO/tests/parser/current REPO/tests/parser/current/expectations.json
```

**Observed: `SAME 1479, DIFFERENT 0`** — ALL SAME (493 files × 3 legs).

The two producers are different binaries — s5-21 `01cf066a607b6fe2…`, s5-17
`ef79a15c896af331…` (`binaries.sha256` here) — and P0 did not move:
**VERDICT: agrees** (the task's expectation `SAME 1479 / DIFFERENT 0`).

Receipts here: `binaries.sha256`, `p0_same.log`, `item2-runs.log`. Note: the
`binaries.sha256` of the first launch was empty (a quoting defect of the
sync line, fixed 16:31); the hash file was regenerated from the same two
binaries without re-running the comparison.
