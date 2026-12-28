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
