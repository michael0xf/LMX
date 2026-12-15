# battery-s517, item 1 — parser-suite 556 on the s5-17 stage

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

`lmxtool-tool 0 entry 0 -- parser-suite REPO GRAPH
REPO/tests/parser/current/expectations.json OUT` with REPO =
`/home/mtk/bats517/repo` (a `cp -a` of `bats515/repo`, `diff -rq` clean
against `/mnt/c/Nyasha_Planet/LMX/tests/parser/current/` before the run),
GRAPH = the s5-17 graph02 producer. Direct calls, no lock, no build.

## Result — exactly the nine known refusals

- **`PARSER-SUITE 556 cases, 9 failed`** (`suite-s517tool-s517graph.log`,
  line 557).
- The nine, by name and entry number, EXACTLY the task's list
  (`failed-names.txt`):
  t236_c04_cast_bare 247 · t236_i03_sizeof_bare 259 ·
  t236_i04_const_bare 260 · prefix_type_pointer_lowering 286 ·
  prefix_type_pointer_cast 289 · prefix_type_literal_count_lowering 294 ·
  resume_escaped_crlf 488/504/505.
- No block-text row is red; the trailing `FAIL [exit] …` line is the
  suite's own standing exit-code row (present in battery-s515 too).
- The whole suite log is byte-identical to battery-s515's
  `suite-s515tool-s515graph.log` after renaming `bats517` → `bats515` in
  the paths (`log-diff-vs-s515.txt`, empty; both files 31 281 bytes) —
  same cases, same verdicts, same line count.
- Suite stderr `suite-s517.err` is 0 bytes.
- Suite dir (WSL `/home/mtk/bats517/item1/suite`): 557 entries = 556 case
  dirs + `report.tsv`; the receipt keeps `report.tsv` (header + 556 rows,
  one per case; 9 rows with `passed` = 0, exactly the nine above) per
  battery-str11's convention, not the full dump.
- Binaries (`binaries.sha256`): graph `ef79a15c896af331…`, tool
  `e3be349010cced17…`.
