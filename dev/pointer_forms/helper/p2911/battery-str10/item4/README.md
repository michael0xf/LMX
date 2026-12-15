# battery-str10, item 4 — the emitted route of the multi-line block probes (D-106)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Ten sources × two routes (native, forced), full route each:
emit-check → l1trans → gcc -c → gcc link → run (`run_one.sh`; every step
logged AS-IS under `logs/<case>/<mode>/`, batch log `item4-runs.log`).
Sources: quotes_block_n3.lmx, quotes_block_n4.lmx (the synced corpus
fixtures) and the eight strings2 block probes with multi-line atoms:
str2_block_cr_breaks, str2_block_crlf_bare_ends, str2_block_crlf_first_empty,
str2_block_empty_body, str2_block_midline_run, str2_block_reduction,
str2_block_value, str2_fence_tail_layout.

## Result (AS-IS) — parse error 19 is GONE

For EVERY source and BOTH routes: emit-check exit 0 (p.lm1 written),
l1trans exit 0 (p.c written), gcc -c exit 0, gcc link exit 0. On str09 every
multi-line value died at `l1trans parse error 19: unescaped newline in
string literal` and NO p.c existed; on str10 the full route completes for
all 20 route runs. The only non-zero exit left is the compiled image's own
run (exit 1, `lmx: R0 was stopped: its turn failed` — the route property
str09 already pinned; identical on native and forced, `run-answers.tsv`).

## The word rows (`rows.tsv`, `rows.hex.txt`; verbatim rows in
`logs/<case>/<mode>/word-rows.{lm1,c}.txt`)

p.lm1 carries the atoms with `\n` escapes and TRUE lengths; p.c carries the
same escaped literal; the C literal decodes byte-equal to the p.lm1 row and
to the str09 emitted atom (decoded — str09 printed raw bytes, str10 prints
escapes; the atom itself is unchanged):

| case | native/forced decl | decoded bytes | str09 atom equal |
| --- | --- | --- | --- |
| quotes_block_n3 | 30U | `===\nline one\n==\n====\n=====\n===` | yes |
| quotes_block_n4 | 35U | (35-byte fenced atom) | yes |
| str2_block_cr_breaks | 21U | 21 | n/a (no str09 receipt) |
| str2_block_crlf_bare_ends | 14U | 14 | n/a |
| str2_block_crlf_first_empty | 9U | 9 | n/a |
| str2_block_empty_body | 7U | 7 | n/a |
| str2_block_midline_run | 20U | 20 | n/a |
| str2_block_reduction | 30U | `===\nline one\n==\n====\n=====\n===` | yes |
| str2_block_value | 13U | 13 | n/a |
| str2_fence_tail_layout | 16U | 16 (trailing spaces on the opener line) | n/a |

quotes_block_n3: the atom is 30 bytes WITH the fences, exactly the rule's
number; the C literal decodes to exactly those 30 bytes (the VALUE — 21/22
bytes after the fence-run decode — is kernel-side and is not in the C
literal; the literal carries the atom, as the task's verification demands).
All 20 rows: `len-ok True`, `lm1==c True`, problems 0.

## Method note (needed to reproduce)

`l1trans` resolves the L1 imports (`l2src/*.h.lm1`) against its CWD — run it
from the stage's `src/` directory (`stage-linux-str10/src`); the header
`.h` files for gcc come from `-I <stage>/headers` as before (the flag set is
in `run_one.sh`, taken verbatim from the str09 route-control record).

`logs-str09-ref/quotes_block_n3/`: a control pair from the first emit-check
debugging step — the DIRECT `emit-check` on quotes_block_n3 exits 0 and
writes p.lm1 on BOTH str09 (p.lm1, raw-byte literal) and str10 (p10.lm1,
escaped literal): the str09 break was at l1trans (error 19), never at the
emit, matching the str09 item 4 record.

