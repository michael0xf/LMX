# battery-str09, item 4 — the emitted values of the block fixtures, str09 vs s5-14

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Method: `emit_one.sh` per fixture per stage — the tool's `graph-check`
(interp + native + forced in one call; the EXPECTED path deliberately
nonexistent, records only from runs, as battery-str07 item 7), then the value
lines extracted from `p.lm1`/`p.c`. Fixtures: quotes_block_n3/n4/n80.lmx (the
builder route — data-only sources) plus str2_block_reduction.lm2 (the same
block as .lm2 code, the same refusal). `value_rows.py` extracts the full
`lmx_graph_word(l2_g, …)` spans and writes `value-comparison.tsv`
(+ `.hex.txt` with the raw bytes); the per-run logs are under `logs/`.

## Result (AS-IS)

1. The emitted L1 value rows are NOT byte-equal between the stages — the atom
   rule exactly (native and forced identical):

   | fixture | s5-14 (body only) | str09 (whole atom) |
   | --- | --- | --- |
   | quotes_block_n3 | 22U | 30U |
   | quotes_block_n4 | 25U | 35U |
   | quotes_block_n80 | 253U | 415U |
   | str2_block_reduction.lm2 | 22U | 30U |

   The builder stores the atom as written (S7); the kernel decodes the value
   at run (S10).
2. The emitted C does NOT exist on EITHER stage: `l1trans parse error 19 at
   181:42/47: unescaped newline in string literal` — the L1-text printer
   (`l2_graph_emit.lm2` `lm_graph_emit_quoted`, NOT part of the strings-2
   delta) writes the value bytes raw, and a multi-line block value therefore
   breaks the L1 text on both generations. The routes reached a multi-line
   value for the first time in this battery (the prior block fixtures on the
   emit route were single-line: battery-str07 item 9). The fences therefore
   never reach a compiled value — because no compiled value exists on either
   stage for these fixtures.
3. The interp AFTER prints (`logs/*/interp.log`): s5-14 prints the body raw
   (`doc: line one / == / ==== / =====`), str09 prints the atom raw (with the
   fences) — the graph print shows the word text, not the decoded value.
