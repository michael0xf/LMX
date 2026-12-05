# accept-s5-14 — acceptance runs on the linux-s5-14 stage (WSL)

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026. Light direct runs only — no
sandbox slot, no machine.lock.d, no builds, no commits. Corpus snapshot: `str08-battery/repo`
(556-row `expectations.json`), work dir `/home/mtk/bat14/`. Per the task, `expectations.json` and
`quotes_field_and_nested.lmx` were re-synced from the tree's `tests/parser/current/` first (the
provenance lines lost the word «pending»; the quotes fixture was already byte-identical).

Binaries: graph `stage-linux-s5-14/opus-linux-s5-14-graph02/graph_trans-prod.exe` (sha256
`f66f5e455c3a…`), tool `opus-linux-s5-14-tool01/lmxtool-tool.exe` (sha256 `1d98e52e6b03…`). The
s5-05 reference graph for item 2: `stage-linux-s5-05/opus-linux-s5-05-graph02`.

## Per item

1. parser-suite, the s5-14 tool itself — 556 cases, 9 failed, exactly the nine known failures
   (t236_c04_cast_bare, t236_i03_sizeof_bare, t236_i04_const_bare, prefix_type_pointer_lowering,
   prefix_type_pointer_cast, prefix_type_literal_count_lowering, resume_escaped_crlf ×3). The D-104
   segfault is gone: the tool ran the whole suite to completion, `quotes_nul` is GREEN, the whole
   quotes family (24 cases) and the imported cases (5) are GREEN (`item1/`).
2. p0_same s5-05 vs s5-14 — SAME 1460, DIFFERENT 19, the same seven string files and exit pairs as
   the str08 battery; every case line of the log is identical to the s5-12 acceptance log
   (`item2/p0_same.log`).
3. parser-bounds — the tool's own op now runs: `PARSER-BOUNDS cases 447 rows 549 nested 101 empty 51
   multiline 105 mix 114 failed 21` (str08 numbers). The per-fixture `p0 F bounds` replay against
   the str08 records: 447 of 447 stdout byte-identical, the same 21 failing cases over the same 12
   fixture files with the same case indices (`item3/`).
4. controls — the eight sets + compiled_return, all as the accepted ninth set and as s5-12:
   declaration 197/238 (the whole .out line-identical, the same 41 reds by name), scope 85/85,
   sources 52/52, chain 20/20, preflight 40/40 (byte-identical), syscheck 69/69 (byte-identical),
   admission 64/64 (results.tsv rows identical), emit 6/6 (results.tsv rows identical),
   compiled_return 22/22 (the .out byte-identical including the Translated L1 SHA-256)
   (`item4/comparison.tsv`, receipts in `item4/runs/`). The compiled_return output path was moved
   into this receipt dir so the ninth-set reference under `controls-posix/runs/` stays untouched.

No divergence.
