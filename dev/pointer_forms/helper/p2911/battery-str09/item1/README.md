# battery-str09, item 1 — parser-suite on the str09 stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Command (direct, no lock):

    lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH \
        REPO/tests/parser/current/expectations.json /home/mtk/bat9/item1/suite

with REPO = `str08-battery/repo` (expectations.json + quotes_field_and_nested.lmx
re-synced first — both already byte-identical, `resync-expectations.before.diff`
empty), GRAPH = str09 graph02. Log: `suite-str09tool-str09graph.log`;
`report.tsv` is the suite's own report (556 rows).

- `PARSER-SUITE 556 cases, 17 failed`.
- The nine known refusals: t236_c04_cast_bare, t236_i03_sizeof_bare,
  t236_i04_const_bare, prefix_type_pointer_lowering, prefix_type_pointer_cast,
  prefix_type_literal_count_lowering, resume_escaped_crlf ×3 — unchanged.
- The seven NEW red rows: quotes_block_n3/n4/n80 (the atoms now show the
  fences), string_mark_block (MIX 6→10 and 21→25 — exactly the plan's numbers),
  blank_08a_blank_inside_block_text and parts_constructs ×3 (the same fence-in-
  atom move; their pinned dumps hold block text).
- `compare_suite.py` maps index→name from both reports (orders agree, 556/556),
  then diffs stdout/stderr BYTE FOR BYTE by name: `cmp.cases.tsv` — exactly 8
  rows differ, all of them block-text rows; `cmp.diff.txt` holds the extracts.
  Every quoted tree is byte-identical to the s5-14 answers
  (accept-s5-14/item1).
