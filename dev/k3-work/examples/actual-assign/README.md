# Assignment within an actual expression (opus, 26 December; found by cloud-fable-3)

LMX_semantics 6.1.3: inside a larger expression `v := e` writes to `v` of the receiving call, and its value contributes to the expression without taking a position of its own. Before, `F\sum(1 + (v := 2) + 3)` wrote the caller's `v` and left the input of the call as it was (69 and v = 2, not 62 and 5).

`apply.py KERNELFOLDER` over b194e2387 (`walk.lm2`, `layout.lm2`): the translator takes `e` out into a local before the statement, gives the same local to the input `v`, and types the node by `e`; where `v` is no input of the callee, it stays an assignment of the caller. Refused by words: one input given twice; a place C decides whether to compute (`&&`, `||`, `choose`). The interpreter already refuses `:=` inside a larger expression («an operation of this sign is not interpreted yet»), and reads `c && (v := 2)` right where nothing is computed; its own half is a later share.

Over 223: generations 2 and 3 equal; the seven probes right; 57 of 58 call rows, the one `sljit_calls`, which the clean tool fails the same way on this Mac (a C compile of the vendor sljit). Rows: `ACCEPTANCE-ROWS.tsv`.
