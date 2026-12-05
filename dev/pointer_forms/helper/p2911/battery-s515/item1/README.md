# battery-s515, item 1 — parser-suite 556 on the s5-15 stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`lmxtool-tool 0 entry 0 -- parser-suite REPO GRAPH
REPO/tests/parser/current/expectations.json OUT` with REPO =
`/home/mtk/bats515/repo`, GRAPH = the s5-15 graph02 producer. Direct
calls, no lock, no build.

## Result — exactly the nine known refusals

- **`PARSER-SUITE 556 cases, 9 failed`** (`suite-s515tool-s515graph.log`).
- The nine, by name and entry number, EXACTLY the task's list
  (`failed-names.txt`; only the `…/bats515/item1/…` path differs from
  battery-str11's `…/bat11/item3/…` — `diff` shows nothing else):
  t236_c04_cast_bare 247 · t236_i03_sizeof_bare 259 ·
  t236_i04_const_bare 260 · prefix_type_pointer_lowering 286 ·
  prefix_type_pointer_cast 289 · prefix_type_literal_count_lowering 294 ·
  resume_escaped_crlf 488/504/505.
- No block-text row is red; the trailing `FAIL [exit] …` line is the
  suite's own standing exit-code row (present in battery-str11 too).
- Suite dir (WSL `/home/mtk/bats515/item1/suite`): 557 entries = 556 case
  dirs + `report.tsv`; the receipt keeps `report.tsv` (header + 556 rows,
  one per case) per battery-str11's convention, not the full dump.
