# battery-win-s515r2, item 2 — p0 across hosts: win-s5-15-r2 (Windows) vs linux-s5-17 (WSL)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
(Task items 2 and 4 in one comparison.)

A = the win s5-15-r2 graph PE
`C:\Nyasha_Planet\LMX\build2\opus-lw\stage-win-s5-15-r2\opus-win-s5-15-r2-graph02\graph_trans-prod.exe`
(sha256 `a198b95e…`), run on Windows. B = the linux s5-17 graph
`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-17/opus-linux-s5-17-graph02/graph_trans-prod.exe`
(sha256 `ef79a15c…`, byte-for-byte the binary of battery-s515/s516/s517's
item 2), run in WSL. Both: `graph_trans-prod.exe 0 entry 0 -- p0
tests/parser/current/<name>` (plus `flags`, `nodes`), cwd = the corpus copy
`build2\coder-probes\win-battery-corpus` on the Windows side and the same
directory via `/mnt/c` on the WSL side, so the argument string is identical
on both sides. The fixture list = battery-s517 item 2's: the corpus's
sorted `*.lmx` names present among the expectations basenames — 493 files
(`names.txt`; `graph_nested_l2.lm2` excluded, the one non-`.lmx` entry) ×
3 legs = **1479 pairs**.

Treatment = `p0_same.py`'s (battery-str10's working tool, followed
unchanged): stdout `\r\n`→`\n`; stderr `\r\n`→`\n` and every
`l2_eternal_driver` line dropped; the process exit is part of every
comparison; a non-started process (NT status ≥ 0xC0000000) is retried once
on the Windows side (subprocess return codes); the WSL side takes its exit
from bash `$?`. Bytes are kept base64-encoded in the raw captures, so NUL
outputs survive intact.

## Result — ALL SAME

- **`SAME 1479, PATH-ONLY 0, REAL-DIFF 0, MISSING 0`** (of 1479 pairs;
  `p0_join.py`, exit 0). `p0_divergences.txt` is EMPTY — no verbatim
  divergence and no path-only normalization was needed anywhere: the
  producers agree on exit, stdout and the P0 diagnostic of stderr for
  every pair.
- The two producers are different builds of the same frontend generation
  (`a198b95e…` PE vs `ef79a15c…` ELF): byte-different binaries, identical
  answers on all 1479 pairs. The parse is host-independent on this corpus;
  no target dependence was observed at the p0 layer.

## Where the raw material lives (untracked)

`build2\coder-probes\win-battery-logs\`: `win_p0_run.py` (Windows side),
`linux_p0_run.sh` (WSL side), `p0_join.py` (the join),
`names.txt` (the 493), `win_p0_raw.txt` and `linux_p0_raw.txt` (1479 lines
each: `name|leg|rc|b64(stdout)|b64(stderr)`), `p0_divergences.txt` (empty).
