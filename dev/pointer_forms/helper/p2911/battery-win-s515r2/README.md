# battery-win-s515r2 — items 1–3 on the win-s5-15-r2 stage (Windows PE)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
PE binaries run on Windows (git-bash; PowerShell only for `tools\l2_harness.ps1`).
WSL used only for the linux side of item 2. Direct calls only — no machine
lock, no builds, no commits. Work dir and raw logs (untracked):
`build2\coder-probes\win-battery-logs\`; corpus copy (untracked):
`build2\coder-probes\win-battery-corpus\`. Receipts here are text only.

Worktree HEAD `1bab048ac` (the task base was `048bc3811`; `git diff --stat
048bc3811..HEAD` over `tests/parser`, `dev/l2src_sandbox` and
`tools/l2_harness.ps1` is empty, so the runs cover the base for every path
they touch). One tracked file modified in the worktree:
`design/l1-to-l2/DESIGN-L1-TO-L2.md` (a design doc, not run input).

Stage binaries (sha256):

| file | sha256 |
| --- | --- |
| `stage-win-s5-15-r2/opus-win-s5-15-r2-tool01/lmxtool-tool.exe` | `017d246eef3111e2…` |
| `stage-win-s5-15-r2/opus-win-s5-15-r2-feh01/l2trans.exe` | `d31494fdd94de59a…` |
| `stage-win-s5-15-r2/opus-win-s5-15-r2-feh01/l1trans.exe` | `f0a0f90523d0aae1…` |
| `stage-win-s5-15-r2/opus-win-s5-15-r2-graph02/graph_trans-prod.exe` | `a198b95ed688bcae…` |
| linux side of item 2: `stage-linux-s5-17/opus-linux-s5-17-graph02/graph_trans-prod.exe` | `ef79a15c896af331…` (WSL `/opt/apps/LMX/...`) |
| `bin/l1trans.exe` (the pinned default translator, item 3 run 2) | `601d350e853ca16a…` = `L1_PIN.txt` |

gcc on PATH: `C:\Qt\Tools\mingw1310_64\bin\gcc.exe` (MinGW-Builds 13.1.0).
Python: `C:\Python314\python.exe` 3.14.7 (`python -I` everywhere).
Full hashes: `binaries.sha256`.

Corpus: `cp -r` of the worktree `tests/parser` at HEAD `1bab048ac` into
`build2\coder-probes\win-battery-corpus\tests\parser`, `diff -rq` clean
against the worktree, exit 0, 1343 files. The FULL tree (`current`,
`imported`, `previous-l1`, `history`): the suite's expectations.json names
fixtures under `tests/parser/imported/` and golden outputs under
`tests/parser/previous-l1/goldens/`, so a `current`-only copy is not a
suite repo (item 1's README records the first, under-copied run).

## Per item — one line each; the details in the item files

1. **parser-suite** (`item1/`): `PARSER-SUITE 556 cases, 6 failed` — the six
   known `tests/parser/current` refusals (247, 259, 260, 286, 289, 294);
   the three `resume_escaped_crlf` legs that battery-s517 (linux s5-17)
   had red PASS here. The two reports differ ONLY in those three rows
   (`report.tsv` diff), the suite logs only in those lines plus the two
   count lines (`suite-log-diff-vs-s517.txt`); item 2's identity result
   puts the difference in the suite-runner layer, not the parser.
2. **p0 across hosts** (`item2/`): **`SAME 1479, PATH-ONLY 0, REAL-DIFF 0,
   MISSING 0`** — the win graph `a198b95e…` (Windows PE) and the linux
   graph `ef79a15c…` (WSL) answer every pair identically (493 files × 3
   legs, exits included); no divergence, no path-only normalization needed.
3. **`entry_puts_triple_fence4` on the hosted route** (`item3/`): no fixture
   ran — `tools\l2_harness.ps1` is RED at `build:l2trans.translate` with
   either translator choice, for two different reasons, both verbatim in
   `item3/README.md`; recorded AS-IS, nothing adjusted.
