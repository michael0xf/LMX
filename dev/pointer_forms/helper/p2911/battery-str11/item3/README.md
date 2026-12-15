# battery-str11, item 3 — parser-suite 556 + p0_same (str11 vs str10)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Command (direct, no lock, no build):

    lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH \
        REPO/tests/parser/current/expectations.json /home/mtk/bat11/item3/suite

with REPO = `/home/mtk/bat11/repo` (a `cp -a` of `/home/mtk/bat10/repo`),
GRAPH = str11 graph02, TOOL = str11 tool01. Corpus sync BEFORE the run
(`repo-sync-before.txt`): `diff -rq` of the repo copy against the Windows
worktree corpus `/mnt/c/Nyasha_Planet/LMX/tests/parser/current` is CLEAN —
856 files on both sides, 0 differing entries, NOTHING to sync (the bat10
snapshot already carries the committed record migration: entry 145, the
three `parts_constructs.parts-*.out`, and the four derived block records of
the Z5 step). Log `suite-str11tool-str11graph.log`, `report.tsv` (556 rows).

## Result (AS-IS)

- `PARSER-SUITE 556 cases, 9 failed` (547 PASS) — **exactly the nine known
  refusals, by name and by entry number**, identical to str10's Z5 run:
  t236_c04_cast_bare (247), t236_i03_sizeof_bare (259), t236_i04_const_bare
  (260), prefix_type_pointer_lowering (286), prefix_type_pointer_cast
  (289), prefix_type_literal_count_lowering (294), resume_escaped_crlf ×3
  (488, 504, 505). `failed-names.txt` holds the verbatim FAIL lines; the
  trailing `FAIL [exit] …` line of the log is the last case's own log tail,
  not a case. report.tsv: 9 rows with passed=0, no other red.
- No block-text row is red anymore — the Z5 derived records match the str11
  run just as they matched str10.

## p0_same: str11 (A) vs str10 (B) over the corpus

    python3 -I p0_same.py GRAPH_str11 GRAPH_str10 \
        REPO/tests/parser/current REPO/tests/parser/current/expectations.json

(the same script as battery-str09/str10 item 3, corpus = the synced repo
copy). Result: **`SAME 1479, DIFFERENT 0`** (`p0_same.log`) — ALL SAME, as
the task expected (P0 did not change). 1479 = 493 files × 3 legs (plain,
flags, nodes). The str10 battery's 18 DIFFERENT rows came from the s5-14
half of that comparison (s5-14 predates the record migration); both stages
of THIS comparison are post-migration, so no file differs on any leg.

Binary hashes (`binaries.sha256`): str11 graph
`ef79a15c896af331…`, str10 graph `b505f71c4a503bdd…` (the same binary
str10's receipts record), str11 tool `93bfa18534f05216…`.
