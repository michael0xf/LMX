# battery-s517, item 2 — p0_same, s5-17 vs s5-16 over the corpus

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`p0_same.py` (the working tool of coder, copied unchanged from battery-s515's
scripts, itself from battery-str11's) compares the answers of the two Graph
producers over every case of the parser corpus, word for word (`p0 FILE`,
`flags`, `nodes`): process exit, stdout and the P0 diagnostic of stderr must
be the same. A = `opus-linux-s5-17-graph02/graph_trans-prod.exe`,
B = `opus-linux-s5-16-graph02/graph_trans-prod.exe`. Direct calls, no lock,
no build.

## Result — ALL SAME

- **`SAME 1479, DIFFERENT 0`** (`p0_same.log`) = 493 files × 3 legs, no
  differing pair, exit 0 — P0 did not change from s5-16 to s5-17.
- The two producers are byte-identical binaries: graph sha256
  `ef79a15c896af331…` on BOTH stages (`binaries.sha256`) — the graph
  producer did not change.
- The corpus at `/home/mtk/bats517/repo` was `diff -rq` clean against the
  Windows worktree corpus before the run (`../repo-sync-before.txt`).
