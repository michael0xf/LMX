# battery-str11, item 2 — the stage-path literal in the generated C, by family

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Method: the generated C IS retained by the stage — no l1trans regeneration
was needed. The seven family C files of stage-linux-str11
(`grep-counts.txt`) were grepped with `grep -cF` for the literal
`/opt/apps/LMX/build2/opus-lw/stage-linux-str11`; the `l2_u…` probe used the
task's pattern `grep -o "l2_u[0-9A-F]*" | head -3` (`l2u.taskpattern.txt`)
plus a broader `l2_u[0-9A-Za-z_]*` sweep per file (`l2u.*.txt`).
Binary hashes: `stage.sha256`.

## Result (AS-IS) — DIVERGENT against the task's expectation

`grep -cF` of the stage literal, BY FAMILY:

| family | file | count |
| --- | --- | --- |
| rt02 (driver) | `opus-linux-str11-rt02/driver.c` | **0** |
| graph02 | `opus-linux-str11-graph02/graph_trans.c` | **0** |
| rt01 (driver) | `opus-linux-str11-rt01/driver.c` | **0** |
| tool01 (lmxtool) | `opus-linux-str11-tool01/lmxtool.c` | **0** |
| feh01 (l2trans) | `opus-linux-str11-feh01/l2trans.c` | **0** |
| feh01 | `opus-linux-str11-feh01/backend.c` | **0** |
| feh01 | `opus-linux-str11-feh01/l2_libc.c` | **0** |

1. rt02 and graph02 do NOT contain the literal — as the task EXPECTS.
2. **rt01, tool01 and feh01 do NOT contain it either — the task EXPECTED
   them to contain it («their translators had no reader or no variable»).
   Recorded AS-IS as a divergence.** Broader probes agree: `grep -c
   "stage-linux"` and `grep -c "/opt/apps"` are 0 in all five family C
   files — NO absolute path of ANY form is embedded in any generated C of
   this stage. The family `.lm1` retained in the stage (tool01/lmxtool.lm1,
   graph02/graph_trans.lm1) carry it 0 times as well; the literal is
   nowhere in the stage's retained artifacts.
3. The `l2_u…` demonstration the task asked for CANNOT be produced from the
   drivers: `grep -o "l2_u[0-9A-F]*"` in `rt02/driver.c` and
   `rt01/driver.c` yields NOTHING (both heads empty, `l2u.taskpattern.txt`;
   the broad sweep `l2_u[0-9A-Za-z_]*` also finds 0 in both drivers).
   `l2_u<hex>…` identifiers DO exist elsewhere in the stage C:
   `graph02/graph_trans.c` carries `l2_uA1E29B658A053362_pc12_write` (4
   hits, 116 matching lines), `tool01/lmxtool.c` carries
   `l2_u48427B2204785406_pc12_write` (4 hits, 126 lines);
   `feh01/l2trans.c`'s 311 lines are the `l2_u` letter pairs of source-level
   names (`l2_unit_ref`, `l2_uses_node_for_root`). The two driver.c files
   differ from each other only in type-name hashes
   (`L2S<hex>_unsigned_20long_20long` spellings), not in any path content
   (rt01 sha256 `6824654f291ac237…`, rt02 `dd3e51a755613a97…`).

Stage binaries (`stage.sha256`): graph `ef79a15c896af331…`, tool
`93bfa18534f05216…`, l2trans `1cb0db0c7fd81361…`, l1trans
`8e0f1ffc46e02950…` (the SAME binary as str10's l1trans), rt02 driver.o
`cd5e38e40805288c…`, l2_libc.o `6d3ac83bde54ad23…` (byte-identical to
str10's). The selftests line `rows in the list: 20 | tool 93bfa185 fe
1cb0db0c rt cd5e38e4` matches these hashes.
