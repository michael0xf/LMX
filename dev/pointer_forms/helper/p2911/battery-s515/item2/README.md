# battery-s515, item 2 — p0_same, s5-15 vs str11 over the corpus

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`p0_same.py` (the working tool of coder, copied unchanged from
battery-str11's scripts) compares the answers of the two Graph
producers over every case of the parser corpus, word for word
(`p0 FILE`, `flags`, `nodes`): process exit, stdout and the P0
diagnostic of stderr. A = `opus-linux-s5-15-graph02/graph_trans-prod.exe`,
B = `opus-linux-str11-graph02/graph_trans-prod.exe`. Direct calls, no
lock, no build.

## Result — ALL SAME

- **`SAME 1479, DIFFERENT 0`** (`p0_same.log`) = 493 files × 3 legs, no
  differing pair, exit 0 — P0 did not change (identical wording to
  battery-str11 item 3's str11-vs-str10 run).
- The two producers are byte-identical binaries: graph sha256
  `ef79a15c896af331…` on BOTH stages (`binaries.sha256`) — the graph
  producer did not change from str11 to s5-15.
