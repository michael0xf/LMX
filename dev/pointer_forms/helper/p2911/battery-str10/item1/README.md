# battery-str10, item 1 — parser-suite on the str10 stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Command (direct, no lock, no build):

    lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH \
        REPO/tests/parser/current/expectations.json /home/mtk/bat10/item1/suite

with REPO = a copy of `str08-battery/repo` at `/home/mtk/bat10/repo`
(/opt/apps/LMX is read-only for this battery), GRAPH = str10 graph02.
Corpus sync BEFORE the run (`repo-sync-before.txt`): exactly the four files
the record migration touched differ between the snapshot and the Windows
worktree corpus — `expectations.json` (entry 145 = blank_08a) and the three
`parts_constructs.parts-{offsets,bytes,lines}.out`; the fixtures themselves
are byte-identical. Those four were copied in; the suite then ran against the
UPDATED corpus. Log: `suite-str10tool-str10graph.log`; `report.tsv` is the
suite's own report (556 rows).

## Result (AS-IS)

- `PARSER-SUITE 556 cases, 13 failed`.
- The nine known refusals, unchanged and byte-identical: t236_c04_cast_bare
  (247), t236_i03_sizeof_bare (259), t236_i04_const_bare (260),
  prefix_type_pointer_lowering (286), prefix_type_pointer_cast (289),
  prefix_type_literal_count_lowering (294), resume_escaped_crlf ×3
  (488, 504, 505).
- The FOUR corpus-updated rows all MATCH their updated expectations
  byte-for-byte (verified independently of the suite's own verdict by
  stripping the `l2_eternal_driver:` tail line and comparing bytes):
  - entry 145 `blank_08a_blank_inside_block_text.lmx`: PASS; the suite stdout
    equals the updated `stdout_exact` exactly (216 bytes, the atom
    `===\nalpha\n\n    beta\n===`).
  - `parts_constructs.lmx` ×3 (suite entries 426/427/428): PASS; entry 426
    equals `parts_constructs.parts-lines.out`, 427 equals
    `parts_constructs.parts-bytes.out`, 428 equals
    `parts_constructs.parts-offsets.out`, byte for byte (the fenced atom +
    MIX 6→10 and 21→25, exactly the committed records).
- The still-red rows are the OTHER block rows whose records are NOT yet
  migrated in the corpus: `quotes_block_n3/n4/n80` and `string_mark_block`
  (4 rows). Their expectations.json entries are unchanged from the snapshot
  (verified: only entry 145 differs), so their red is the pending record
  migration, not a str10 move — the same four rows were red on str09.

## The counting note (flagged, not fitted)

The task expected «EXACTLY the nine known refusals + the six block rows now
MATCH». The corpus update carries FOUR rows (entry 145 + the three .out
files), and exactly those four now match. No run tree diverges from any
UPDATED expectation — the CRITICAL STOP RULE is not triggered. The remaining
four red rows (`quotes_block_n3/n4/n80`, `string_mark_block`) hold
expectations that the str10 corpus update does not touch.

## str10 vs s5-14 answers, by name (`cmp.cases.tsv`, `cmp.diff.txt`)

compare_suite.py (same script as str09): 556/556 orders agree; any-diff 10 =
the 8 block rows (quotes_block ×3, string_mark_block, blank_08a,
parts_constructs ×3 — the atoms now carry the fences, MIX 10/25) + 2
`graph_refused_unclosed.lmx` rows whose ONLY difference is the repo PATH
embedded in the diagnostic (this battery's repo copy lives at
/home/mtk/bat10/repo; the s5-14 suite ran from
/opt/apps/LMX/build2/opus-lw/str08-battery/repo — str09 item 1 ran in place,
so it had no such artifact).

## str10 vs str09, run route unchanged

All 556 cases' stdout and stderr blobs compare BYTE-EQUAL to the str09 suite
(/home/mtk/bat9/item1/suite) after normalizing only the repo path —
0 differing blobs. The D-106/D-107 delta does not move the run route.

## Z5 supplement (helper, 5 Dec 05:0x)

The four remaining block-text records (entries 548 n3, 549 n4, 550 n80, 116 string_mark_block)
were DERIVED by the rule (strings2-four-records.md: old atom -> new atom 30/35/415/32; MIX
6->10, 21->25 by +4 from the first `=`), applied to the corpus, and the suite re-run on str10
(suite-z5.log): PARSER-SUITE 556 cases, **9 failed = exactly the nine known refusals**, by
name. The four derived records MATCH the run; the stop rule was not triggered.
