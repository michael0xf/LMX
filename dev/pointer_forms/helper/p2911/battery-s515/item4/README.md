# battery-s515, item 4 — D-108, the byte 0 in the graph print (interp route)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`graph_trans-prod 0 entry 0 -- run SRC 1` on the s5-15 graph, probes
`strings2-cases/str2_zero_byte.lmx` and `str2_zero_byte_length.lmx`
(direct calls, no lock, no build). Hex dumps in the battery-str11 item 1
format (`after.hex.txt` per probe).

## Result (AS-IS) — the byte 0 is VALUE DATA in the graph print

- str2_zero_byte: the GRAPH-AFTER line is **`c.puts: """a<00>b"""`** —
  repr `b'c.puts: """a\x00b"""'`, hex `… 61 00 62 …` — the whole word
  with byte 0 inside, and the print CONTINUING past it
  (`c.puts: "|after"` follows). Full dump in
  `str2_zero_byte/after.hex.txt`.
- str2_zero_byte_length: the GRAPH-AFTER line is
  **`int: n (length """a<00>b""")`** with the same `61 00 62` inside
  (`str2_zero_byte_length/after.hex.txt`).
- The route door answers **`graph: run answered 3`** on both probes —
  the unchanged route property.
- Byte-identical to battery-str11 item 1: `after.txt`, `after.hex.txt`,
  `interp.err`, `interp.log` all `cmp`-EQUAL to
  `battery-str11/item1/<probe>/` for both probes. D-108 stays closed on
  this stage.
