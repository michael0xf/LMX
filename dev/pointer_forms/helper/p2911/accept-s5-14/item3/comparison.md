# item3 — parser-bounds on linux-s5-14

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026. Direct calls, no lock, no
build.

**The s5-14 tool's own `parser-bounds` op runs to completion** (`tool-parser-bounds.log`; on s5-12
this op segfaulted on its first case):

```
lmxtool-tool.exe 0 entry 0 -- parser-bounds REPO GRAPH expectations.json /home/mtk/bat14/item3/pb
```

```
PARSER-BOUNDS cases 447 rows 549 nested 101 empty 51 multiline 105 mix 114 failed 21
```

— the str08 summary numbers. Rows of the op: `report-tool-op.tsv`; the 21 failed rows name the same
12 fixture files as the str08 report.

The by-name leg the task asks for: the per-fixture `p0 F bounds` replay by direct calls of the
s5-14 graph, every one of the 447 accepted cases against the str08 battery's per-fixture records
(`str08-battery/item2/out/<k>/stdout`, same case numbering) — the accept-s5-12 item3 method.
Script: `bounds_replay.py`. Log: `replay.log`. Per-case rows: `bounds_rows.tsv`. Fails:
`bounds_fails.tsv`.

**Result: 447 cases, 21 failed — as str08.**

- totals: rows 549, nested 101, empty 51, multiline 105, mix 114 — identical to the tool op's
  summary and to str08.
- stdout byte-identical to the str08 records: 447 of 447, zero differing cases, no records missing.
- the 21 failing cases (idx = suite case index, rc 1, one FAIL line each):
  parts_unclosed_paren ×3 (351, 352, 363), parts_split_dotted_prefix ×3 (353, 354, 364),
  parts_newline_in_string ×3 (355, 356, 365), parts_unterminated_fence (357),
  parts_unterminated_disabled ×2 (358, 359), foreign_empty_eof_py ×2 (371, 372),
  foreign_empty_paren_py (373), foreign_empty_head_py (374), foreign_empty_index_c (375),
  foreign_empty_group_py (376), foreign_empty_space_dot_py (377), graph_refused_unclosed ×2
  (419, 420) — the same per-case multiset as the str08 report and the s5-12 acceptance.
