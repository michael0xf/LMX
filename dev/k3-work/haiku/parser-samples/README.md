# Parser samples of Astra's draft: the classes by the readers (haiku, 28 December 2026)

What is here: the 149 samples of lmx-dev/redesign/astra/parser_stream_samples.pending.json (the draft of Astra, 14 December), read by two
checkers, and the books' readings of each sample.

- `classes2.tsv` — one row per file of the check (158: the 149 of the draft as they are now, and the 9 old texts with asterisks, names
  with the prefix `old_`). Columns: `name`, `class`, `expectation` (what the book says, else the draft's own; `expectation_source`
  tells which), `draft_expect` (the JavaScript parser of 14 December and the names `refused_`), `book_expect`, `released` (the checker of
  the released kernel, the pinned binary of the service that reads as be5e0b91d), `patched` (the checker of kernel 231's reader, the
  fence of `#`: kernel scripts of fence/apply_fence_kernel4.py), `reader_change` (the two answers differ), `conflict` (the draft and the
  book disagree), and the book's sentence with its place.
- `answers-released.out`, `answers-patched.out` — the answers of the two checkers, one start each over the 158 files.
- `book-readings.json` — the eight readings of the book (one object per sample: expect, the sentence quoted from the book, its place,
  whether the given place governs the sample, a note). Every quoted sentence was found verbatim in html/LMX_grammar.en.md,
  html/LMX_semantics.en.md or docs/DECISIONS.md (140 quotes; the 9 samples without a quote have no decided expectation).

Rules of the classes: right — the reader answers the book's expectation; right with `#` — a revised sample (the raw sign written as `#`),
answered as the book of 231 says; right for today's book, out of date from 231 — an old text with asterisks, answered as today's book
says; differs — the reader does not answer the book; no verdict — the book decides nothing.

Counts (158 rows): right 129; right with `#` 9; right for today's book, out of date from 231: 9; differs 5; no verdict 6.
The 12 rows where the two checkers differ: the 6 revised `#` texts (released refuses, patched accepts) and the 6 old `***` texts
(released accepts, patched refuses): the change of the sign, out of date from 231.

Differs (not caused by the fence: the released and the patched checker agree on all five): tabs, group_nested (the book: refusal by
DECISIONS:171; the readers accept), dot_words (the draft refuses, the book does not decide), double_equals (the book accepts the
operator sequence as a field; the readers refuse), off_path (the book: `#` glued to a Structure disables it; the readers refuse).
Draft against book (11 rows; the readers agree with the book): blank, fence_long, block_signs, number_spellings, mix_dashes, mix_comment,
off_in_call, comment_in_mark (the draft refuses, the book accepts); off_atom, off_paren, off_lost (the draft accepts, the book refuses).
No verdict of the book (6): dot_comment, stars, depth_parts, mix_empty, comment_dots, comment_before_mark.

## Decisions of fable_pc (28 December 2026) on the rows left open

- dot_comment, comment_dots, stars, mix_empty, comment_before_mark: the book accepts (grammar :431 for the dotted separators; :373 for
  operator sequences as fields; the others as the readers say). The readers accept. Right.
- depth_parts: the book refuses (grammar 5.6: `.(exp)op` is one structure with a head `.` and two fields; `.(` begins a modifier, and a
  modifier without an operation is unfinished). The readers refuse. Right.
- dot_words: the book does not forbid it; the readers accept; the draft's refusal is the JavaScript parser's of 14 December. Right.
- tabs: the book's refusal for an indent that cannot be compared (tabs against spaces); the readers accept. A reader debt for after the
  fences; no file of the repository mixes the two (see the census). Tab width is not defined by the book.
- group_nested: waits for the count of the dedents inside brackets (below). Open.
- double_equals and off_path: debts of the reader (the reader must accept `== x` as a field of DATA, and `#a\b: 1` as a disabled
  Structure). Open.

## The census of dedents (indent_census3.py, the output indent_census3.out)

Sources (.lm2, .lmx, .lm3 outside old/ and third_party, no build/ or .venv): 38613 files. A disabled Structure (`#Name:`, `#(`) opens a
level; a line of Mix marks alone at column zero changes no level; the lines inside a multi-line triple-quoted text are not structure.
- Outside brackets, our sources: 8 (dev/k3-work/astra-web/books/g0427/01b.lm2:4, the reader refuses it; dev/pointer_forms/helper/p2911/
  probes/wide7/wm_line1..4.lm3; steps/handoff/coder-20261129/p0mix-a4/fixtures/nested_round_square.lmx:6; tests/doc_examples/site/
  fragments/REVIEW_NOTES_4c8a534f719f.lmx:3; docs/spec/REVIEW_NOTES.md:287 in a ```lmx block).
- Inside brackets: 2 (dev/k3-actors/fable/probes/p_group_nested.lm2:3; steps/handoff/coder-20261129/p0mix-a4/fixtures/nested_round_square.lmx:5).
- Negative tests, apart: 7 (tests/parser/current/group_shallow_line_refused.lmx:3,4; tests/parser/current/resume_nested.lmx:5,6;
  tests/parser/imported/01-old-worked/tests/test4.lmx:18,22,28).
- Files with a structure line mixing tabs and spaces: 0. Run copies (dev/k3-work/helper/run): 8 lines, not sources.

## Summary after fable_pc's last decisions (28 December 2026)

Of the 149 samples three still differ from the book: double_equals and off_path (the reader refuses, the book accepts: debts of the
reader), tabs (the reader accepts, the book refuses: the rule for an indent that cannot be compared, tabs against spaces, goes into the
reader after the fences). Everything else agrees with the book, or the book decides for the reader: group_nested is accepted (the
bracket continuation of grammar :484 and the reader's answer agree; no new refusal). The table classes2.tsv is the state before this
summary: its group_nested row still says differs.
