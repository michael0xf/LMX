# battery-s515, item 3 — the Z3 controls, interp route

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Probes: `strings2-cases/str3_*.lm3` + `str3c_*.lm3` = 21 controls;
interp route only (`graph_trans-prod 0 entry 0 -- run SRC 1` on the
s5-15 graph; direct calls, no lock, no build). `summary.tsv` is the one
table (control | rc | answer | observed), per-run logs under
`runs/<name>/`. Comparison script `compare_controls15.py` (scripts/)
joins the table against battery-str11's own
`battery-str11/item4/summary.tsv`. The corpus sync check of this
battery is kept here: `repo-sync-before.txt` (empty — see the top
README).

## Result (AS-IS) — identical to battery-str11

- The nine clean lengths, in probe order, EXACTLY the expected sequence
  **1/2/1/5/5/4/3/3/0, rc 0**: str3_len_raw len_triple 1, len_quad 2 ·
  str3c_single_series n 1 · str3c_fence4 n 5 · str3c_other_kind n 5 ·
  str3c_backslash_raw n 4 · str3_quoted_len n_abc 3, n_esc 3, n_empty 0.
- **The element read answers 11** (str3_elem_raw, `graph: run answered 11`).
- **Everything else answers 3** (`graph: run answered 3`): str3_block_len,
  the comparisons (str3_eq_quoted, str3_eq_raw), the place reads
  (str3_place_len, str3c_cr_breaks, str3c_crlf_ends, str3c_empty_body,
  str3c_first_crlf), the []char group (str3_char_admit,
  str3_char_admit_raw, str3_char_len, str3_char_ops, str3c_char_stays)
  and str3_int_len.
- Mechanical join against battery-str11's summary.tsv: **21 rows
  compared, 0 differing** (`compare-vs-str11.txt`; exit 0). This time
  all 21 rows have a battery-str11 counterpart (battery-str11 had no
  str10 row only for str3_block_len).
- `summary.tsv` is additionally byte-EQUAL (`cmp`) to
  `battery-str11/item4/summary.tsv`.
