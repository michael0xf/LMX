# battery-str10, item 6 — the Z3 op map + news controls, one table

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

Probes: `strings2-cases/str3_*.lm3` (12) + `str3c_*.lm3` (9) = 21 controls;
three routes each on the str10 stage (interp `graph run`; native and forced
images via emit-check → l1trans → gcc → link → run — emit-check now
SUCCEEDS for every control, including the four multi-line block ones, per
D-106). `summary.tsv` is the one table (control | rule-expected | interp |
interp-answer | native | forced); `expects.tsv` holds the rule-expected
values quoted from the probes' own rule lines; per-run logs under `logs/`,
interp logs `<name>_interp.{log,err}`.

## Result (AS-IS) — the Z3 op map repeats identically

- The nine clean interp lengths, in probe order, EXACTLY the expected
  sequence **1/2/1/5/5/4/3/3/0, rc 0**:
  str3_len_raw 1,2 · str3c_single_series 1 · str3c_fence4 5 ·
  str3c_other_kind 5 · str3c_backslash_raw 4 · str3_quoted_len 3,3,0.
- The refusals repeat: **the element read answers 11** (str3_elem_raw);
  **everything else answers 3** — the comparisons (str3_eq_quoted,
  str3_eq_raw), the place reads (str3_block_len, str3_place_len,
  str3c_cr_breaks, str3c_crlf_ends, str3c_empty_body, str3c_first_crlf),
  the []char group (str3_char_admit, str3_char_admit_raw, str3_char_len,
  str3_char_ops, str3c_char_stays) and str3_int_len. The refusal letter is
  the same on the interp route and at every image's R0 door.
- Images: every control emits, compiles and links on both routes
  (l1trans exit 0 for all 42 route runs — no parse error 19 anywhere, the
  multi-line block controls included). The native images stop at the R0 door
  for all 21 (exit 1, Observed stays 0). The FORCED images of the six clean
  controls RUN CLEAN (exit 0) and print the real decoded lengths:
  str3_len_raw 1,2 · str3_quoted_len 3,3,0 · str3c_backslash_raw 4 ·
  str3c_fence4 **5** · str3c_other_kind 5 · str3c_single_series 1.
- NEW observation, flagged (not on the str09 receipts): **D-96's fence4
  length observable is now observed on a compiled route** — the forced image
  of str3c_fence4 prints `n=5` (the value `hello`, five bytes). On str09 no
  reachable route observed the decoded value (item 5 left D-96 open pending
  the Windows harness pass); the str10 forced-image route reaches the print.
  D-96's closure stays with the author; this battery supplies the observed
  number only.

Route properties carried over from str09 unchanged: the door answers
(`run answered 3` on interp for the refused shapes; `R0 was stopped: its
turn failed` at the image doors) are route properties, and the plain
controls behave identically there.
