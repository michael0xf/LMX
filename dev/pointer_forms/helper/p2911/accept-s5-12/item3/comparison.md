# item3 — parser-bounds on linux-s5-12

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026.

**The tool's own `parser-bounds` op is blocked by the same segfault as item 1** (it calls the
D-104 `parser_output`; `s512tool-parser-bounds-segv.log` — one accepted case, rc 139). The run below
is the fallback the task names: the per-fixture `p0 F bounds` comparison by direct calls of the
s5-12 graph, every one of the 447 accepted cases against the str08 battery's per-fixture records
(`str08-battery/item2/out/<k>/stdout`, the same case numbering: the k-th non-refused row of
`expectations.json`).

Script: `bounds_replay.py`. Log: `replay.log`. Per-case rows: `bounds_rows.tsv`. Fails:
`bounds_fails.tsv`.

**Result: 447 cases, 21 failed — as str08.**

- totals: rows 549, nested 101, empty 51, multiline 105, mix 114 — the str08 summary numbers
  (`PARSER-BOUNDS cases 447 rows 549 nested 101 empty 51 multiline 105 mix 114 failed 21`).
- stdout byte-identical to the str08 records: 447 of 447, zero differing cases.
- the 21 failing cases (idx = suite case index, rc 1, one FAIL line each):
  parts_unclosed_paren ×3 (351, 352, 363), parts_split_dotted_prefix ×3 (353, 354, 364),
  parts_newline_in_string ×3 (355, 356, 365), parts_unterminated_fence (357),
  parts_unterminated_disabled ×2 (358, 359), foreign_empty_eof_py ×2 (371, 372),
  foreign_empty_paren_py (373), foreign_empty_head_py (374), foreign_empty_index_c (375),
  foreign_empty_group_py (376), foreign_empty_space_dot_py (377), graph_refused_unclosed ×2
  (419, 420) — the same 12 fixture files and the same per-case multiset as the str08 report.
