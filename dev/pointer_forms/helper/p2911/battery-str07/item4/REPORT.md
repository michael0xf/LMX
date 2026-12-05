# battery-str07, item 4 — streaming input A1–A4 (file / buffer / resumed feed)

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Run

- Tool: `/opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-graph02/graph_trans-prod.exe`,
  modes `p0 FILE`, `p0 FILE parts HOW`, `p0 FILE parts each:HOW`, `check FILE parts offsets:…`
  (the mode words of `l2_graph_tool.lm2` :1142–1245, :1679–1735: `chunk` = the whole file in one append and a
  zero-byte append ends the source = the buffer delivery; `offsets:k1,k2,…` = the cuts that end the parts;
  `each:` = every cut alone, the rest follows in a second append; `bytes` = a cut at every byte boundary;
  `lines` = a cut at every line start; `check … parts` = the A4 shape, the graph built whole and in parts and
  the two prints compared).
- Corpus: 47 files of `/opt/apps/LMX/build2/opus-lw/str06-battery/repo/tests/parser/current/` — all
  `resume_*.lmx` (10), `parts_*.lmx` (13, incl. the empty one) and `quotes_*.lmx` (24, incl. `quotes_nul.lmx`).
- Shape per file: (a) whole file `p0 F`; (b) buffer `p0 F parts chunk`; (c) resumed feed broken after the 3rd,
  4th and 80th byte `p0 F parts offsets:3,4,80` (the 80 clamped inside the file) and every cut alone
  `p0 F parts each:offsets:3,4,80`; plus the byte-by-byte feed `p0 F parts bytes` and
  `p0 F parts each:bytes`, the line feed `p0 F parts lines`, and the A4 graph build
  `check F parts offsets:3,4,80`.
- All runs light single runs, no lock. 368 tool runs; the log: `a14_runs.tsv` (file, mode, exit, the last
  `PARTS`/`GRAPH-PARTS` line); the probe transcripts of the divergences: `divergences-transcript.txt`.

## Result (AS-IS)

| mode | runs | exit 0 | readings all equal | diff readings |
| --- | --- | --- | --- | --- |
| whole (file) | 47 | 36 (11 deliberate refusals) | — | — |
| chunk (buffer) | 46 | 44 | 43 | 2 |
| offsets:3,4,80 | 46 | 46 | 45* | 0 |
| each:offsets:3,4,80 | 46 | 46 | 45* | 0 |
| bytes | 46 | 46 | 45* | 0 |
| each:bytes | 46 | 44 | 43 | 8 |
| lines | 46 | 44 | 43 | 2 |
| check parts offsets (A4) | 46 | 46 | 46 | 0 |

\* the 46th run of the three offsets/bytes modes is `quotes_nul.lmx`: equal as well (readings 1 equal 1), but the
atom holds a NUL, the print stops at it and glues the `PARTS` line onto the atom line, so the tsv's last field is
empty for it — a capture artifact, not a tool answer.

## The divergences (one family, AS-IS)

Only the two deliberate 81-quote negatives diverge (`quotes_81_double_refused.lmx`,
`quotes_81_single_refused.lmx`, 174 bytes each: `x: ` + a series of 81 quotes + `abc`). The whole parse refuses
with **18 at 1:6 «missing separator after quoted token»**; some delivered feeds refuse with
**23 at 1:4 «raw quote fence length exceeds 80 characters»** — both refuse, but not with the same diagnostic, so
the tool counts the reading unequal:

- `chunk` (all 174 bytes in ONE append + the zero-byte end): 23@1:4 — differs (2 readings).
- `lines` (single-line files): the one cut differs (2 readings).
- `each:bytes`: exactly the cuts **84, 85, 86, 87** — the appends that END just after the 81-series closes at
  byte 84 — answer 23@1:4; the other 169 cuts agree (4 readings per file, 8 total). Probed cut by cut
  (`each:offsets:K`, K = 1…173): only K = 84…87 differ, both quote kinds alike.

What HOLDS (the norm checks of plan row «порция входа обрывается внутри длинного ограничителя»):

- every break INSIDE the long series (cuts 4…83) reads exactly like the whole input — the series count carries
  across the break;
- the break after the 3rd SIGN of the series (`each:offsets:6` here: `x: ` is bytes 1–3, the quotes start at 4)
  does NOT complete the count: equal 1, both variants;
- `offsets:3,4,80`, `each:offsets`, `bytes`, and the A4 graph build in parts agree with the whole parse on all
  46 files, refusals included;
- `quotes_nul.lmx` (a NUL inside the atom) parses whole and in parts, all readings equal.

## Reading

The strings candidate keeps the A2/A3 property (the reading in parts equals the reading whole) everywhere except
the refusal DIAGNOSTIC of the 81-length series: a feed whose append ends right at the series boundary (the
one-append delivery, the line delivery, the cuts 84–87) answers the length-bound refusal 23@1:4 where the whole
reader answers 18@1:6. Both are refusals of the same source; the plan expects «результат совпадает с разбором
цельного входа» — the answer code and place differ by delivery for this one case family. Recorded AS-IS for the
lead; not fitted.
