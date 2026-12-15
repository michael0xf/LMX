# battery-str10, item 2 — `p0 F nodes`: whole parse = ALL deliveries (П2)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Method: battery-str09 item 2 unchanged (`matrix_nodes.py`, this dir): the
three block fixtures on the `nodes` leg on the str10 graph — whole `p0 F
nodes`; parts chunk / offsets (in-file per file: n3 3,4,43; n4 3,4,48; n80
3,4,428) / each:offsets / bytes / each:bytes / lines; the A4 `check F parts
<offsets>`. A delivery is EQUAL when its stdout (PARTS verdict line removed),
exit and stderr equal the whole parse byte for byte and the PARTS verdict
counts `readings N equal N`.

Result: **EQUAL 21, DIFF 0** (`matrix.tsv`, `run.log`) — the same 21/0 as
str09; the whole parse equals every delivery on all three fixtures (П2
holds), and the delivered trees carry the fenced atoms (the delivery stdout
is byte-equal to the whole parse, which is the updated tree).
