# battery-str11 — items 1–5 on the linux-str11 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d, no builds, no
commits, no wide set. Work dir `/home/mtk/bat11/`; receipts here per item,
runner scripts in `scripts/`. The stage was polled for (graph02
`graph_trans-prod.exe` + `linux-str11-selftests.out`), READY 05:58:34 after
10 polls (build started 05:43; rt01 05:47, feh01 05:48, graph02/rt02/selftests
by 05:58).

Stage binaries (sha256, first 16 hex; full hashes in `item2/stage.sha256`):

| stage | file | sha256 |
| --- | --- | --- |
| str11 graph | `stage-linux-str11/opus-linux-str11-graph02/graph_trans-prod.exe` | `ef79a15c896af331…` |
| str11 tool | `opus-linux-str11-tool01/lmxtool-tool.exe` | `93bfa18534f05216…` |
| str11 fe | `opus-linux-str11-feh01/l2trans.exe` | `1cb0db0c7fd81361…` |
| str11 l1trans | `opus-linux-str11-feh01/l1trans.exe` | `8e0f1ffc46e02950…` (same binary as str10's) |
| str11 rt | `opus-linux-str11-rt02/driver.o` | `cd5e38e40805288c…` |
| str10 graph (reference) | `stage-linux-str10/opus-linux-str10-graph02/graph_trans-prod.exe` | `b505f71c4a503bdd…` |

selftests marker: `rows in the list: 20 | tool 93bfa185 fe 1cb0db0c rt
cd5e38e4` — matches the tool/fe/rt hashes. gcc 11.4.0, WSL2. Corpus: a
`cp -a` of `bat10/repo` at `/home/mtk/bat11/repo`, verified byte-identical
to the Windows worktree corpus before the suite (856 files, `diff -rq`
clean — `item3/repo-sync-before.txt`).

## Per item — one line each; the details in the item files

1. **D-108 probe** (`item1/`): the byte 0 is VALUE DATA in the graph print —
   the GRAPH-AFTER line is `c.puts: """a<0>b"""` with `00` between `a` and
   `b` and the print CONTINUING past it (`after.hex.txt`), both probes; on
   str10 the same line was `c.puts: """a` (truncated). The route door still
   answers `run answered 3` — unchanged route property.
2. **Stage-path control** (`item2/`): DIVERGENT — the literal
   `/opt/apps/LMX/build2/opus-lw/stage-linux-str11` is in NO family's
   generated C (rt02 0, graph02 0, rt01 0, tool01 0, feh01 0 ×3 files);
   rt02/graph02 match the expectation, **rt01/tool01/feh01 do NOT (the task
   expected them to carry it)**. No `/opt/apps` or `stage-linux` string of
   any form in any family C. The `l2_u…` demonstration is EMPTY in both
   drivers (task pattern and broad sweep both find 0); `l2_u<hex>…`
   identifiers exist in graph02's C (`l2_uA1E29B658A053362_pc12_write`),
   tool01's C (`l2_u48427B2204785406_pc12_write`) and as letter pairs in
   l2trans's C. The generated C IS retained by the stage (7 files), so no
   l1trans regeneration was used.
3. **parser-suite + p0_same** (`item3/`): `PARSER-SUITE 556 cases, 9 failed`
   = exactly the nine known refusals, by name and entry number (247, 259,
   260, 286, 289, 294, 488, 504, 505) — identical to str10's Z5 run; no
   block-text row is red. p0_same str11 vs str10: **`SAME 1479, DIFFERENT
   0`** — ALL SAME (493 files × 3 legs), P0 did not change.
4. **controls table** (`item4/`): the Z3 op map repeats identically on the
   interp route — the nine clean lengths **1/2/1/5/5/4/3/3/0 rc 0**, the
   element read answers **11**, the rest answer **3**. Mechanical join vs
   str10's summary.tsv: 20 rows compared, 0 differing; the 21st
   (str3_block_len) has no str10 row to compare (str10's own interp run of
   it misfired — recorded in str10's item6-runs.log), on str11 it answers 3
   with the refusal group.
5. **nine `entry_puts_triple_*`** (`item5/`): one graph-check per fixture,
   three routes. All nine build on interp (`run answered 3`); all nine emit
   on BOTH image routes with rows byte-identical to str10's (12U/8U/8U/15U/
   15U/12U/17U/106U/fence4 13U); every image run stops at the R0 door. 
   **FLAGGED: `entry_puts_triple_fence4` now EMITS on the native machine
   route for the first time in these batteries** (native emit-check exit 0,
   word row 13U; str10 refused it there with `emit answered 5`, exit 1) —
   the NEW family form (sendMessage + plain return) removed the refusal.
   Its images still stop R0 — no image print on any route.

## The divergences / flags AS-IS (the whole battery)

1. Item 2: **rt01, tool01 and feh01 do NOT contain the stage-path literal**,
   against the task's expectation («their translators had no reader or no
   variable»); no absolute path of any form is embedded in any generated C
   of the stage, and the requested `l2_u…` identifiers do not exist in
   either driver's C (`item2/README.md`).
2. Item 5: the fence4 native-emit first (flagged loudly above) — a stage
   DELTA against str10, the only observed route move of this battery.
3. Item 4: str10's own str3_block_len interp row never existed (its run
   misfired), so the 21-row identity is 20 compared rows + 1 consistent
   answer on str11 only (`item4/README.md`).

Nothing else moved: the nine refusals, the p0_same ALL-SAME, the Z3 op map,
the triple-series atoms, the interp route doors — all identical to str10.
