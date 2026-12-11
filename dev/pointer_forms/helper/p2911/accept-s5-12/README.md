# accept-s5-12 — acceptance runs on the linux-s5-12 stage (WSL)

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026. Light direct runs only — no
sandbox slot, no machine.lock.d, no builds, no commits. Corpus snapshot: `str08-battery/repo`
(556-row `expectations.json`), work dir `/home/mtk/bat12/`.

Binaries: graph `stage-linux-s5-12/opus-linux-s5-12-graph02/graph_trans-prod.exe` (sha256
`329a36cc4fd9…`, from HEAD 72f887cf2), tool `opus-linux-s5-12-tool01/lmxtool-tool.exe`
(`30f517338d82…`), str08-lineage reference tool `stage-linux-str08/opus-linux-str08-tool01`
(`577f41a5d931…`).

## The one blocker

The s5-12 tool's `parser-suite` and `parser-bounds` segfault on their first case (item1/
`BLOCKER-tool-parser-suite.md`): the D-104 by-length scan passes the byte value `text[at + 1U]` as
the memcmp pointer (`cast: (@) (text[at + 1U])`, tree1c `tools/suite.lm2` line 1676; twin defect at
1677 for `tail`). Everything the task wanted from the tool's verdicts was delivered another way.

## Per item

1. parser-suite — 556 cases, EXACTLY the nine known failures + quotes_nul, delivered with the
   str08-lineage tool over the s5-12 graph (`item1/suite-via-str08tool-s512graph/report.tsv`; that
   tool still cuts at NUL, so its quotes_nul red is the old reader, not the producer). The D-104
   verdict itself: quotes_nul is GREEN on the s5-12 graph when the output is compared by length
   (`item1/quotes_nul_d104_emulation.txt`, 81/81 bytes, NUL preserved). List of the nine:
   t236_c04_cast_bare, t236_i03_sizeof_bare, t236_i04_const_bare, prefix_type_pointer_lowering,
   prefix_type_pointer_cast, prefix_type_literal_count_lowering, resume_escaped_crlf ×3.
2. p0_same s5-05 vs s5-12 — SAME 1460, DIFFERENT 19, the same seven string files and exit pairs as
   the str08 battery; the log is line-identical to the battery's (`item2/`).
3. parser-bounds — tool op blocked by the segfault; the direct per-fixture fallback gives 447 cases,
   21 failed, totals rows 549 nested 101 empty 51 multiline 105 mix 114, all 447 stdout
   byte-identical to the str08 records, the same 21-case failing set over 12 fixture files
   (`item3/`).
4. controls — the eight sets + compiled_return, all as the accepted ninth set: declaration 197/238
   (the 41 reds, the whole .out line-identical), scope 85/85, sources 52/52, chain 20/20, preflight
   40/40, syscheck 69/69, admission 64/64, emit 6/6, compiled_return 22/22 (byte-identical out)
   (`item4/comparison.tsv`, receipts in `item4/runs/`).

No divergence beyond the tool segfault above.
