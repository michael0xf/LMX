# battery-str09, item 2 — `p0 F nodes`: whole parse = ALL deliveries (П2)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Method: battery-str07 item 4 / battery-str08 item 4 (stream_matrix.py), reduced
to the three block fixtures on the `nodes` leg. `matrix_nodes.py`:
whole `p0 F nodes`; parts chunk / offsets / each:offsets / bytes / each:bytes /
lines (`p0 F nodes parts HOW`); the A4 `check F parts <offsets>`. A delivery is
EQUAL when its stdout (PARTS verdict line removed), exit and stderr equal the
whole parse byte for byte and the PARTS verdict counts `readings N equal N`.

Offsets note: the str07 matrix's fixed `offsets:3,4,80` lies OUTSIDE the 45- and
50-byte n3/n4 files (the tool refuses such offsets — recorded from the first
run); the matrix picks in-file offsets per file (n3 3,4,43; n4 3,4,48; n80
3,4,428).

Result: **EQUAL 21, DIFF 0** — `matrix.tsv` (one row per file × mode:
`readings 1 equal 1` on chunk/offsets/bytes/lines, `readings 3/44/49/429 equal`
on the each: forms, and `GRAPH-PARTS parts 4 need-more 4 readings 1 equal 1`
exit 0 on the A4 build of all three fixtures).
