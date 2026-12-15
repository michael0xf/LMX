# battery-str11, item 5 — the nine `entry_puts_triple_*`

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

One `lmxtool graph-check` per fixture (interp + native + forced in one call;
the EXPECTED path deliberately nonexistent — records only from runs, the
battery-str09 item 4 method), sources
`dev/l2src_sandbox/tests/<Name>.lm2`, logs under `logs/<Name>/`
(graph-check.out/err, interp.log, `interp.after.txt`, native/ and forced/
emit+L1+CC+LD+run logs, p.lm1, p.c), `<mode>.value-lines.{lm1,c}.txt` per
route, batch log `item5-runs.log`. The fence4 fixture is the NEW family
form (coder, 5 Dec: `sendMessage` exit + plain `return`, no `return: 0`).

## Result (AS-IS)

- ALL NINE build and run on the interp route (`graph: run answered 3`,
  the route door; interp tail `exit 3, expected 0 / 1 failed of 42`).
- ALL NINE emit their single-line atoms on BOTH image routes, and every
  image run stops at the R0 door (exit 1) — the known route property. No
  image prints a value in this battery.
- **FLAGGED — fence4 EMITS ON THE NATIVE MACHINE ROUTE FOR THE FIRST TIME
  in these batteries**: `entry_puts_triple_fence4`'s native emit-check is
  **exit 0** with the word row `l2_gv4: lmx_graph_word(l2_g,
  "\"\"\"\"hello\"\"\"\"", 13U)` — on str10 the same route REFUSED the emit
  (`emit answered 5`, record exit 1; the fixture's old `return: 0` shape).
  The NEW family form (sendMessage + plain return) removed the refusal; the
  forced route emitted 13U on both stages. The images still stop R0 (no
  print on any route).
- The emitted word rows (`native/p.lm1`, identical rows on forced; all
  byte-identical to str10's item 7 table):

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
| entry_puts_triple_fence4 | `l2_gv4: lmx_graph_word(l2_g, "\"\"\"\"hello\"\"\"\"", 13U)` — NEW on native | 13U |

No harness rows are pinned here — the Windows harness pass records those.
