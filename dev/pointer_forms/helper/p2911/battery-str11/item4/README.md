# battery-str11, item 4 — the Z3 controls, interp route

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Probes: `strings2-cases/str3_*.lm3` + `str3c_*.lm3` = 21 controls; interp
route only, as the task asks (`graph_trans-prod 0 entry 0 -- run SRC 1` on
the str11 graph; direct calls, no lock, no build). `summary.tsv` is the one
table (control | rc | answer | observed), per-run logs under `runs/<name>/`,
`item4-runs.log` the batch log. Comparison script `compare_controls.py`
(this dir's scripts/) joins the table against str10's
`battery-str10/item6/summary.tsv`.

## Result (AS-IS) — identical to str10

- The nine clean lengths, in probe order, EXACTLY the expected sequence
  **1/2/1/5/5/4/3/3/0, rc 0**: str3_len_raw len_triple 1, len_quad 2 ·
  str3c_single_series n 1 · str3c_fence4 n 5 · str3c_other_kind n 5 ·
  str3c_backslash_raw n 4 · str3_quoted_len n_abc 3, n_esc 3, n_empty 0.
- **The element read answers 11** (str3_elem_raw, `graph: run answered 11`).
- **Everything else answers 3** (`graph: run answered 3`): str3_block_len,
  the comparisons (str3_eq_quoted, str3_eq_raw), the place reads
  (str3_place_len, str3c_cr_breaks, str3c_crlf_ends, str3c_empty_body,
  str3c_first_crlf), the []char group (str3_char_admit, str3_char_admit_raw,
  str3_char_len, str3_char_ops, str3c_char_stays) and str3_int_len.
- Mechanical join against str10's summary.tsv: **20 rows compared, 0
  differing** (values and answer lines). The 21st control, str3_block_len,
  has NO row in str10's summary to compare: str10's own interp run of it
  misfired (its `item6-runs.log` first block shows the bash redirect error
  «runs/str3_block_len_interp.log: No such file or directory» — the runs
  dir was created by the same loop after the first control), so str10
  recorded no interp row for it. On str11 it answers `graph: run answered 3`
  with `n_block 0` — the refusal-group answer str10's README ascribes to it.
