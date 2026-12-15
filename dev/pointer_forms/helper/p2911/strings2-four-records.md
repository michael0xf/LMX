# Z5: the four block-text records — derived by rule, then verified by the str10 run

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
Rule (coder, Z5): the record is DERIVED from the rule first (atom = the opener fence line +
break + body with its final break + the closer fence; MIX from the new atom text the same way
as strings2-two-fixture-trees.md), then the run verifies. The expectations are never fitted to
the run. Applied to tests/parser/current/expectations.json entries 548/549/550/116 (all
stdout_exact; no .out files are pinned for these four).

## Old atom → new atom (byte-verified old, applied; the run then matched)

| entry | fixture | old atom (bytes) | new atom (bytes) | value by rule |
| --- | --- | --- | --- | --- |
| 548 | quotes_block_n3 | `line one\n==\n====\n=====` (22) | `===\nline one\n==\n====\n=====\n===` (30) | 20 — runs 2 keeps, 4→3, 5→4; the break before the closer line is no value data (К17/1, lmx_graph_literal_form :17092-17099) |
| 549 | quotes_block_n4 | `line one\n===\n=====\n======` (25) | `====\nline one\n===\n=====\n======\n====` (35) | 23 — 3 keeps, 5→4, 6→5 |
| 550 | quotes_block_n80 | `line one\n` + 79`=` + `\n` + 81`=` + `\n` + 82`=` | 80`=` + `\n` + body 254 + 80`=` (**415**) | 251 — 79 keeps, 81→80, 82→81 |
| 116 | string_mark_block | `alpha {m: 1} beta\n{) {z}` (24) | `===\nalpha {m: 1} beta\n{) {z}\n===` (32) | — |

MIX arithmetic per node (fence 3 + break = +4 from the first `=`):
- `MIX at 6` (the `{m: 1}` at body offset 6) → **`MIX at 10`**;
- `MIX at 21` (the `{z}` at body offset 21) → **`MIX at 25`**.
The `frame head="doc"` + cutter-trailer shape and every other byte of the four records are
unchanged. The derived atom lengths 30/35/415 equal the str09 emit receipts of battery-str09
item4 (30U/35U/415U) — two independent derivations agree.

## The run (str10, /home/mtk/z5suite/suite.log → battery-str10/item1/suite-z5.log)

`lmxtool-tool 0 entry 0 -- parser-suite` against the corpus with the four updated entries:

**PARSER-SUITE 556 cases, 9 failed — exactly the nine known refusals**, by name:
t236_c04_cast_bare (247), t236_i03_sizeof_bare (259), t236_i04_const_bare (260),
prefix_type_pointer_lowering (286), prefix_type_pointer_cast (289),
prefix_type_literal_count_lowering (294), resume_escaped_crlf ×3 (488/504/505).

No run tree diverged from any derived record — the stop rule was not triggered.
