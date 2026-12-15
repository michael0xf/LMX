# battery-s517 — items 1–3 on the linux-s5-17 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d, no builds, no
commits, no wide set. Work dir `/home/mtk/bats517/`; receipts here per item,
runner scripts in `scripts/`. Reference stage: `stage-linux-s5-16`. A
separate sweep was running on the machine during the battery (`batsweep
corrected.sh FULL win …`, seen from ~10:17); these runs take no lock and are
single processes, so they ran alongside it.

Stage binaries (sha256; full hashes in the item files):

| stage | file | sha256 |
| --- | --- | --- |
| s5-17 graph | `stage-linux-s5-17/opus-linux-s5-17-graph02/graph_trans-prod.exe` | `ef79a15c896af331…` — **byte-identical to s5-16's and s5-15's graph** |
| s5-17 tool | `opus-linux-s5-17-tool01/lmxtool-tool.exe` | `e3be349010cced17…` — the same tool hash as s5-15's |
| s5-17 rt text | `opus-linux-s5-17-rt01/driver.c` and `…-rt02/driver.c` | `dd3e51a755613a97…` both (item 3) |

Corpus: a `cp -a` of `/home/mtk/bats515/repo` at `/home/mtk/bats517/repo`,
verified byte-identical to the Windows worktree corpus
`/mnt/c/Nyasha_Planet/LMX/tests/parser/current/` before the runs (1339 files
in the repo, `diff -rq` clean, exit 0 — `repo-sync-before.txt`).

## Per item — one line each; the details in the item files

1. **parser-suite** (`item1/`): `PARSER-SUITE 556 cases, 9 failed` = exactly
   the nine known refusals, by name and entry number (247, 259, 260, 286,
   289, 294, 488, 504, 505) — the whole suite log is byte-identical to
   battery-s515's log modulo the `…/bats517/…` path (`log-diff-vs-s515.txt`
   is empty).
2. **p0_same** (`item2/`): s5-17 vs s5-16 over the whole corpus —
   **`SAME 1479, DIFFERENT 0`** — ALL SAME (493 files × 3 legs), P0 did not
   change; the two producers are byte-identical binaries (`ef79a15c…` on
   both).
3. **driver.c compare class** (`item3/`): **EQUAL** — rt01/driver.c and
   rt02/driver.c on THIS stage are byte-identical (6 908 735 bytes each,
   sha256 `dd3e51a755613a97…` both).

## The divergences / flags AS-IS (the whole battery)

**None.** All three items answered exactly the task's expectation: the nine
refusals, the p0_same ALL-SAME vs s5-16, and the EQUAL driver.c class.
Nothing moved against battery-s515.

**BATTERY-COMPLETE**
