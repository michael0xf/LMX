# battery-s521 item 1 — parser-suite on the s5-21 stage

helper, 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Invocation (the battery-tool direct call, no lock, no build):

```
lmxtool-tool 0 entry 0 -- parser-suite REPO GRAPH \
  REPO/tests/parser/current/expectations.json OUT
```

with REPO = `/home/mtk/bats521/repo` (the corpus replaced from the current
worktree and byte-verified: 858 files, byte-identical), GRAPH = the s5-21
`graph_trans-prod.exe` (`01cf066a…`), TOOL = the s5-21 `lmxtool-tool.exe`
(`b2edc47c…`).

**Observed: `PARSER-SUITE 556 cases, 9 failed`.**

The nine, by name and entry number (`failed-names.txt`) — exactly the known
Linux set:

| # | case | entry |
| --- | --- | --- |
| 1 | tests/parser/current/t236_c04_cast_bare.lmx | 247 |
| 2 | tests/parser/current/t236_i03_sizeof_bare.lmx | 259 |
| 3 | tests/parser/current/t236_i04_const_bare.lmx | 260 |
| 4 | tests/parser/current/prefix_type_pointer_lowering.lmx | 286 |
| 5 | tests/parser/current/prefix_type_pointer_cast.lmx | 289 |
| 6 | tests/parser/current/prefix_type_literal_count_lowering.lmx | 294 |
| 7 | tests/parser/current/resume_escaped_crlf.lmx | 488 |
| 8 | tests/parser/current/resume_escaped_crlf.lmx | 504 |
| 9 | tests/parser/current/resume_escaped_crlf.lmx | 505 |

**VERDICT: agrees** — the nine known refusals, no new one.

Receipts here: `binaries.sha256`, `report.tsv` (556 rows + header),
`failed-names.txt`, `suite-s521tool-s521graph.log`, `suite-s521.err`,
`item1-runs.log`. The per-case suite dir stays in WSL
`/home/mtk/bats521/item1/suite/`.
