# battery-str09, item 6 — the nine `entry_puts_triple_*` (harness rows)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

pwsh is NOT available on WSL (`which pwsh powershell` — nothing), so the
harness rows were NOT run by the harness. The direct-tool equivalents are
recorded: one `graph-check` per fixture (interp + native + forced), sources
`dev/l2src_sandbox/tests/<Name>.lm2`, logs under `logs/<Name>/`
(graph-check.out, interp.log, native/forced emit+L1+run logs, p.lm1).
The harness rows need the Windows harness pass; this battery supplies the
observed values, not the pins.

Observed on str09 (AS-IS):

- ALL NINE build (`run answered 3` on the interp route — built and ran to the
  route's root/door answer, identical for the plain entry_puts_hello control)
  and all nine EMIT their single-line values (p.lm1 + p.c + p-prod.exe).
- The emitted word rows carry the whole atoms as written: lead `'''"x'''` 8U,
  lead_sq `"""'x"""` 8U, seven/seven_sq 15U each (7+1+7), triple
  `"""a""""b"""` 12U, single `'''a''''b'''` 12U, runs 17U, long 106U.
- entry_puts_triple_fence4 (D-96): native `graph: emit answered 5` on str09
  AND on s5-14 (`logs/entry_puts_triple_fence4/s514/`) — the fixture's
  `return: 0` shape refuses the native emit (see item 5 route-controls);
  forced emits and stops R0 at run.

## The NEW harness rows for the four rewritten fixtures

The working tree's rows (tools/l2_harness.ps1 :2961-2967) are stale for the
rewritten sources; the fixtures now decode (per the one series rule; the run
print is the Windows harness pass) to:

| fixture | old Says (stale) | NEW Says |
| --- | --- | --- |
| entry_puts_triple_lead.lm2 | '"hello | '"x |
| entry_puts_triple_lead_sq.lm2 | "'hello | "'x |
| entry_puts_triple_seven.lm2 | '"""x | 'x |
| entry_puts_triple_seven_sq.lm2 | "'''x | 'x |

(Expect = 'eternal-runs'; Exit = 0; Entry = 7; Args = @('0') unchanged — to be
pinned only after the Windows harness pass records their real behavior.)
