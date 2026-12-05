# battery-str07, item 7 — the nine `entry_puts_triple_*` dyn-tests through graph-check

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Run

- Tool: **lmxtool**, not the graph producer — the `graph-check` method lives in `lmxtool_methods.lm1`
  (`/opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-tool01/lmxtool-tool.exe`). The graph producer
  (`opus-linux-str07-graph02/graph_trans-prod.exe`) answers `usage:` to `graph-check` (recorded from the first
  attempt). Invocation exactly in the `rows_set.py` :150–170 shape, cwd = the stage:
  `lmxtool 0 entry 0 -- graph-check REPO STAGE BASE FRONTEND RUNTIME-DIR GRAPH-EXE OUT SOURCE EXPECTED 0 1 0`
  with REPO=`/opt/apps/LMX`, STAGE=`/opt/apps/LMX/build2/opus-lw/stage-linux-str07`,
  BASE=`/opt/apps/LMX/build2/seed-build/seed-linux-07ca67a80e5d`,
  FRONTEND=`…/opus-linux-str07-feh01/l2trans.exe`, RUNTIME-DIR=`…/opus-linux-str07-rt02`,
  GRAPH-EXE=`…/opus-linux-str07-graph02/graph_trans-prod.exe`, sources
  `/mnt/c/Nyasha_Planet/LMX/dev/l2src_sandbox/tests/<name>.lm2`.
- **The `.expected` companions DO NOT EXIST**: `dev/l2src_sandbox/tests/` holds only `.lm2` files; a repo-wide
  `find … entry_puts_triple_fence4*` finds no `.expected` anywhere outside `build2`. Per the assignment this is
  recorded AS-IS: the EXPECTED argument was given a nonexistent path, so every GRAPH-CHECK verdict is
  `FAIL (<log path>)` — the check cannot compare the AFTER with a missing file. The run data itself is intact in
  the per-row logs (`interp.log`, `native/…`, `forced/…` under `/home/mtk/bat/item7/<name>/`; the excerpts are
  copied to `logs/` here, `graph_check.tsv` holds the verdict block per fixture).
- 9 fixtures × 3 modes (interp / native / forced), 13.6 s total; light single runs, no lock.

## Verdict per fixture (AS-IS)

| fixture | literal | interp | native | forced |
| --- | --- | --- | --- | --- |
| entry_puts_triple | `"""a""""b"""` | builds; `run answered 3` | emitted, compiled, linked; run: `R0 was stopped: its turn failed` (exit 1) | run: `R0 was stopped` |
| entry_puts_triple_fence4 (D-96) | `""""hello""""` | builds; graph keeps the raw literal; `run answered 3` | **`graph: emit answered 5` — the L1 EMIT REFUSES**; only `p.lm1` written, no C, no run | emitted, compiled, linked; run: `R0 was stopped` |
| entry_puts_triple_lead | `""""hello"""` | refused at build: `1:8: unterminated python-like string literal` | refused at build | refused at build |
| entry_puts_triple_lead_sq | `''''hello'''` | refused at build (unterminated) | refused | refused |
| entry_puts_triple_long | `"""` + 100 x + `"""` | builds; `run answered 3` | R0 stopped | R0 stopped |
| entry_puts_triple_runs | `"""a"b""c""""d"""` | builds; `run answered 3` | R0 stopped | R0 stopped |
| entry_puts_triple_seven | `"""""""x"""` | refused at build (unterminated) | refused | refused |
| entry_puts_triple_seven_sq | `'''''''x'''` | refused at build (unterminated) | refused | refused |
| entry_puts_triple_single | `'''a''''b'''` | builds; `run answered 3` | R0 stopped | R0 stopped |

## Observations (AS-IS, no fitting)

1. **D-96 on str07**: the P0 half is fixed (`""""hello""""` parses, N = 4; item 8 of this battery), and the L2
   graph builds with the raw literal (`c.puts: """"hello""""` in GRAPH-BEFORE and GRAPH-AFTER). But the decoded
   VALUE `hello` is **not observed on any route**: the interpreter answers 3 at the `c.puts` call before any
   output, the NATIVE emit refuses with answer 5, and the FORCED emit's run stops R0. The October witness
   (steps/witnesses/l2tools170-20261023/replay-results.tsv: fence4 `0:1`, the rest `0:0`, all SAME) predates this
   candidate; the current str07 answers are as in the table.
2. **The native/forced asymmetry on fence4**: the same L2 graph emits through `forced` (42 checks, 0 roots) and
   REFUSES through `native` (`emit answered 5`; the partial `p.lm1` holds no `puts`/string code). The native
   emit path is where the strings fix touched `l1_backend_text.lm2` / `l1_backend_state_helpers.lm2`.
3. **lead/lead_sq/seven/seven_sq refuse as unterminated** on str07 — the general rule (the opener is the whole
   series, the closer is exactly N) supersedes their old `0:0` results obtained by reading the first three quotes
   as the delimiter, exactly as the plan item 3 anticipated («перевести такие примеры и ожидания на общее
   правило»). The four well-formed ones build on the interp route.
4. The interp answer is 3 for every fixture that builds (`l2_eternal_driver: exit 3, expected 0`) — the same for
   the plain `entry_puts_hello`-style shape of this route; recorded without interpretation.
