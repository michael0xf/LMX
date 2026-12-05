# battery-str10, item 7 — the nine `entry_puts_triple_*`

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

One `lmxtool graph-check` per fixture (interp + native + forced in one call;
the EXPECTED path deliberately nonexistent — records only from runs, the
battery-str09 item 6 method), sources
`dev/l2src_sandbox/tests/<Name>.lm2`, logs under `logs/<Name>/`
(graph-check.out/err, interp.log, native/ and forced/ emit+L1+CC+LD+run
logs, p.lm1, p.c). Batch log `item7-runs.log`. The s5-14 half of the fence4
emit-5 pair is NOT redone — it is receipted at
`battery-str09/item6/logs/entry_puts_triple_fence4/s514/`.

## Result (AS-IS) — identical to str09

- ALL NINE build on the interp route (`run answered 3` — built and ran to
  the route's door answer, the same answer the plain control gives).
- ALL NINE emit their single-line values on the native route EXCEPT
  `entry_puts_triple_fence4`: native `graph: emit answered 5` — the
  fixture's `return: 0` shape (battery-str09 item 5 finding (e), identical
  on s5-14); its FORCED route emits and the image stops R0 at run.
- Native and forced images stop at the R0 door (exit 1) for all nine —
  the known route property.
- The emitted word rows (`native/p.lm1`), byte-identical to str09's item 6:

| fixture | atom row (verbatim, escaped as emitted) | decl |
| --- | --- | --- |
| entry_puts_triple | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"a\"\"\"\"b\"\"\"", 12U)` | 12U |
| entry_puts_triple_lead | `l2_gv4: lmx_graph_word(l2_g, "'''\"x'''", 8U)` | 8U |
| entry_puts_triple_lead_sq | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"'x\"\"\"", 8U)` | 8U |
| entry_puts_triple_seven | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"\"\"\"\"x\"\"\"\"\"\"\"", 15U)` | 15U |
| entry_puts_triple_seven_sq | `l2_gv4: lmx_graph_word(l2_g, "'''''''x'''''''", 15U)` | 15U |
| entry_puts_triple_single | `l2_gv4: lmx_graph_word(l2_g, "'''a''''b'''", 12U)` | 12U |
| entry_puts_triple_runs | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"a\"b\"\"c\"\"\"\"d\"\"\"", 17U)` | 17U |
| entry_puts_triple_long | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"x…x\"\"\""` (100 x) | 106U |
| entry_puts_triple_fence4 | (native none — emit answered 5) forced `l2_gv4: lmx_graph_word(l2_g, "\"\"\"\"hello\"\"\"\"", 13U)` | 13U |

No harness rows are pinned here — the Windows harness pass records those;
this battery supplies the observed values, as in str09.
