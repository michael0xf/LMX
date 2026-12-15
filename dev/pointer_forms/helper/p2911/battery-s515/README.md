# battery-s515 — items 1–5 on the linux-s5-15 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d, no builds, no
commits, no wide set. Work dir `/home/mtk/bats515/`; receipts here per item,
runner scripts in `scripts/`. Reference stage: `stage-linux-str11`. During
the battery a separate build was running on the machine (the s5-15-g2
`build-runtime`, seen from 07:54); these runs take no lock and are single
processes, so they ran alongside it.

Stage binaries (sha256, first 16 hex; full hashes in the item files):

| stage | file | sha256 |
| --- | --- | --- |
| s5-15 graph | `stage-linux-s5-15/opus-linux-s5-15-graph02/graph_trans-prod.exe` | `ef79a15c896af331…` — **byte-identical to str11's graph** |
| s5-15 tool | `opus-linux-s5-15-tool01/lmxtool-tool.exe` | `e3be349010cced17…` |
| s5-15 rt text | `opus-linux-s5-15-rt01/driver.c` and `…-rt02/driver.c` | `dd3e51a755613a97…` both (item 5) |
| s5-15 rt object | `…-rt01/driver.o` and `…-rt02/driver.o` | `cd5e38e40805288c…` both (also str11's rt object) |

selftests marker: `rows in the list: 20 | tool e3be3490 fe 6ace9408 rt
cd5e38e4` — matches the tool/fe/rt hashes. gcc 11.4.0, WSL2. Corpus: a
`cp -a` of `bat11/repo` at `/home/mtk/bats515/repo`, verified byte-identical
to the Windows worktree corpus before the suite (856 files, `diff -rq`
clean — `item3/repo-sync-before.txt`).

## Per item — one line each; the details in the item files

1. **parser-suite** (`item1/`): `PARSER-SUITE 556 cases, 9 failed` = exactly
   the nine known refusals, by name and entry number (247, 259, 260, 286,
   289, 294, 488, 504, 505) — identical to battery-str11's run.
2. **p0_same** (`item2/`): s5-15 vs str11 over the whole corpus —
   **`SAME 1479, DIFFERENT 0`** — ALL SAME (493 files × 3 legs), P0 did not
   change; the two producers are the same binary (`ef79a15c…` on both).
3. **controls table** (`item3/`): the Z3 op map repeats identically on the
   interp route — the nine clean lengths **1/2/1/5/5/4/3/3/0 rc 0**, the
   element read answers **11**, the rest answer **3**. Mechanical join vs
   battery-str11's summary.tsv: 21 rows compared, 0 differing; the table is
   additionally byte-EQUAL to battery-str11's `summary.tsv`.
4. **D-108 probe** (`item4/`): the byte 0 is VALUE DATA in the graph print —
   the GRAPH-AFTER line is `c.puts: """a<00>b"""` with `00` between `a` and
   `b` and the print CONTINUING past it; both probes byte-identical to
   battery-str11 item 1 (`cmp`-EQUAL logs, dumps and stderr); the route door
   still answers `run answered 3`.
5. **driver.c compare class** (`item5/`): **EQUAL** — rt01/driver.c and
   rt02/driver.c on THIS stage are byte-identical (6 908 735 bytes each,
   sha256 `dd3e51a755613a97…` both); both phases translated by the
   line-generation frontend, as expected. The text equals str11's accepted
   rt02 text; the compiled driver.o is the same object as str11's
   (`cd5e38e4…`).

## The divergences / flags AS-IS (the whole battery)

**None.** All five items answered exactly the task's expectation: the nine
refusals, the p0_same ALL-SAME, the controls identity, the D-108 state and
the EQUAL driver.c class. Nothing moved against battery-str11.

Process note (no bearing on any verdict): the first attempt to launch the
long items through an inline `wsl.exe` background job died with the wsl.exe
session; both were relaunched detached (`setsid`) and completed in full.
