# battery-str11, item 1 — D-108: the byte 0 in the graph print

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Probes: `strings2-cases/str2_zero_byte.lmx`, `str2_zero_byte_length.lmx`.
Route: `graph_trans-prod 0 entry 0 -- run SRC 1` on the str11 graph
(`opus-linux-str11-graph02/graph_trans-prod.exe`,
sha256 `ef79a15c896af331…`, see `graph.sha256`), direct call, no lock, no
build. Receipts per probe: `interp.log` (the GRAPH-BEFORE/GRAPH-AFTER dump),
`interp.err` (the route answer), `after.txt` (the GRAPH-AFTER section),
`after.hex.txt` (the python3 repr+hex dump of every line of the section —
the task's receipt), `inputs.sha256`.
The str10 baseline (`str10-baseline/`) is regenerated from the str10 receipts
(`/home/mtk/bat10/item5/runs/*_interp.log`) with the same hexdump script.

## Result (AS-IS) — the print carries the WHOLE word, byte 0 inside

- `str2_zero_byte` GRAPH-AFTER, line 2 verbatim: `c.puts: """a<0>b"""`
  (`after.hex.txt` line 2: repr `b'c.puts: """a\x00b"""'`, hex
  `63 2e 70 75 74 73 3a 20 22 22 22 61 00 62 22 22 22` — the `00` sits
  between `a` (61) and `b` (62), and the print CONTINUES PAST it: the
  closing `"""` (22 22 22) follows, then the next line `c.puts: "|after"`).
  On str10 the same line was `c.puts: """a` — truncated at the NUL
  (baseline hexdump: the line ends after `61`; nothing of `b"""` is
  printed). **The D-108 print-side truncation is GONE on str11**: the byte
  0 is value data and the dump does not cut at it — the К16 expectation is
  observed.
- `str2_zero_byte_length` GRAPH-AFTER, line 2: `int: n (length """a<0>b""")`
  (repr `b'int: n (length """a\x00b""")'`, hex `…22 22 22 61 00 62 22 22 22
  29…`) — the whole atom inside the length call, byte 0 inside. Same delta
  against str10 (`int: n (length """a)`).
- Route door unchanged: both runs end `graph: run answered 3`
  (`interp.err`), interp exit 1, the same route-door answer the plain
  control gives. The graph value print itself is the item here; the exit
  answer is the route property, identical to str10.
