# battery-str07, item 6 — the read → print → read loop for STRING LITERALS

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Run

- Tool (graph): `/opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-graph02/graph_trans-prod.exe`
  (linux-str07 graph02; `p0` mode only, light single runs, no lock).
- Script: `steps/handoff/coder-20261129/coder-tools-20261129/p0_roundtrip.py`, usage as recorded in its head:
  `python -I p0_roundtrip.py GRAPH CORPUS OUT_DIR`. Run under WSL python3 3.10.12 with `-I`.
- Corpus: `/home/mtk/bat/quotes-corpus/` — the 23 `quotes_*.lmx` of
  `/opt/apps/LMX/build2/opus-lw/str06-battery/repo/tests/parser/current/` EXCEPT `quotes_nul.lmx` (holds a NUL byte,
  skipped per the assignment). Out: `/home/mtk/bat/item6/out/` (WSL); receipts copied here: `roundtrip.tsv`,
  `print1/`.

## Result (AS-IS)

```
CASES 23
REFUSED 6
REPARSE_REFUSED 17
```

- REFUSED 6 = exactly the deliberate negatives:
  `quotes_81_double_refused` (P0 parse error 18 at 1:6 «missing separator after quoted token»),
  `quotes_81_single_refused` (same), `quotes_dash_81_refused` (error 25 at 2:1 «dash delimiter fence length
  exceeds 80 characters»), `quotes_unclosed_double_refused`, `quotes_unclosed_n80_refused`,
  `quotes_unclosed_single_refused` (all three error 4 at 1:4 «unterminated python-like string literal»).
- ROUNDTRIP_OK: 0. Every one of the 17 accepted cases is REPARSE_REFUSED at the SECOND leg, all with the same
  diagnostic: `P0 parse error 18 at 2:14: missing separator before quoted token`.

## Where the second leg breaks

Not at a quotes atom. Column 14 of line 2 of every print is the quoted token of the print's own frame spelling:

```
  frame head="x" body=structure fields=1
```

column 13 is the `=`, column 14 is the opening `"` of `head="x"`. The str07 parser refuses a quoted token with no
separator before it, so the print of ANY frame head (string atom or not) is not re-readable. The quotes atoms
themselves are kept RAW in the tree (`atom """"abc""""` for source `x: """abc"""` — the raw series plus the print's
wrapping quotes), so the atom bytes are recorded as written; the loop dies before a consumer could decode them.

This matches the recorded baseline of the text cycle (commit 8b152e3df, 4 Dec): 472 cases of 28 November, 412
refused at the re-parse — the print spelling is the known blocker of the second leg; the strings candidate adds no
new refusal class here (17/17 refuse at the same place and for the same reason as that baseline).

Per-case rows with exit codes, `src_eq_print1`, `print1_eq_print2`, `nodes_eq`, `rc_nodes`, the print sha and the
diagnostics: `roundtrip.tsv`. The printed trees: `print1/*.lmx.txt`.
